"""All money maths is deterministic (pandas/numpy). The LLM only *narrates* these facts."""
import os
import numpy as np, pandas as pd
from decimal import Decimal
from django.db.models import Sum, Q
from .models import Transaction

def account_balance(a):
    s = lambda **kw: Transaction.objects.filter(**kw).aggregate(t=Sum("amount"))["t"] or Decimal(0)
    return float(a.opening_balance + s(account=a, kind="income") - s(account=a, kind="expense")
                 - s(account=a, kind="transfer") + s(to_account=a, kind="transfer"))

def frame(user):
    qs = Transaction.objects.filter(user=user).values("id","kind","amount","date","category__name","merchant","account__name")
    df = pd.DataFrame(list(qs))
    if df.empty: return df
    df["amount"] = df["amount"].astype(float); df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.strftime("%Y-%m"); df["category"] = df["category__name"].fillna("Uncategorized")
    return df[df.kind != "transfer"]  # transfers are never income/expense

def month_summary(df, m):
    d = df[df.month == m] if not df.empty else df
    inc = float(d[d.kind == "income"].amount.sum()) if not d.empty else 0.0
    exp = float(d[d.kind == "expense"].amount.sum()) if not d.empty else 0.0
    cats = d[d.kind == "expense"].groupby("category").amount.sum().round(2).to_dict() if not d.empty else {}
    return {"month": m, "income": inc, "expense": exp, "balance": inc - exp, "by_category": cats}

def prev_month(m): return (pd.Period(m) - 1).strftime("%Y-%m")

def compare(df, m):
    a, b = month_summary(df, m), month_summary(df, prev_month(m))
    pct = round((a["expense"] - b["expense"]) / b["expense"] * 100, 1) if b["expense"] else None
    cat = {c: round(a["by_category"].get(c, 0) - b["by_category"].get(c, 0), 2) for c in set(a["by_category"]) | set(b["by_category"])}
    return {"this": a, "last": b, "expense_change_pct": pct, "category_change": dict(sorted(cat.items(), key=lambda x: -abs(x[1])))}

def forecast(df):
    """Baselines first: 3-month moving average and linear trend. Not reliable with <4 months of data."""
    if df.empty: return {"note": "No data"}
    s = df[df.kind == "expense"].groupby("month").amount.sum().sort_index()
    if len(s) < 3: return {"note": "Need at least 3 months of data", "months": len(s)}
    ma = float(s.tail(3).mean()); slope, icpt = np.polyfit(range(len(s)), s.values, 1)
    return {"moving_average": round(ma, 2), "linear_trend": round(float(slope * len(s) + icpt), 2),
            "increasing": bool(slope > 0), "months_used": len(s),
            "caveat": "Statistical estimate from limited history, not a guarantee."}

def anomalies(df):
    out = []
    if df.empty: return out
    e = df[df.kind == "expense"]
    for c, g in e.groupby("category"):
        if len(g) >= 5:
            mu, sd = g.amount.mean(), g.amount.std()
            for _, r in g[g.amount > mu + 2.5 * (sd or 1)].iterrows():
                out.append({"type": "unusual_amount", "id": int(r.id), "category": c, "amount": r.amount})
    dup = e[e.duplicated(["date", "amount", "merchant"], keep=False)]
    out += [{"type": "possible_duplicate", "id": int(r.id), "amount": r.amount} for _, r in dup.iterrows()]
    mon = e.groupby(["category", "month"]).amount.sum().unstack(fill_value=0)
    for c, row in mon.iterrows():
        if len(row) >= 4 and row.iloc[-1] > row.iloc[:-1].mean() + 2 * (row.iloc[:-1].std() or 1):
            out.append({"type": "category_spike", "category": c, "this_month": float(row.iloc[-1]), "usual": round(float(row.iloc[:-1].mean()), 2)})
    return out  # alerts only; the user decides what is really unusual

def narrate(facts, question=None):
    """Optional LLM narration. Only the authenticated user's computed facts are sent."""
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    try:
        import anthropic, json
        prompt = ("Use ONLY these pre-computed facts. Never recalculate or invent numbers.\n" + json.dumps(facts, default=str)
                  + ("\nQuestion: " + question if question else "\nWrite a short monthly summary with 2 saving tips."))
        r = anthropic.Anthropic(api_key=key).messages.create(model="claude-sonnet-4-6", max_tokens=500,
            messages=[{"role": "user", "content": prompt}])
        return r.content[0].text
    except Exception:
        return None

def fallback_text(c):
    p = c["expense_change_pct"]; top = list(c["category_change"].items())[:2]
    if p is None: return "Not enough history to compare with last month."
    d = "increased" if p > 0 else "decreased"
    return f"Your spending {d} by {abs(p)}% vs last month. Biggest changes: " + ", ".join(f"{k} ({v:+,.0f})" for k, v in top) + "."
