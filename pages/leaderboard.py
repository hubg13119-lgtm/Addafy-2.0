import streamlit as st
from utils.leaderboard import get_leaderboard, user_rank

MEDALS = {1:"🥇", 2:"🥈", 3:"🥉"}

def render():
    st.markdown("<div class='sec-head'>🏆 Leaderboard</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>Top challengers this week — can you beat them?</div>", unsafe_allow_html=True)

    board = get_leaderboard(10)
    u     = st.session_state.user
    me    = u.get("username", "") if u else ""

    # ── My stats strip ────────────────────────────────────────────────────────
    if u:
        rank = user_rank(me)
        c1, c2, c3 = st.columns(3)
        c1.metric("📍 Your Rank",   f"#{rank}")
        c2.metric("🪙 Your Coins",  u.get("coins", 0))
        c3.metric("🔥 Your Streak", f"{u.get('streak', 0)} days")
        st.markdown("<hr class='div'>", unsafe_allow_html=True)

    # ── Podium top 3 ─────────────────────────────────────────────────────────
    if len(board) >= 3:
        st.markdown("<div class='sec-head' style='font-size:1.1rem;text-align:center'>🏅 This Week's Podium</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        p1, p2, p3 = board[0], board[1], board[2]
        order = [p2, p1, p3]      # silver | gold | bronze layout
        heights = ["180px","200px","160px"]
        colours = ["rgba(192,192,192,0.15)","rgba(245,200,66,0.15)","rgba(205,127,50,0.15)"]
        borders = ["rgba(192,192,192,0.4)","rgba(245,200,66,0.5)","rgba(205,127,50,0.4)"]
        medals  = ["🥈","🥇","🥉"]
        ranks   = [2, 1, 3]

        cols = st.columns(3)
        for col, player, medal, rank_n, h, bg, border in zip(cols, order, medals, ranks, heights, colours, borders):
            col.markdown(f"""
            <div style="background:{bg};border:1px solid {border};border-radius:16px;
                        padding:20px;text-align:center;min-height:{h};
                        display:flex;flex-direction:column;justify-content:center;align-items:center;">
              <div style="font-size:2rem;margin-bottom:6px">{medal}</div>
              <div style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;color:#f0eeff">
                {player.get('username','?')}
              </div>
              <div style="font-family:'Syne',sans-serif;font-size:1.3rem;font-weight:800;
                          color:#f5c842;margin:4px 0">{player.get('coins',0):,}</div>
              <div style="font-size:0.76rem;color:#a09dc0">🔥 {player.get('streak',0)}d streak</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # ── Full table ────────────────────────────────────────────────────────────
    st.markdown("<div class='sec-head' style='font-size:1.05rem'>📋 Full Rankings</div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    for i, player in enumerate(board, 1):
        rank_class = {1:"r1",2:"r2",3:"r3"}.get(i,"")
        me_class   = " me" if player.get("username") == me else ""
        medal      = MEDALS.get(i, f"#{i}")
        initial    = (player.get("username") or "?")[0].upper()
        you_badge  = '<span style="background:#7c6af7;color:#fff;font-size:0.68rem;padding:2px 8px;border-radius:100px;margin-left:6px;font-weight:700">YOU</span>' if player.get("username") == me else ""

        st.markdown(f"""
        <div class="lb-item {rank_class}{me_class}">
          <div class="lb-rank">{medal}</div>
          <div class="lb-avatar">{initial}</div>
          <div class="lb-info">
            <div class="lb-name">{player.get('username','?')}{you_badge}</div>
            <div class="lb-streak">🔥 {player.get('streak',0)} day streak</div>
          </div>
          <div class="lb-coins">{player.get('coins',0):,} 🪙</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.info("💡 Leaderboard updates as players complete challenges. Complete more to climb!")

    if not u:
        _, mid, _ = st.columns([1,2,1])
        with mid:
            if st.button("🚀 Join & Compete!", type="primary", use_container_width=True):
                st.session_state.page = "signup"; st.rerun()
