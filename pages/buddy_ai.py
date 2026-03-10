import streamlit as st
from utils.buddy_ai import get_buddy_response

_WELCOME = (
    "👋 Hey! I'm **Buddy AI**, your learning companion on Addafy — powered by Claude.\n\n"
    "I can help you with:\n"
    "- 🎯 **Hints** for today's challenges (without spoiling the answer!)\n"
    "- 🧠 **Explanations** of data science, ML, Python, statistics\n"
    "- 💪 **Motivation** to keep your streak alive\n"
    "- 🌍 **Fun facts** on any topic\n\n"
    "What's on your mind? Ask me anything! 🚀"
)

_QUICK = [
    ("🎯 Challenge hint",      "I'm stuck on today's quiz. Can you give me a hint without the answer?"),
    ("🔥 Motivate me",         "I feel like giving up. Can you motivate me to keep going?"),
    ("🐍 Python tip",          "Give me one practical Python tip I can use today."),
    ("🤖 Explain ML simply",   "Explain machine learning to me like I'm a beginner."),
    ("📊 Data science basics", "What are the most important data science skills to learn first?"),
    ("🌍 Fun fact",            "Tell me an amazing fun fact I probably don't know!"),
]

def render():
    # Ensure chat history exists in session
    if "buddy_msgs" not in st.session_state:
        st.session_state.buddy_msgs = []
    if "buddy_api" not in st.session_state:
        st.session_state.buddy_api  = []

    st.markdown("<div class='sec-head'>🤖 Buddy AI</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>Your AI-powered learning companion — ask me anything!</div>", unsafe_allow_html=True)

    col_main, col_side = st.columns([2, 1])

    with col_main:
        # ── Chat window ───────────────────────────────────────────────────────
        chat_html = '<div class="chat-wrap">'

        # Welcome bubble
        chat_html += f"""
        <div class="msg-row">
          <div class="msg-avatar ai">🤖</div>
          <div class="msg-bubble ai">{_WELCOME.replace(chr(10), '<br>')}</div>
        </div>"""

        # Conversation
        uname   = st.session_state.user.get("username", "You")[0].upper()
        for msg in st.session_state.buddy_msgs:
            if msg["role"] == "user":
                chat_html += f"""
                <div class="msg-row user">
                  <div class="msg-avatar user">{uname}</div>
                  <div class="msg-bubble user">{msg['content']}</div>
                </div>"""
            else:
                content = msg["content"].replace("\n", "<br>").replace("**","")
                chat_html += f"""
                <div class="msg-row">
                  <div class="msg-avatar ai">🤖</div>
                  <div class="msg-bubble ai">{content}</div>
                </div>"""

        chat_html += "</div>"
        st.markdown(chat_html, unsafe_allow_html=True)

        # ── Input form ────────────────────────────────────────────────────────
        with st.form("buddy_form", clear_on_submit=True):
            user_input = st.text_input(
                "Message",
                placeholder="Ask me anything — challenge hints, data science, fun facts...",
                label_visibility="collapsed",
            )
            c1, c2 = st.columns([4, 1])
            with c1:
                send  = st.form_submit_button("Send  ➤", type="primary", use_container_width=True)
            with c2:
                clear = st.form_submit_button("Clear", use_container_width=True)

        if send and user_input.strip():
            _send(user_input.strip())

        if clear:
            st.session_state.buddy_msgs = []
            st.session_state.buddy_api  = []
            st.rerun()

    with col_side:
        st.markdown("<div class='sec-head' style='font-size:0.95rem'>⚡ Quick Prompts</div>", unsafe_allow_html=True)
        st.markdown("<div class='sec-sub' style='font-size:0.8rem'>Click to ask instantly</div>", unsafe_allow_html=True)

        for label, prompt in _QUICK:
            if st.button(label, key=f"qp_{label}", use_container_width=True):
                _send(prompt)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="card">
          <div class="card-icon">🔑</div>
          <div class="card-title">Full AI Mode</div>
          <div class="card-desc">Add <code>ANTHROPIC_API_KEY</code> to Streamlit secrets for full Claude-powered responses.</div>
        </div>
        """, unsafe_allow_html=True)

def _send(prompt: str):
    """Append user message, call API, append response, rerun."""
    st.session_state.buddy_msgs.append({"role": "user",      "content": prompt})
    st.session_state.buddy_api.append( {"role": "user",      "content": prompt})

    # Keep API history bounded
    if len(st.session_state.buddy_api) > 20:
        st.session_state.buddy_api = st.session_state.buddy_api[-20:]

    with st.spinner("Buddy AI is thinking... 💭"):
        reply = get_buddy_response(st.session_state.buddy_api)

    st.session_state.buddy_msgs.append({"role": "assistant", "content": reply})
    st.session_state.buddy_api.append( {"role": "assistant", "content": reply})
    st.rerun()
