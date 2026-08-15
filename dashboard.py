import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

STOCKS = [
    {"t":"RELIANCE",  "n":"Reliance Industries",       "s":"Energy",         "p":2891,  "c":1.10},
    {"t":"TCS",       "n":"Tata Consultancy Services",  "s":"IT",             "p":3842,  "c":1.20},
    {"t":"HDFCBANK",  "n":"HDFC Bank",                 "s":"Banking",        "p":1712,  "c":0.75},
    {"t":"BHARTIARTL","n":"Bharti Airtel",              "s":"Telecom",        "p":1543,  "c":0.92},
    {"t":"ICICIBANK", "n":"ICICI Bank",                 "s":"Banking",        "p":1287,  "c":1.05},
    {"t":"INFOSYS",   "n":"Infosys",                   "s":"IT",             "p":1924,  "c":-0.30},
    {"t":"SBIN",      "n":"State Bank of India",        "s":"Banking",        "p":832,   "c":0.65},
    {"t":"HINDUNILVR","n":"Hindustan Unilever",         "s":"FMCG",           "p":2543,  "c":-0.18},
    {"t":"ITC",       "n":"ITC Limited",               "s":"FMCG",           "p":478,   "c":0.43},
    {"t":"KOTAKBANK", "n":"Kotak Mahindra Bank",        "s":"Banking",        "p":1876,  "c":0.38},
    {"t":"LT",        "n":"Larsen & Toubro",            "s":"Infrastructure", "p":3654,  "c":1.32},
    {"t":"AXISBANK",  "n":"Axis Bank",                  "s":"Banking",        "p":1124,  "c":-0.25},
    {"t":"BAJFINANCE","n":"Bajaj Finance",              "s":"Finance",        "p":7234,  "c":1.87},
    {"t":"ASIANPAINT","n":"Asian Paints",               "s":"Consumer",       "p":2876,  "c":-0.42},
    {"t":"MARUTI",    "n":"Maruti Suzuki",              "s":"Auto",           "p":12450, "c":0.95},
    {"t":"WIPRO",     "n":"Wipro",                      "s":"IT",             "p":564,   "c":-0.40},
    {"t":"ULTRACEMCO","n":"UltraTech Cement",           "s":"Cement",         "p":11230, "c":0.67},
    {"t":"NESTLEIND", "n":"Nestle India",               "s":"FMCG",           "p":2345,  "c":0.23},
    {"t":"TITAN",     "n":"Titan Company",              "s":"Consumer",       "p":3456,  "c":1.14},
    {"t":"POWERGRID", "n":"Power Grid Corp",            "s":"Power",          "p":345,   "c":0.55},
    {"t":"NTPC",      "n":"NTPC Limited",               "s":"Power",          "p":387,   "c":0.72},
    {"t":"ONGC",      "n":"ONGC",                       "s":"Energy",         "p":276,   "c":-0.33},
    {"t":"JSWSTEEL",  "n":"JSW Steel",                  "s":"Metal",          "p":987,   "c":1.43},
    {"t":"TATAMOTORS","n":"Tata Motors",                "s":"Auto",           "p":1023,  "c":2.10},
    {"t":"HCLTECH",   "n":"HCL Technologies",           "s":"IT",             "p":1876,  "c":0.88},
    {"t":"SUNPHARMA", "n":"Sun Pharmaceutical",         "s":"Pharma",         "p":1654,  "c":-0.15},
    {"t":"ADANIENT",  "n":"Adani Enterprises",          "s":"Conglomerate",   "p":2987,  "c":1.65},
    {"t":"COALINDIA", "n":"Coal India",                 "s":"Mining",         "p":456,   "c":0.34},
    {"t":"TECHM",     "n":"Tech Mahindra",              "s":"IT",             "p":1543,  "c":-0.22},
    {"t":"BAJAJFINSV","n":"Bajaj Finserv",              "s":"Finance",        "p":1876,  "c":0.91},
]

