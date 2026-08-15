import streamlit as st
import json, hashlib, os, re, time

USERS_FILE = "users.json"

MINI_SPLASH = """
<div style="position:fixed;inset:0;background:#060e1c;display:flex;
  align-items:center;justify-content:center;z-index:9999">
<style>
@keyframes draw{0%{stroke-dashoffset:900;opacity:0}8%{opacity:1}70%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:1}}
@keyframes ringIn{0%{stroke-dashoffset:880;opacity:0}25%{opacity:.4}100%{stroke-dashoffset:0;opacity:.1}}
@keyframes glw{0%,100%{opacity:.06}50%{opacity:.18}}
@keyframes shine{0%,85%{opacity:0}100%{opacity:.35}}
</style>
<div style="position:relative;display:flex;align-items:center;justify-content:center">
  <div style="position:absolute;width:320px;height:320px;border-radius:50%;
    background:radial-gradient(circle,rgba(59,130,246,.07) 0%,transparent 68%);
    animation:glw 3s ease-in-out infinite"></div>
  <svg width="220" height="220" viewBox="0 0 300 300">
    <defs>
      <linearGradient id="sg2" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#bfdbfe"/>
        <stop offset="35%" stop-color="#93c5fd"/>
        <stop offset="65%" stop-color="#818cf8"/>
        <stop offset="100%" stop-color="#c084fc"/>
      </linearGradient>
      <linearGradient id="rg2" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#3b82f6" stop-opacity=".8"/>
        <stop offset="60%" stop-color="#7c3aed" stop-opacity=".3"/>
        <stop offset="100%" stop-color="#3b82f6" stop-opacity="0"/>
      </linearGradient>
      <filter id="sf2">
        <feGaussianBlur stdDeviation="1.2" result="b"/>
        <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
    </defs>
    <circle cx="150" cy="150" r="138" fill="none" stroke="url(#rg2)"
      stroke-width=".8" stroke-dasharray="880" stroke-dashoffset="880"
      style="animation:ringIn 2.5s cubic-bezier(.4,0,.2,1) .1s forwards;transform-origin:150px 150px"/>
    <path d="M 193,109 C 178,82 148,68 120,73 C 76,81 54,120 63,162
             C 72,204 113,224 153,213 C 181,205 200,184 202,160 L 202,142 L 152,142"
      fill="none" stroke="url(#sg2)" stroke-width="11"
      stroke-linecap="round" stroke-linejoin="round" filter="url(#sf2)"
      stroke-dasharray="900" stroke-dashoffset="900"
      style="animation:draw 1.8s cubic-bezier(.4,0,.2,1) .2s forwards"/>
    <path d="M 193,109 C 182,88 162,76 140,73"
      fill="none" stroke="#e0f2fe" stroke-width="3"
      stroke-linecap="round" opacity="0"
      stroke-dasharray="900" stroke-dashoffset="900"
      style="animation:draw 2s ease .3s forwards, shine .4s ease 2s forwards"/>
  </svg>
</div>
</div>
"""

CSS = """
<style>
body,.stApp{background:#060e1c!important}
.ticker{background:#060e1c;border-bottom:1px solid #1a2740;
  padding:8px 24px;display:flex;gap:28px;overflow-x:auto;white-space:nowrap}
.ti{display:inline-flex;align-items:center;gap:6px;flex-shrink:0}
.tn{color:#8892a4;font-size:11px;font-weight:500}
.tv{color:#e2e8f0;font-size:11px;font-weight:600}
.up{color:#22c55e;font-size:10px}
.dn{color:#ef4444;font-size:10px}
.err{background:#1f0a0a;border:1px solid #7f1d1d;border-radius:8px;
  padding:10px 14px;color:#fca5a5;font-size:12px;margin-bottom:12px}
.ok{background:#052e16;border:1px solid #14532d;border-radius:8px;
  padding:10px 14px;color:#86efac;font-size:12px;margin-bottom:12px}
</style>
"""

TICKER = """
<div class="ticker">
  <div class="ti"><span class="tn">NIFTY 50</span><span class="tv">24,531</span><span class="up">▲ 0.84%</span></div>
  <div class="ti"><span class="tn">SENSEX</span><span class="tv">80,742</span><span class="up">▲ 0.91%</span></div>
  <div class="ti"><span class="tn">BANKNIFTY</span><span class="tv">52,318</span><span class="dn">▼ 0.23%</span></div>
  <div class="ti"><span class="tn">TCS</span><span class="tv">3,842</span><span class="up">▲ 1.20%</span></div>
  <div class="ti"><span class="tn">RELIANCE</span><span class="tv">2,891</span><span class="up">▲ 1.10%</span></div>
  <div class="ti"><span class="tn">INFY</span><span class="tv">1,924</span><span class="dn">▼ 0.30%</span></div>
  <div class="ti"><span class="tn">HDFCBANK</span><span class="tv">1,712</span><span class="up">▲ 0.75%</span></div>
  <div class="ti"><span class="tn">WIPRO</span><span class="tv">564</span><span class="dn">▼ 0.40%</span></div>
</div>
"""

