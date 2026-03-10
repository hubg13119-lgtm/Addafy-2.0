import streamlit as st
from utils.auth import login_user

def render():
    st.markdown("<br>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        st.markdown("""
        <div class="auth-box">
          <div class="auth-title">Welcome Back 👋</div>
          <div class="auth-sub">Log in to continue your streak and keep earning coins.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            email    = st.text_input("Email Address", placeholder="you@example.com")
            password = st.text_input("Password",      placeholder="••••••••", type="password")
            st.markdown("<br>", unsafe_allow_html=True)
            go = st.form_submit_button("Login →", type="primary", use_container_width=True)

        if go:
            if not email or not password:
                st.error("Please fill in both fields.")
            else:
                with st.spinner("Checking credentials..."):
                    user, msg = login_user(email, password)
                if user:
                    st.session_state.user = user
                    st.success(f"✅ {msg}")
                    st.session_state.page = "home"
                    st.rerun()
                else:
                    st.error(f"❌ {msg}")

        st.markdown("<br>", unsafe_allow_html=True)
        st.info("💡 **Demo account:** `demo@addafy.com` / `demo123`")
        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("<div style='text-align:center;font-size:0.85rem;color:#a09dc0;padding-top:8px'>No account?</div>", unsafe_allow_html=True)
        with c2:
            if st.button("📝 Sign Up Free", use_container_width=True):
                st.session_state.page = "signup"; st.rerun()