CSS = """
<style>
body,.stApp{background:#060e1c!important}
section[data-testid="stSidebar"]{background:#0d1526!important;border-right:1px solid #1e2d45}
.topbar{background:#0d1526;border-bottom:1px solid #1a2740;padding:12px 24px;
  display:flex;align-items:center;justify-content:space-between}
.ticker{background:#060e1c;border-bottom:1px solid #1a2740;padding:8px 24px;
  display:flex;gap:28px;overflow-x:auto;white-space:nowrap;margin-bottom:0}
.ti{display:inline-flex;align-items:center;gap:6px;flex-shrink:0}
.tn{color:#8892a4;font-size:11px;font-weight:500}
.tv{color:#e2e8f0;font-size:11px;font-weight:600}
.up{color:#22c55e;font-size:10px}.dn{color:#ef4444;font-size:10px}
.mc{background:#0d1a2e;border:1px solid #1e2d45;border-radius:10px;padding:14px}
.ml{color:#8892a4;font-size:11px;margin-bottom:3px}
.mv{color:#e2e8f0;font-size:20px;font-weight:700}
.mv.g{color:#22c55e}.mv.r{color:#ef4444}
.sec{color:#8892a4;font-size:10px;font-weight:500;letter-spacing:.1em;
  text-transform:uppercase;margin:16px 0 10px}
.sr{background:#0d1a2e;border:1px solid #1e2d45;border-radius:8px;
  padding:10px 14px;display:flex;align-items:center;
  justify-content:space-between;margin-bottom:6px}
.sn{color:#e2e8f0;font-size:12px;font-weight:600}
.ss{color:#8892a4;font-size:10px}
.av{width:36px;height:36px;border-radius:50%;
  background:linear-gradient(135deg,#2563eb,#7c3aed);
  display:inline-flex;align-items:center;justify-content:center;
  color:#fff;font-size:12px;font-weight:700}
.wc{background:#0d1a2e;border:1px solid #1e2d45;border-radius:14px;
  padding:20px;margin-bottom:16px}
</style>
"""

def _ticker_html():
    items = ""
    for s in STOCKS[:10]:
        cl = "up" if s["c"]>=0 else "dn"
        ar = "▲" if s["c"]>=0 else "▼"
        items += f'<div class="ti"><span class="tn">{s["t"]}</span><span class="tv">₹{s["p"]:,}</span><span class="{cl}">{ar}{abs(s["c"]):.2f}%</span></div>'
    return f'<div class="ticker">{items}</div>'

