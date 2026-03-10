import streamlit as st

st.set_page_config(
    page_title="Addafy – Daily Challenges",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load CSS ────────────────────────────────────────────────────────────────
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Session defaults ────────────────────────────────────────────────────────
for key, default in [
    ("user", None),
    ("page", "home"),
    ("buddy_msgs", []),
    ("buddy_api", []),
]:
    if key not in st.session_state:
        st.session_state[key] = default

# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="adfy-logo">
      <div class="adfy-logo-mark">⚡</div>
      <div class="adfy-logo-text">Add<span>afy</span></div>
    </div>
    """, unsafe_allow_html=True)

    user = st.session_state.user

    if user:
        uname  = user.get("username", "Player")
        coins  = user.get("coins", 0)
        streak = user.get("streak", 0)
        st.markdown(f"""
        <div class="sb-user">
          👤 <strong>{uname}</strong><br>
          🪙 {coins} coins &nbsp;·&nbsp; 🔥 {streak}d streak
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="sb-label">Navigation</div>', unsafe_allow_html=True)

        nav = [
            ("🏠  Home",             "home"),
            ("⚡  Daily Challenges", "challenge"),
            ("🏆  Leaderboard",      "leaderboard"),
            ("🤖  Buddy AI",         "buddy_ai"),
            ("👤  My Profile",       "profile"),
        ]
        for label, pg in nav:
            if st.button(label, key=f"nav_{pg}", use_container_width=True):
                st.session_state.page = pg
                st.rerun()

        st.markdown('<hr class="sb-sep">', unsafe_allow_html=True)
        if st.button("🚪  Logout", key="nav_logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.page = "home"
            st.session_state.buddy_msgs = []
            st.session_state.buddy_api  = []
            st.rerun()
    else:
        st.markdown('<div class="sb-label">Menu</div>', unsafe_allow_html=True)
        for label, pg in [("🏠  Home", "home"), ("🏆  Leaderboard", "leaderboard")]:
            if st.button(label, key=f"nav_{pg}", use_container_width=True):
                st.session_state.page = pg
                st.rerun()

        st.markdown('<hr class="sb-sep">', unsafe_allow_html=True)
        st.markdown('<div class="sb-label">Account</div>', unsafe_allow_html=True)
        if st.button("🔐  Login",    key="nav_login",  use_container_width=True):
            st.session_state.page = "login";  st.rerun()
        if st.button("📝  Sign Up",  key="nav_signup", use_container_width=True):
            st.session_state.page = "signup"; st.rerun()

    st.markdown('<hr class="sb-sep">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:0.72rem;color:#6b6890;text-align:center">Made by Afnan & Falak · 2025</div>', unsafe_allow_html=True)

# ── Page routing ─────────────────────────────────────────────────────────────
pg = st.session_state.page

def need_login(dest):
    st.warning("⚠️ Please login to access this page.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🔐 Login",   type="primary", use_container_width=True): st.session_state.page = "login";  st.rerun()
    with c2:
        if st.button("📝 Sign Up", use_container_width=True):                 st.session_state.page = "signup"; st.rerun()

if pg == "home":
    from pages.home import render; render()

elif pg == "login":
    from pages.login import render; render()

elif pg == "signup":
    from pages.signup import render; render()

elif pg == "challenge":
    if not st.session_state.user: need_login("challenge")
    else:
        from pages.challenge import render; render()

elif pg == "leaderboard":
    from pages.leaderboard import render; render()

elif pg == "buddy_ai":
    if not st.session_state.user: need_login("buddy_ai")
    else:
        from pages.buddy_ai import render; render()

elif pg == "profile":
    if not st.session_state.user: need_login("profile")
    else:
        from pages.profile import render; render()
