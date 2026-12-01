import csv, io, re
from datetime import date
from django.contrib.auth.models import User
from django.db.models import Q
from django.http import HttpResponse
from rest_framework import viewsets, status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import *
from .serializers import *
from . import analytics as A

class UserScoped(viewsets.ModelViewSet):
    def get_queryset(self): return self.queryset.filter(user=self.request.user)   # isolation
    def perform_create(self, s): s.save(user=self.request.user)

class AccountV(UserScoped): queryset = Account.objects.all(); serializer_class = AccountS
class CategoryV(UserScoped): queryset = Category.objects.all(); serializer_class = CategoryS
class BudgetV(UserScoped): queryset = Budget.objects.all(); serializer_class = BudgetS
class GoalV(UserScoped): queryset = Goal.objects.all(); serializer_class = GoalS

class TransactionV(UserScoped):
    queryset = Transaction.objects.all(); serializer_class = TransactionS
    def get_queryset(self):
        qs = super().get_queryset(); p = self.request.query_params
        if p.get("category"): qs = qs.filter(category_id=p["category"])
        if p.get("kind"): qs = qs.filter(kind=p["kind"])
        if p.get("from"): qs = qs.filter(date__gte=p["from"])
        if p.get("to"): qs = qs.filter(date__lte=p["to"])
        if p.get("min"): qs = qs.filter(amount__gte=p["min"])
        if p.get("max"): qs = qs.filter(amount__lte=p["max"])
        if p.get("q"): qs = qs.filter(Q(merchant__icontains=p["q"]) | Q(note__icontains=p["q"]))
        return qs

@api_view(["POST"])
@permission_classes([AllowAny])
def signup(request):
    u, pw = request.data.get("username", ""), request.data.get("password", "")
    if len(pw) < 8 or not u or User.objects.filter(username=u).exists():
        return Response({"error": "Invalid or taken username, or password under 8 chars"}, status=400)
    user = User.objects.create_user(u, request.data.get("email", ""), pw)
    for n in ["Food", "Travel", "Shopping", "Education", "Bills"]: Category.objects.create(user=user, name=n)
    Account.objects.create(user=user, name="Cash", type="cash")
    return Response({"token": Token.objects.create(user=user).key})

@api_view(["POST"])
def logout(request):
    Token.objects.filter(user=request.user).delete(); return Response(status=204)

def month_of(request): return request.query_params.get("month") or date.today().strftime("%Y-%m")

@api_view(["GET"])
def dashboard(request):
    df, m = A.frame(request.user), month_of(request)
    spent = A.month_summary(df, m)["by_category"]
    budgets = [{"category": b.category.name if b.category else "Overall", "limit": float(b.limit),
                "spent": sum(spent.values()) if not b.category else spent.get(b.category.name, 0)}
               for b in Budget.objects.filter(user=request.user, month=m)]
    for b in budgets: b["over"] = b["spent"] > b["limit"]
    return Response({"summary": A.month_summary(df, m), "budgets": budgets, "forecast": A.forecast(df),
                     "anomalies": A.anomalies(df), "goals": GoalS(Goal.objects.filter(user=request.user), many=True).data})

@api_view(["GET"])
def report(request):
    df, period = A.frame(request.user), request.query_params.get("period", "monthly")
    if df.empty: return Response([])
    key = {"monthly": df.month, "quarterly": df.date.dt.to_period("Q").astype(str), "yearly": df.date.dt.year.astype(str)}[period]
    g = df.groupby([key, "kind"]).amount.sum().unstack(fill_value=0)
    g = g.reindex(columns=["income", "expense"], fill_value=0); g["balance"] = g.income - g.expense
    return Response(g.round(2).reset_index().rename(columns={"index": "period", g.index.name or "index": "period"}).to_dict("records"))

@api_view(["GET"])
def insights(request):
    df, m = A.frame(request.user), month_of(request)
    facts = A.compare(df, m)
    return Response({"facts": facts, "text": A.narrate(facts) or A.fallback_text(facts)})

@api_view(["POST"])
def ask(request):
    q, df, m = request.data.get("question", ""), A.frame(request.user), date.today().strftime("%Y-%m")
    facts = {"comparison": A.compare(df, m), "forecast": A.forecast(df)}
    ans = A.narrate(facts, q)
    return Response({"answer": ans or ("(Set ANTHROPIC_API_KEY for free-form answers) " + A.fallback_text(facts["comparison"])), "facts": facts})

@api_view(["GET"])
def export_csv(request):
    r = HttpResponse(content_type="text/csv"); r["Content-Disposition"] = 'attachment; filename="transactions.csv"'
    w = csv.writer(r); w.writerow(["date", "kind", "amount", "category", "merchant", "account", "note"])
    for t in Transaction.objects.filter(user=request.user):
        w.writerow([t.date, t.kind, t.amount, t.category.name if t.category else "", t.merchant, t.account.name, t.note])
    return r

@api_view(["GET"])
def export_pdf(request):
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=A4); y = 800
    c.drawString(40, y, f"Transactions - {request.user.username}")
    for t in Transaction.objects.filter(user=request.user)[:45]:
        y -= 16; c.drawString(40, y, f"{t.date}  {t.kind:8} {t.amount:>10}  {t.merchant[:30]}")
    c.save(); r = HttpResponse(buf.getvalue(), content_type="application/pdf")
    r["Content-Disposition"] = 'attachment; filename="report.pdf"'; return r

CATS = {"Food": "restaurant|cafe|pizza|mart|grocer|swiggy|zomato", "Travel": "uber|ola|fuel|petrol|rail|flight",
        "Shopping": "mall|amazon|flipkart|store", "Bills": "electric|recharge|bill|broadband", "Education": "book|course|college"}

@api_view(["POST"])
def scan_receipt(request):
    """OCR only SUGGESTS values; the user verifies, then saves via POST /transactions/."""
    import cv2, numpy as np, pytesseract
    img = cv2.imdecode(np.frombuffer(request.FILES["image"].read(), np.uint8), cv2.IMREAD_GRAYSCALE)
    img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    text = pytesseract.image_to_string(img)
    nums = [float(x.replace(",", "")) for x in re.findall(r"(\d[\d,]*\.\d{2})", text)]
    dt = re.search(r"(\d{2})[/-](\d{2})[/-](\d{4})", text)
    cat = next((k for k, v in CATS.items() if re.search(v, text, re.I)), "Uncategorized")
    return Response({"amount": max(nums) if nums else None,
                     "date": f"{dt[3]}-{dt[2]}-{dt[1]}" if dt else None,
                     "merchant": (text.strip().splitlines() or [""])[0][:60], "suggested_category": cat, "raw": text})