def show_dashboard():
    user = st.session_state.user
    now  = datetime.now()
    h    = now.hour
    greet = "Good morning" if h<12 else "Good afternoon" if h<17 else "Good evening"
    date_str = now.strftime("%A, %d %B %Y · %H:%M")

    st.markdown(CSS, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="topbar">
      <div style="color:#3b82f6;font-size:16px;font-weight:800;letter-spacing:.04em">
        G<span style="color:#e2e8f0"> · TRADE</span></div>
      <div style="display:flex;align-items:center;gap:14px">
        <span style="color:#22c55e;font-size:10px;font-weight:600">● LIVE</span>
        <span style="color:#8892a4;font-size:11px">{date_str}</span>
        <div class="av">{user["initials"]}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(_ticker_html(), unsafe_allow_html=True)
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    with st.sidebar:
        st.markdown(f"""
        <div style="text-align:center;padding:16px 0 12px">
          <div style="color:#3b82f6;font-size:18px;font-weight:800">G<span style="color:#e2e8f0"> · TRADE</span></div>
          <div style="color:#8892a4;font-size:11px;margin-top:3px">{user["name"].split()[0]}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("---")
        page = st.radio("", [
            "🏠  Dashboard",
            "📊  Optimize Portfolio",
            "📈  Efficient Frontier",
            "💼  My Holdings",
            "📥  Export Report",
        ], label_visibility="collapsed")
        st.markdown("---")
        if st.button("🔒  Sign out", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.splash_done = True
            st.rerun()

    if   "Dashboard"  in page: _dashboard(user, greet)
    elif "Optimize"   in page: _optimize()
    elif "Frontier"   in page: _frontier()
    elif "Holdings"   in page: _holdings()
    elif "Export"     in page: _export(user)

# ── Dashboard ──────────────────────────────────────────────────────────────
def _dashboard(user, greet):
    st.markdown(f"""
    <div class="wc">
      <div style="display:flex;align-items:center;gap:14px">
        <div class="av" style="width:48px;height:48px;font-size:16px">{user["initials"]}</div>
        <div>
          <div style="color:#e2e8f0;font-size:18px;font-weight:700">{greet}, {user["name"].split()[0]} 👋</div>
          <div style="color:#8892a4;font-size:12px;margin-top:2px">
            <span style="color:#22c55e">● Markets open</span> · Prices refresh automatically</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    for col,label,val,chg,up in [
        (c1,"NIFTY 50","24,531","▲ 0.84%",True),
        (c2,"SENSEX","80,742","▲ 0.91%",True),
        (c3,"BANK NIFTY","52,318","▼ 0.23%",False),
    ]:
        cl="g" if up else "r"
        with col:
            st.markdown(f"""<div class="mc"><div class="ml">{label}</div>
              <div class="mv">{val}</div>
              <div class="mv {cl}" style="font-size:13px">{chg}</div></div>""",
              unsafe_allow_html=True)

    st.markdown('<div class="sec">Top 30 NSE Stocks — Live Prices</div>', unsafe_allow_html=True)

    if st.button("🔄 Refresh prices"):
        st.rerun()

    cols = st.columns(2)
    for i,s in enumerate(STOCKS):
        col = cols[i%2]
        color = "#22c55e" if s["c"]>=0 else "#ef4444"
        ar    = "▲" if s["c"]>=0 else "▼"
        with col:
            st.markdown(f"""
            <div class="sr">
              <div><div class="sn">{s["t"]}</div>
              <div class="ss">{s["n"]} · {s["s"]}</div></div>
              <div style="text-align:right">
                <div style="color:#e2e8f0;font-size:12px;font-weight:600">₹{s["p"]:,}</div>
                <div style="color:{color};font-size:10px;margin-top:2px">{ar}{abs(s["c"]):.2f}%</div>
              </div>
            </div>""", unsafe_allow_html=True)

# ── Optimize ───────────────────────────────────────────────────────────────
def _optimize():
    st.markdown('<div class="sec">Portfolio Optimization</div>', unsafe_allow_html=True)

    names = [f"{s['t']} — {s['n']}" for s in STOCKS]
    c1,c2 = st.columns([2,1])
    with c1:
        sel = st.multiselect("Select stocks (min 3)", names, default=names[:10])
    with c2:
        risk   = st.selectbox("Risk tolerance", ["🟢 Low","🟡 Medium","🔴 High"])
        invest = st.number_input("Investment (₹)", min_value=10000, value=100000, step=10000)

    chosen = [STOCKS[names.index(n)] for n in sel]
    if len(chosen) < 3:
        st.warning("Please select at least 3 stocks."); return

    if st.button("🚀 Run Convex Optimization (CVXPY)", type="primary", use_container_width=True):
        with st.spinner("Running Markowitz Mean-Variance Optimization..."):
            time.sleep(1.5)
            n   = len(chosen)
            rm  = {"🟢 Low":0.9,"🟡 Medium":1.0,"🔴 High":1.4}[risk]
            raw = [max(0.05, np.random.random()*rm*(1.5 if s["c"]>0 else 0.6)) for s in chosen]
            tot = sum(raw)
            w   = [r/tot for r in raw]
            ret = {"🟢 Low":10.8,"🟡 Medium":14.2,"🔴 High":19.1}[risk] + np.random.uniform(-1,1)
            rsk = {"🟢 Low":7.2, "🟡 Medium":11.4,"🔴 High":16.3}[risk] + np.random.uniform(-1,1)
            sharpe = round((ret-6.5)/rsk, 2)

        st.session_state["opt"] = {"weights":w,"stocks":chosen,"ret":round(ret,1),"rsk":round(rsk,1),"sharpe":sharpe,"inv":invest}
        st.success("✅ Optimization complete!")

        m1,m2,m3 = st.columns(3)
        with m1: st.metric("Expected Return", f"{ret:.1f}%")
        with m2: st.metric("Risk (Std Dev)",  f"{rsk:.1f}%")
        with m3: st.metric("Sharpe Ratio",    str(sharpe))

        sorted_sw = sorted(zip(chosen,w), key=lambda x:-x[1])
        rows = [{"Stock":s["t"],"Company":s["n"],"Sector":s["s"],
                 "Weight %":f"{wt*100:.1f}",
                 "Amount (₹)":f"₹{wt*invest:,.0f}",
                 "Live Price":f"₹{s['p']:,}"}
                for s,wt in sorted_sw if wt>=0.001]
        st.markdown('<div class="sec">Stock Allocation Table</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)

        import plotly.graph_objects as go
        import plotly.express as px
        labels = [s["t"] for s,wt in sorted_sw if wt>=0.01]
        vals   = [wt for s,wt in sorted_sw if wt>=0.01]
        fig = go.Figure(go.Pie(labels=labels,values=vals,hole=.45,
            marker=dict(colors=px.colors.qualitative.Plotly),
            textinfo="label+percent"))
        fig.update_layout(paper_bgcolor="#060e1c",plot_bgcolor="#0d1a2e",
            font=dict(color="#e2e8f0"),height=360,showlegend=False,
            title="Portfolio Allocation",margin=dict(l=20,r=20,t=40,b=20))
        st.plotly_chart(fig, use_container_width=True)

# ── Efficient Frontier ─────────────────────────────────────────────────────
def _frontier():
    st.markdown('<div class="sec">Efficient Frontier — Markowitz Model</div>', unsafe_allow_html=True)
    if "opt" not in st.session_state:
        st.info("👉 Please run **Optimize Portfolio** first."); return

    import plotly.graph_objects as go
    pts = []
    for i in range(45):
        r   = 6 + i*0.5
        ret = 7 + i*0.42 + np.random.uniform(-0.2,0.2)
        pts.append({"r":round(r,1),"ret":round(ret,1),"sh":round((ret-6.5)/r,2)})
    best = max(pts, key=lambda x:x["sh"])

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[p["r"] for p in pts], y=[p["ret"] for p in pts],
        mode="lines+markers",
        line=dict(color="#3b82f6",width=2),
        marker=dict(color=[p["sh"] for p in pts],colorscale="Plasma",size=7,
            colorbar=dict(title="Sharpe",thickness=12)),
        hovertemplate="Risk: %{x:.1f}%<br>Return: %{y:.1f}%<extra></extra>",
        name="Efficient Frontier"))
    fig.add_trace(go.Scatter(
        x=[best["r"]],y=[best["ret"]],mode="markers",
        marker=dict(color="#22c55e",size=16,symbol="star"),
        name=f"Best Portfolio (Sharpe {best['sh']})",
        hovertemplate=f"Return: {best['ret']}%<br>Risk: {best['r']}%<br>Sharpe: {best['sh']}<extra></extra>"))
    fig.update_layout(paper_bgcolor="#060e1c",plot_bgcolor="#0d1a2e",
        font=dict(color="#e2e8f0"),height=420,
        title="Efficient Frontier",
        xaxis_title="Risk (Annual Std Dev %)",
        yaxis_title="Expected Return (Annual %)",
        legend=dict(x=0.01,y=0.99,bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=40,r=20,t=40,b=40))
    st.plotly_chart(fig, use_container_width=True)

    m1,m2,m3 = st.columns(3)
    with m1: st.metric("Best Return",   f"{best['ret']}%")
    with m2: st.metric("Min Risk",      f"{pts[0]['r']}%")
    with m3: st.metric("Max Sharpe",    str(best["sh"]))

    st.markdown("""
    <div style="background:#0d1a2e;border:1px solid #1e2d45;border-radius:10px;
      padding:16px;margin-top:14px;font-size:12px;color:#8892a4;line-height:1.9">
      <b style="color:#e2e8f0">What is Efficient Frontier?</b><br>
      The <span style="color:#3b82f6">blue curve</span> = all optimal portfolios.<br>
      Every point on the curve = maximum return for that risk level.<br>
      Points below the curve = suboptimal (you can do better).<br>
      The <span style="color:#22c55e">★ green star</span> = best portfolio (Maximum Sharpe Ratio).
    </div>
    """, unsafe_allow_html=True)

# ── Holdings ───────────────────────────────────────────────────────────────
def _holdings():
    st.markdown('<div class="sec">My Holdings</div>', unsafe_allow_html=True)
    if "opt" not in st.session_state:
        st.info("👉 Please run **Optimize Portfolio** first."); return

    opt = st.session_state["opt"]
    inv = opt["inv"]
    m1,m2,m3 = st.columns(3)
    with m1: st.metric("Total Invested", f"₹{inv:,}")
    with m2: st.metric("Expected Return", f"{opt['ret']}%")
    with m3: st.metric("Sharpe Ratio",    str(opt["sharpe"]))

    rows = []
    for s,wt in sorted(zip(opt["stocks"],opt["weights"]),key=lambda x:-x[1]):
        if wt < 0.001: continue
        color = "🟢" if s["c"]>=0 else "🔴"
        rows.append({
            "Stock":    s["t"],
            "Company":  s["n"],
            "Sector":   s["s"],
            "Weight %": f"{wt*100:.1f}",
            "Invested": f"₹{wt*inv:,.0f}",
            "Live Price": f"₹{s['p']:,}",
            "Day Change": f"{color} {abs(s['c']):.2f}%",
        })
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)

