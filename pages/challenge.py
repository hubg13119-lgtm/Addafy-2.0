import streamlit as st
from utils.challenges import today_challenges, CAT
from utils.auth import update_coins, mark_done, refresh_session

def render():
    user = st.session_state.user
    uid  = user.get("id")
    done = list(user.get("completed_challenges") or [])

    # ── Header ────────────────────────────────────────────────────────────────
    st.markdown("<div class='sec-head'>⚡ Today's Challenges</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>New challenges drop every day at midnight. Complete them to earn coins and keep your streak alive!</div>", unsafe_allow_html=True)

    challenges = today_challenges(3)
    completed_today = sum(1 for c in challenges if c["id"] in done)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🪙 Coins",      user.get("coins", 0))
    m2.metric("🔥 Streak",     f"{user.get('streak', 0)} days")
    m3.metric("✅ Done Today",  f"{completed_today}/3")
    m4.metric("⚡ Challenges",  len(done))

    st.markdown("<hr class='div'>", unsafe_allow_html=True)

    for ch in challenges:
        cat_cfg  = CAT.get(ch["category"], CAT["knowledge"])
        is_done  = ch["id"] in done

        st.markdown(f"""
        <div class="ch-card">
          <span class="ch-pill {cat_cfg['pill']}">{cat_cfg['emoji']} {cat_cfg['label']}</span>
          <div class="ch-title">{ch['title']}</div>
          <div class="ch-desc">{ch['desc']}</div>
          <div class="ch-meta">🪙 +{ch['coins']} coins &nbsp;·&nbsp; {'✅ Completed' if is_done else '⏳ Pending'}</div>
        </div>
        """, unsafe_allow_html=True)

        if is_done:
            st.success("✅ You've already completed this challenge today. Come back tomorrow!")
        else:
            with st.expander(f"▶  Start: {ch['title']}"):
                if ch["type"] == "quiz":
                    _quiz(ch, uid, done)
                else:
                    _text(ch, uid, done)

        st.markdown("<br>", unsafe_allow_html=True)

# ── Quiz renderer ────────────────────────────────────────────────────────────
def _quiz(ch, uid, done):
    sk = f"quiz_{ch['id']}"
    if sk not in st.session_state:
        st.session_state[sk] = {"submitted": False, "answers": {}, "score": 0}

    state = st.session_state[sk]

    if not state["submitted"]:
        with st.form(f"f_{ch['id']}"):
            for i, q in enumerate(ch["qs"]):
                st.markdown(f"**Q{i+1}. {q['q']}**")
                ans = st.radio(
                    label=f"_q{i}",
                    options=q["opts"],
                    key=f"r_{ch['id']}_{i}",
                    label_visibility="collapsed",
                )
                state["answers"][i] = ans
                st.markdown("")

            sub = st.form_submit_button("✅ Submit Answers", type="primary", use_container_width=True)

        if sub:
            score = sum(1 for i, q in enumerate(ch["qs"]) if state["answers"].get(i) == q["ans"])
            state["submitted"] = True
            state["score"]     = score
            # Award coins
            total = len(ch["qs"])
            earned = ch["coins"] if score == total else (ch["coins"] // 2 if score >= total // 2 else ch["coins"] // 4)
            _award(uid, ch["id"], earned)
            st.rerun()

    else:
        score = state["score"]
        total = len(ch["qs"])
        earned = ch["coins"] if score == total else (ch["coins"] // 2 if score >= total // 2 else ch["coins"] // 4)

        if score == total:
            st.markdown(f"""
            <div class="banner-ok">
              <h3>🎉 Perfect Score! {score}/{total}</h3>
              <p>Outstanding! +{earned} coins earned!</p>
            </div>""", unsafe_allow_html=True)
        elif score >= total // 2:
            st.markdown(f"""
            <div class="banner-warn">
              <h3>👍 Good Job! {score}/{total}</h3>
              <p>You passed! +{earned} coins earned. Try again tomorrow for the full reward!</p>
            </div>""", unsafe_allow_html=True)
        else:
            st.error(f"📚 Keep Practicing! {score}/{total} — +{earned} coins for trying!")

        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("📖 Review Answers"):
            for i, q in enumerate(ch["qs"]):
                user_ans = state["answers"].get(i, "—")
                icon = "✅" if user_ans == q["ans"] else "❌"
                st.markdown(f"**{icon} Q{i+1}: {q['q']}**")
                if user_ans != q["ans"]:
                    st.markdown(f"- Your answer: `{user_ans}`")
                    st.markdown(f"- ✅ Correct: `{q['ans']}`")
                st.markdown("")

# ── Text renderer ────────────────────────────────────────────────────────────
def _text(ch, uid, done):
    sk = f"text_{ch['id']}"
    if sk not in st.session_state:
        st.session_state[sk] = {"submitted": False}

    state = st.session_state[sk]

    if not state["submitted"]:
        st.markdown(f"**✍️ Prompt:** *{ch['prompt']}*")
        st.markdown("")
        with st.form(f"tf_{ch['id']}"):
            resp = st.text_area("Your response:", placeholder="Write your answer here...", height=140)
            sub  = st.form_submit_button("📤 Submit Response", type="primary", use_container_width=True)

        if sub:
            if len(resp.strip()) < 15:
                st.warning("Please write at least 15 characters.")
            else:
                state["submitted"] = True
                state["response"]  = resp.strip()
                _award(uid, ch["id"], ch["coins"])
                st.rerun()
    else:
        st.markdown(f"""
        <div class="banner-ok">
          <h3>🎉 Response Submitted!</h3>
          <p>Your creative response was recorded! +{ch['coins']} coins earned! 🪙</p>
        </div>""", unsafe_allow_html=True)
        st.markdown(f"> 💬 *\"{state.get('response','')}\"*")

# ── Award helper ─────────────────────────────────────────────────────────────
def _award(uid, cid, coins):
    if uid:
        update_coins(uid, coins)
        mark_done(uid, cid)
        refresh_session(uid)
    else:
        # demo mode — update session directly
        u = st.session_state.user
        u["coins"] = u.get("coins", 0) + coins
        comp = list(u.get("completed_challenges") or [])
        if cid not in comp:
            comp.append(cid)
        u["completed_challenges"] = comp
        st.session_state.user = u
