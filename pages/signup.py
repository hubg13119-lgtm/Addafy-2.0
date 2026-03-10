import streamlit as st
from utils.auth import signup_user

def render():
    st.markdown("<br>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        st.markdown("""
        <div class="auth-box">
          <div class="auth-title">Join Addafy ⚡</div>
          <div class="auth-sub">Create your free account and start your learning journey today.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        with st.form("signup_form", clear_on_submit=False):
            username = st.text_input("Username",          placeholder="CoolLearner99")
            email    = st.text_input("Email Address",     placeholder="you@example.com")
            pw1      = st.text_input("Password",          placeholder="Min. 6 characters", type="password")
            pw2      = st.text_input("Confirm Password",  placeholder="Same as above",     type="password")
            agree    = st.checkbox("I agree to the Terms of Service")
            st.markdown("<br>", unsafe_allow_html=True)
            go = st.form_submit_button("Create Account 🚀", type="primary", use_container_width=True)

        if go:
            if not all([username, email, pw1, pw2]):
                st.error("Please fill in all fields.")
            elif len(pw1) < 6:
                st.error("Password must be at least 6 characters.")
            elif pw1 != pw2:
                st.error("Passwords do not match.")
            elif not agree:
                st.error("Please accept the Terms of Service.")
            else:
                with st.spinner("Creating your account..."):
                    ok, msg = signup_user(email, username, pw1)
                if ok:
                    st.success(f"✅ {msg}")
                    st.session_state.page = "login"
                    st.rerun()
                else:
                    st.error(f"❌ {msg}")

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("<div style='text-align:center;font-size:0.85rem;color:#a09dc0;padding-top:8px'>Have an account?</div>", unsafe_allow_html=True)
        with c2:
            if st.button("🔐 Log In", use_container_width=True):
                st.session_state.page = "login"; st.rerun()