def _hash(pw): return hashlib.sha256(pw.encode()).hexdigest()
def _load():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE) as f: return json.load(f)
    return {}
def _save(u):
    with open(USERS_FILE,"w") as f: json.dump(u,f,indent=2)
def _valid_email(e): return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$",e))
def _initials(n): return "".join(w[0].upper() for w in n.split()[:2])

def show_auth_page():
    st.markdown(CSS, unsafe_allow_html=True)

    # topbar
    st.markdown("""
    <div style="background:#0d1526;border-bottom:1px solid #1a2740;
      padding:12px 24px;display:flex;align-items:center;justify-content:space-between">
      <div style="color:#3b82f6;font-size:17px;font-weight:800;letter-spacing:.04em">
        G<span style="color:#e2e8f0"> · TRADE</span></div>
      <div style="color:#8892a4;font-size:11px">NSE India · Top 30 Stocks</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(TICKER, unsafe_allow_html=True)

    if "auth_tab" not in st.session_state:
        st.session_state.auth_tab = "login"

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.markdown("""
        <div style="text-align:center;margin-bottom:20px">
          <div style="color:#3b82f6;font-size:22px;font-weight:800;letter-spacing:.06em">
            G <span style="color:#e2e8f0">· TRADE</span></div>
          <div style="color:#8892a4;font-size:12px;margin-top:4px">
            Portfolio Optimizer · NSE India</div>
        </div>
        """, unsafe_allow_html=True)

        t1, t2 = st.columns(2)
        with t1:
            if st.button("Sign in", use_container_width=True,
                type="primary" if st.session_state.auth_tab=="login" else "secondary"):
                st.session_state.auth_tab="login"; st.rerun()
        with t2:
            if st.button("Create account", use_container_width=True,
                type="primary" if st.session_state.auth_tab=="signup" else "secondary"):
                st.session_state.auth_tab="signup"; st.rerun()

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        if st.session_state.auth_tab == "login":
            _login_form(col)
        else:
            _signup_form(col)

        st.markdown("""
        <div style="display:flex;align-items:center;gap:10px;margin:14px 0">
          <div style="flex:1;height:1px;background:#1e2d45"></div>
          <div style="color:#3d4d63;font-size:11px">or</div>
          <div style="flex:1;height:1px;background:#1e2d45"></div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🔵  Continue with Google", use_container_width=True):
            _google_signin()

def _login_form(col):
    with st.form("login_form"):
        email    = st.text_input("Email", placeholder="you@example.com")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit   = st.form_submit_button("Sign in", use_container_width=True, type="primary")
    if submit:
        if not email or not password:
            st.markdown("<div class='err'>Please fill in all fields.</div>", unsafe_allow_html=True); return
        users = _load(); email = email.strip().lower()
        if email not in users:
            st.markdown("<div class='err'>No account found. Please create one.</div>", unsafe_allow_html=True); return
        if users[email]["password"] != _hash(password):
            st.markdown("<div class='err'>Incorrect password. Try again.</div>", unsafe_allow_html=True); return
        _login_success(users[email]["name"], email, "email")

def _signup_form(col):
    with st.form("signup_form"):
        name     = st.text_input("Full name", placeholder="Arun Kumar")
        email    = st.text_input("Email", placeholder="you@example.com")
        password = st.text_input("Create password", type="password", placeholder="Min 6 characters")
        confirm  = st.text_input("Confirm password", type="password", placeholder="Repeat password")
        submit   = st.form_submit_button("Create account", use_container_width=True, type="primary")
    if submit:
        email = email.strip().lower(); name = name.strip()
        if not all([name,email,password,confirm]):
            st.markdown("<div class='err'>Please fill in all fields.</div>", unsafe_allow_html=True); return
        if not _valid_email(email):
            st.markdown("<div class='err'>Enter a valid email address.</div>", unsafe_allow_html=True); return
        if len(password) < 6:
            st.markdown("<div class='err'>Password must be at least 6 characters.</div>", unsafe_allow_html=True); return
        if password != confirm:
            st.markdown("<div class='err'>Passwords do not match.</div>", unsafe_allow_html=True); return
        users = _load()
        if email in users:
            st.markdown("<div class='err'>Account already exists. Please sign in.</div>", unsafe_allow_html=True); return
        users[email] = {"name":name,"password":_hash(password),"method":"email"}
        _save(users)
        st.markdown("<div class='ok'>Account created! Signing you in...</div>", unsafe_allow_html=True)
        time.sleep(1)
        _login_success(name, email, "email")

def _google_signin():
    users = _load()
    ge, gn = "demo.google@gmail.com", "Google User"
    if ge not in users:
        users[ge] = {"name":gn,"password":"","method":"google"}; _save(users)
    _login_success(gn, ge, "google")

def _login_success(name, email, method):
    st.components.v1.html(MINI_SPLASH, height=700)
    time.sleep(2)
    st.session_state.logged_in = True
    st.session_state.user = {
        "name":name,"email":email,"method":method,
        "initials":_initials(name)
    }
    st.rerun()
