import { useEffect, useState } from "react";
import { PieChart, Pie, Tooltip, Cell } from "recharts";

const api = async (path, opts = {}) => {
  const t = localStorage.getItem("token");
  const r = await fetch("/api" + path, { ...opts, headers: { "Content-Type": "application/json", ...(t && { Authorization: "Token " + t }), ...opts.headers } });
  return r.status === 204 ? null : r.json();
};
const inr = n => "₹" + Number(n || 0).toLocaleString("en-IN");

function Login({ onAuth }) {
  const [f, setF] = useState({ username: "", password: "" }); const [signup, setSignup] = useState(false); const [err, setErr] = useState("");
  const go = async () => {
    const d = await api(signup ? "/auth/signup/" : "/auth/login/", { method: "POST", body: JSON.stringify(f) });
    d.token ? (localStorage.setItem("token", d.token), onAuth()) : setErr(d.error || "Login failed");
  };
  return <div className="wrap card"><h2>FinSight</h2>
    <input placeholder="Username" onChange={e => setF({ ...f, username: e.target.value })} />
    <input type="password" placeholder="Password" onChange={e => setF({ ...f, password: e.target.value })} />
    <button onClick={go}>{signup ? "Sign up" : "Log in"}</button>
    <button onClick={() => setSignup(!signup)}>{signup ? "Have an account?" : "New here?"}</button><p className="bad">{err}</p></div>;
}

export default function App() {
  const [authed, setAuthed] = useState(!!localStorage.getItem("token"));
  const [dash, setDash] = useState(null), [txns, setTxns] = useState([]), [cats, setCats] = useState([]), [accts, setAccts] = useState([]);
  const [insight, setInsight] = useState(""), [q, setQ] = useState(""), [ans, setAns] = useState("");
  const [form, setForm] = useState({ kind: "expense", amount: "", date: new Date().toISOString().slice(0, 10), merchant: "" });
  const load = async () => {
    setDash(await api("/dashboard/")); setTxns((await api("/transactions/")).slice?.(0, 20) || []);
    setCats(await api("/categories/")); setAccts(await api("/accounts/")); setInsight((await api("/insights/")).text);
  };
  useEffect(() => { authed && load(); }, [authed]);
  if (!authed) return <Login onAuth={() => setAuthed(true)} />;
  const add = async () => { await api("/transactions/", { method: "POST", body: JSON.stringify({ ...form, account: form.account || accts[0]?.id }) }); load(); };
  const s = dash?.summary, pie = Object.entries(s?.by_category || {}).map(([name, value]) => ({ name, value }));
  const download = async p => { const r = await fetch("/api/export/" + p + "/", { headers: { Authorization: "Token " + localStorage.getItem("token") } });
    const a = document.createElement("a"); a.href = URL.createObjectURL(await r.blob()); a.download = "export." + p; a.click(); };
  return <div className="wrap">
    <button onClick={async () => { await api("/auth/logout/", { method: "POST" }); localStorage.clear(); setAuthed(false); }}>Logout</button>
    <div className="grid">
      <div className="card">Income<h2 className="good">{inr(s?.income)}</h2></div>
      <div className="card">Expenses<h2 className="bad">{inr(s?.expense)}</h2></div>
      <div className="card">Balance<h2>{inr(s?.balance)}</h2></div></div>
    <div className="card"><b>AI summary</b><p>{insight}</p>
      <input placeholder="Ask: where is my money going?" value={q} onChange={e => setQ(e.target.value)} />
      <button onClick={async () => setAns((await api("/ask/", { method: "POST", body: JSON.stringify({ question: q }) })).answer)}>Ask</button><p>{ans}</p></div>
    <div className="card"><b>By category</b><PieChart width={300} height={220}><Pie data={pie} dataKey="value" nameKey="name" label>
      {pie.map((_, i) => <Cell key={i} fill={`hsl(${i * 60},65%,55%)`} />)}</Pie><Tooltip /></PieChart></div>
    {dash?.anomalies?.length > 0 && <div className="card bad">⚠ {dash.anomalies.length} unusual item(s) to review (not necessarily fraud)</div>}
    {dash?.forecast?.moving_average && <div className="card">Next month estimate: {inr(dash.forecast.moving_average)} <small>({dash.forecast.caveat})</small></div>}
    {dash?.budgets.map((b, i) => <div className="card" key={i}>{b.category}: {inr(b.spent)} / {inr(b.limit)} {b.over && <b className="bad">Over budget</b>}</div>)}
    <div className="card"><b>Add transaction</b><br />
      <select onChange={e => setForm({ ...form, kind: e.target.value })}><option>expense</option><option>income</option></select>
      <input placeholder="Amount" onChange={e => setForm({ ...form, amount: e.target.value })} />
      <input type="date" value={form.date} onChange={e => setForm({ ...form, date: e.target.value })} />
      <input placeholder="Merchant" onChange={e => setForm({ ...form, merchant: e.target.value })} />
      <select onChange={e => setForm({ ...form, category: e.target.value })}><option value="">Category</option>{cats.map(c => <option key={c.id} value={c.id}>{c.name}</option>)}</select>
      <button onClick={add}>Save</button></div>
    <div className="card"><b>Recent</b> <button onClick={() => download("csv")}>CSV</button><button onClick={() => download("pdf")}>PDF</button>
      <table><tbody>{txns.map(t => <tr key={t.id}><td>{t.date}</td><td>{t.merchant}</td><td>{t.kind}</td><td>{inr(t.amount)}</td></tr>)}</tbody></table></div>
  </div>;
}
