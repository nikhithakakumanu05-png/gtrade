import streamlit as st
import time

st.set_page_config(
    page_title="G · Trade",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from auth import show_auth_page
from dashboard import show_dashboard

st.markdown("""
<style>
#MainMenu,header,footer{visibility:hidden}
.block-container{padding:0!important;max-width:100%!important}
section[data-testid="stSidebar"]{background:#0d1526!important;border-right:1px solid #1e2d45}
</style>
""", unsafe_allow_html=True)

for k,v in {"splash_done":False,"logged_in":False,"user":None}.items():
    if k not in st.session_state:
        st.session_state[k]=v

SPLASH = """
<div style="position:fixed;inset:0;background:#060e1c;display:flex;
  align-items:center;justify-content:center;z-index:9999">
<style>
@keyframes draw{0%{stroke-dashoffset:900;opacity:0}8%{opacity:1}70%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:1}}
@keyframes ringIn{0%{stroke-dashoffset:880;opacity:0}25%{opacity:.4}100%{stroke-dashoffset:0;opacity:.1}}
@keyframes ring2In{0%{stroke-dashoffset:724;opacity:0}30%{opacity:.3}100%{stroke-dashoffset:0;opacity:.07}}
@keyframes glw{0%,100%{opacity:.06}50%{opacity:.18}}
@keyframes shine{0%,85%{opacity:0}100%{opacity:.35}}
</style>
<div style="position:relative;display:flex;align-items:center;justify-content:center">
  <div style="position:absolute;width:380px;height:380px;border-radius:50%;
    background:radial-gradient(circle,rgba(59,130,246,.07) 0%,transparent 68%);
    animation:glw 4s ease-in-out infinite"></div>
  <svg width="280" height="280" viewBox="0 0 300 300">
    <defs>
      <linearGradient id="sg" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#bfdbfe"/>
        <stop offset="35%" stop-color="#93c5fd"/>
        <stop offset="65%" stop-color="#818cf8"/>
        <stop offset="100%" stop-color="#c084fc"/>
      </linearGradient>
      <linearGradient id="rg" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#3b82f6" stop-opacity=".8"/>
        <stop offset="60%" stop-color="#7c3aed" stop-opacity=".3"/>
        <stop offset="100%" stop-color="#3b82f6" stop-opacity="0"/>
      </linearGradient>
      <filter id="sf">
        <feGaussianBlur stdDeviation="1.2" result="b"/>
        <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
    </defs>
    <circle cx="150" cy="150" r="138" fill="none" stroke="url(#rg)"
      stroke-width=".8" stroke-dasharray="880" stroke-dashoffset="880"
      style="animation:ringIn 3s cubic-bezier(.4,0,.2,1) .2s forwards;transform-origin:150px 150px"/>
    <circle cx="150" cy="150" r="115" fill="none" stroke="#1e2d45"
      stroke-width=".5" stroke-dasharray="5 6" opacity="0"
      style="animation:ring2In 3s ease .5s forwards"/>
    <path d="M 193,109 C 178,82 148,68 120,73 C 76,81 54,120 63,162
             C 72,204 113,224 153,213 C 181,205 200,184 202,160 L 202,142 L 152,142"
      fill="none" stroke="url(#sg)" stroke-width="11"
      stroke-linecap="round" stroke-linejoin="round" filter="url(#sf)"
      stroke-dasharray="900" stroke-dashoffset="900"
      style="animation:draw 2.4s cubic-bezier(.4,0,.2,1) .3s forwards"/>
    <path d="M 193,109 C 182,88 162,76 140,73"
      fill="none" stroke="#e0f2fe" stroke-width="3"
      stroke-linecap="round" opacity="0"
      stroke-dasharray="900" stroke-dashoffset="900"
      style="animation:draw 2.8s ease .5s forwards, shine .4s ease 2.5s forwards"/>
  </svg>
</div>
</div>
"""

if not st.session_state.splash_done:
    st.components.v1.html(SPLASH, height=700)
    time.sleep(3)
    st.session_state.splash_done = True
    st.rerun()
elif not st.session_state.logged_in:
    show_auth_page()
else:
    show_dashboard()