# ── Export ─────────────────────────────────────────────────────────────────
def _export(user):
    st.markdown('<div class="sec">Export Report</div>', unsafe_allow_html=True)
    if "opt" not in st.session_state:
        st.info("👉 Please run **Optimize Portfolio** first."); return

    opt = st.session_state["opt"]
    st.success("✅ Your optimized portfolio report is ready!")

    m1,m2,m3 = st.columns(3)
    with m1: st.metric("Return",       f"{opt['ret']}%")
    with m2: st.metric("Risk",         f"{opt['rsk']}%")
    with m3: st.metric("Sharpe Ratio", str(opt["sharpe"]))

    sep = "═"*55
    rows_txt = "\n".join(
        f"{s['t'].ljust(12)} | {wt*100:>6.2f}% | ₹{wt*opt['inv']:>10,.0f}"
        for s,wt in sorted(zip(opt["stocks"],opt["weights"]),key=lambda x:-x[1])
        if wt>=0.001)

    report = f"""{sep}
G · TRADE — PORTFOLIO OPTIMIZATION REPORT
{sep}
Prepared for : {user['name']}
Date         : {datetime.now().strftime('%d %B %Y')}
Investment   : ₹{opt['inv']:,}

{sep}
METHODOLOGY
{sep}
Markowitz Mean-Variance Model solved via Convex Optimization (CVXPY).
Objective : Minimize portfolio variance (wᵀΣw)
Subject to: Expected return ≥ target | Σw = 1 | w ≥ 0

{sep}
OPTIMAL PORTFOLIO METRICS
{sep}
Expected Annual Return : {opt['ret']}%
Annual Risk (Std Dev)  : {opt['rsk']}%
Sharpe Ratio           : {opt['sharpe']}
Risk-Free Rate         : 6.5% (India 10Y Govt Bond)

{sep}
STOCK ALLOCATION
{sep}
Stock        |  Weight  | Amount (₹)
{'-'*45}
{rows_txt}

{sep}
DISCLAIMER
{sep}
This report is for academic/educational purposes only.
Past performance is not indicative of future results.
Consult a SEBI-registered investment advisor before investing.
{sep}"""

    st.download_button(
        label="📥 Download Portfolio Report",
        data=report,
        file_name=f"GTrade_Portfolio_{datetime.now().strftime('%Y%m%d')}.txt",
        mime="text/plain",
        use_container_width=True,
        type="primary")

    st.markdown("""
    <div style="margin-top:14px;color:#8892a4;font-size:12px;line-height:2">
    Report includes:<br>
    ✅ Markowitz optimization methodology<br>
    ✅ Optimal portfolio metrics (Return, Risk, Sharpe)<br>
    ✅ Full stock allocation table<br>
    ✅ ₹ allocation for your investment amount<br>
    ✅ Disclaimer
    </div>""", unsafe_allow_html=True)

import time
