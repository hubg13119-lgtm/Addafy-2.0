import streamlit as st

def render():
    user = st.session_state.user

    # ── Hero ─────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="hero">
      <div class="hero-eyebrow">⚡ Transform Your Screen Time</div>
      <div class="hero-title">Turn Daily Challenges<br>Into <em>Epic Achievements</em></div>
      <div class="hero-sub">
        Join Addafy and make every moment count. Complete fun challenges,
        earn rewards, and level up your knowledge while building positive habits.
      </div>
    </div>
    """, unsafe_allow_html=True)

    if user:
        c1, c2, c3 = st.columns([1, 1, 2])
        with c1:
            if st.button("⚡ Today's Challenges", type="primary", use_container_width=True):
                st.session_state.page = "challenge"; st.rerun()
        with c2:
            if st.button("🏆 Leaderboard", use_container_width=True):
                st.session_state.page = "leaderboard"; st.rerun()
    else:
        c1, c2, c3 = st.columns([1, 1, 2])
        with c1:
            if st.button("🚀 Get Started Free", type="primary", use_container_width=True):
                st.session_state.page = "signup"; st.rerun()
        with c2:
            if st.button("🔐 Login", use_container_width=True):
                st.session_state.page = "login"; st.rerun()

    st.markdown("<hr class='div'>", unsafe_allow_html=True)

    # ── Stats ─────────────────────────────────────────────────────────────────
    st.markdown("<div class='sec-head' style='text-align:center'>Platform at a Glance</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub' style='text-align:center;margin-bottom:20px'>Real numbers, real growth</div>", unsafe_allow_html=True)

    for col, val, lbl in zip(
        st.columns(4),
        ["10K+","6","97%","∞"],
        ["Active Players","Daily Challenges","Satisfaction","Knowledge Gained"]
    ):
        col.markdown(f"<div class='stat-tile'><div class='val'>{val}</div><div class='lbl'>{lbl}</div></div>", unsafe_allow_html=True)

    st.markdown("<hr class='div'>", unsafe_allow_html=True)

    # ── Features ──────────────────────────────────────────────────────────────
    st.markdown("<div class='sec-head' style='text-align:center'>Why Addafy?</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub' style='text-align:center;margin-bottom:20px'>Everything you need to turn screen time into growth time</div>", unsafe_allow_html=True)

    feats = [
        ("⚡","Daily Challenges","Fresh knowledge, creative, and fitness challenges every single day."),
        ("🤖","Buddy AI","Claude-powered AI assistant for hints, facts, and motivation."),
        ("🏆","Live Leaderboard","Compete globally. Climb ranks, earn medals, flaunt your streak."),
        ("🪙","Coin Rewards","Complete challenges to earn coins. Harder = more rewards."),
        ("🔥","Streak System","Stay consistent. Break the chain and start over — it's addictive!"),
        ("🔒","Safe Community","Positive-only platform. No toxic content. Just growth and fun."),
    ]
    for row in [feats[:3], feats[3:]]:
        cols = st.columns(3)
        for col, (icon, title, desc) in zip(cols, row):
            col.markdown(f"""
            <div class="card">
              <div class="card-icon">{icon}</div>
              <div class="card-title">{title}</div>
              <div class="card-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<hr class='div'>", unsafe_allow_html=True)

    # ── How it works ─────────────────────────────────────────────────────────
    st.markdown("<div class='sec-head' style='text-align:center'>How It Works</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub' style='text-align:center;margin-bottom:20px'>Three steps to transform your daily routine</div>", unsafe_allow_html=True)

    for col, num, title, desc in zip(
        st.columns(3),
        ["01","02","03"],
        ["Create Account","Pick a Challenge","Earn & Climb"],
        ["Sign up free in 30 seconds. No credit card needed.",
         "Choose from knowledge, creative, or fitness challenges daily.",
         "Complete challenges, earn coins, and rise on the leaderboard!"]
    ):
        col.markdown(f"""
        <div class="card" style="text-align:center">
          <div style="font-family:'Syne',sans-serif;font-size:2.2rem;font-weight:800;
                      background:linear-gradient(135deg,#7c6af7,#e84cbb);
                      -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                      margin-bottom:10px">{num}</div>
          <div class="card-title">{title}</div>
          <div class="card-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    if not user:
        _, mid, _ = st.columns([1, 2, 1])
        with mid:
            if st.button("🚀 Start Your Journey Today!", type="primary", use_container_width=True):
                st.session_state.page = "signup"; st.rerun()
