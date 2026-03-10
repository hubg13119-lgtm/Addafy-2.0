import streamlit as st
from utils.challenges import CHALLENGES, CAT
from utils.leaderboard import user_rank

_LEVELS = [
    (0,    1, "Rookie",            "🌱"),
    (500,  2, "Learner",           "📚"),
    (1500, 3, "Explorer",          "🔭"),
    (3000, 4, "Knowledge Seeker",  "🧠"),
    (5000, 5, "Challenge Master",  "⚡"),
    (8000, 6, "Grandmaster",       "🏆"),
]
_ALL_BADGES = [
    ("🔥 Streak Starter",  "Complete 3 days in a row"),
    ("🔥 Week Warrior",    "Complete a 7-day streak"),
    ("🧠 Quiz Master",     "Score 100% on any quiz"),
    ("🎨 Creative Soul",   "Submit 5 creative challenges"),
    ("⚡ Speed Demon",     "Finish a challenge under 60s"),
    ("🏆 Top 10",          "Reach top 10 on leaderboard"),
    ("🪙 Coin Collector",  "Earn 1 000+ coins"),
]

def _level(coins):
    lvl_n, lvl_name, lvl_emoji, nxt = 1, "Rookie", "🌱", 500
    for threshold, n, name, emoji in _LEVELS:
        if coins >= threshold:
            lvl_n, lvl_name, lvl_emoji = n, name, emoji
    for threshold, *_ in _LEVELS:
        if coins < threshold:
            nxt = threshold
            break
    else:
        nxt = None
    return lvl_n, lvl_name, lvl_emoji, nxt

def render():
    user      = st.session_state.user
    uname     = user.get("username", "Player")
    coins     = user.get("coins", 0)
    streak    = user.get("streak", 0)
    badges    = list(user.get("badges") or [])
    completed = list(user.get("completed_challenges") or [])
    rank      = user_rank(uname)

    lvl_n, lvl_name, lvl_emoji, nxt = _level(coins)

    # ── Profile header ────────────────────────────────────────────────────────
    st.markdown(f"""
    <div class="prof-head">
      <div class="prof-avatar">{lvl_emoji}</div>
      <div class="prof-name">{uname}</div>
      <div class="prof-level">Level {lvl_n} · {lvl_name} &nbsp;|&nbsp; 🏆 Rank #{rank}</div>
      <div class="prof-stats">
        <div>
          <div class="prof-stat-v">{coins:,}</div>
          <div class="prof-stat-l">Total Coins</div>
        </div>
        <div>
          <div class="prof-stat-v" style="color:#f5c842">{streak}</div>
          <div class="prof-stat-l">Day Streak</div>
        </div>
        <div>
          <div class="prof-stat-v" style="color:#3ecf8e">{len(completed)}</div>
          <div class="prof-stat-l">Challenges Done</div>
        </div>
        <div>
          <div class="prof-stat-v" style="color:#e84cbb">{len(badges)}</div>
          <div class="prof-stat-l">Badges</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Level progress bar ────────────────────────────────────────────────────
    if nxt:
        prev = max(t for t, *_ in _LEVELS if t <= coins)
        pct  = min(100, int((coins - prev) / (nxt - prev) * 100))
        st.markdown(f"""
        <div style="margin-bottom:24px">
          <div style="display:flex;justify-content:space-between;
                      font-size:0.82rem;color:#a09dc0;margin-bottom:6px">
            <span>Level {lvl_n}: {lvl_name}</span>
            <span>{coins:,} / {nxt:,} coins → Level {lvl_n+1}</span>
          </div>
          <div class="prog-bar-bg">
            <div class="prog-bar-fill" style="width:{pct}%"></div>
          </div>
          <div style="font-size:0.75rem;color:#6b6890;text-align:right;margin-top:3px">
            {nxt - coins:,} coins to next level
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.success("🏆 Maximum level reached — Grandmaster!")

    col_l, col_r = st.columns(2)

    # ── Badges ────────────────────────────────────────────────────────────────
    with col_l:
        st.markdown("<div class='sec-head' style='font-size:1rem'>🎖️ Your Badges</div>", unsafe_allow_html=True)
        if badges:
            chips = "".join(f"<span class='badge-chip'>{b}</span>" for b in badges)
            st.markdown(chips, unsafe_allow_html=True)
        else:
            st.markdown("<div class='sec-sub'>No badges yet. Complete challenges to earn your first! 🏅</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='sec-head' style='font-size:1rem'>🔓 All Badges</div>", unsafe_allow_html=True)
        for bname, bdesc in _ALL_BADGES:
            earned = any(bname.lower() in b.lower() for b in badges)
            op = "1" if earned else "0.3"
            tick = "✅" if earned else ""
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:12px;padding:10px 12px;
                        background:var(--surface);border:1px solid var(--border);
                        border-radius:12px;margin-bottom:8px;opacity:{op}">
              <span style="font-size:1.2rem">{bname.split()[0]}</span>
              <div style="flex:1">
                <div style="font-size:0.88rem;font-weight:600;color:#f0eeff">{bname}</div>
                <div style="font-size:0.76rem;color:#a09dc0">{bdesc}</div>
              </div>
              <span style="font-size:0.8rem;color:#3ecf8e">{tick}</span>
            </div>
            """, unsafe_allow_html=True)

    # ── Challenge progress ────────────────────────────────────────────────────
    with col_r:
        st.markdown("<div class='sec-head' style='font-size:1rem'>📊 Challenge Progress</div>", unsafe_allow_html=True)
        by_cat: dict = {}
        for ch in CHALLENGES:
            c = ch["category"]
            by_cat.setdefault(c, {"total": 0, "done": 0})
            by_cat[c]["total"] += 1
            if ch["id"] in completed:
                by_cat[c]["done"] += 1

        for cat, data in by_cat.items():
            cfg = CAT.get(cat, {"emoji":"📌","label":cat})
            pct = int(data["done"] / data["total"] * 100) if data["total"] else 0
            st.markdown(f"""
            <div style="margin-bottom:18px">
              <div style="display:flex;justify-content:space-between;
                          font-size:0.84rem;color:#a09dc0;margin-bottom:5px">
                <span>{cfg['emoji']} {cfg['label']}</span>
                <span>{data['done']}/{data['total']} ({pct}%)</span>
              </div>
              <div class="prog-bar-bg">
                <div class="prog-bar-fill" style="width:{pct}%"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='sec-head' style='font-size:1rem'>⚙️ Account Info</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="card">
          <div style="font-size:0.88rem;color:#a09dc0;line-height:2.2">
            📧 <span style="color:#f0eeff">{user.get('email','—')}</span><br>
            👤 <span style="color:#f0eeff">{uname}</span><br>
            🏆 <span style="color:#f0eeff">Rank #{rank}</span><br>
            📅 <span style="color:#f0eeff">Member since 2025</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("⚡ Go Complete Today's Challenges!", type="primary"):
        st.session_state.page = "challenge"; st.rerun()
