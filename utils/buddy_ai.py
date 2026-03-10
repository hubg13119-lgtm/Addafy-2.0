import streamlit as st

_SYS = """You are Buddy AI — the enthusiastic, friendly assistant for Addafy, a gamified daily challenge platform.

Personality:
- Warm, encouraging, concise (max ~120 words unless the user asks for detail)
- Use 1-2 relevant emojis per response naturally
- Always motivate users to complete challenges and keep streaks
- Never give quiz answers directly — guide with hints instead

You can help with:
- Hints for Addafy challenges (trivia, math, coding, creative tasks)
- Explanations of data science, ML, Python, statistics
- Motivation and study tips
- Fun facts on any topic

Always end with a short energising note or emoji."""

# ── Simple keyword fallback ─────────────────────────────────────────────────
_FALLBACK = [
    (["hint","stuck","help","clue"],
     "💡 Try breaking the problem into smaller parts! For trivia, eliminate obviously wrong options first. For math, look for patterns. You've got this — trust your instincts! 🔥"),
    (["motivat","tired","give up","discouraged","boring"],
     "🔥 Don't stop now! Every challenge you finish makes you sharper. Consistency beats perfection — even 5 minutes of daily learning compounds into 30+ hours a year. Keep that streak alive! ⚡"),
    (["streak","coins","reward","points","leaderboard"],
     "🏆 Streaks are your superpower! Complete daily challenges to grow yours. More streaks → more coins → higher rank. Miss one day and it resets, so stay consistent! 💪"),
    (["python","pandas","numpy","matplotlib","scikit"],
     "🐍 Python is amazing for data science! Key libraries: Pandas (data wrangling), NumPy (math), Matplotlib/Seaborn (visualisation), Scikit-learn (ML). Which one can I explain further?"),
    (["machine learning","ml","model","algorithm","neural"],
     "🤖 Machine Learning is about teaching computers to learn patterns from data without being explicitly programmed. Three main types: supervised, unsupervised, and reinforcement learning. Which would you like to explore?"),
    (["data science","analytics","statistics"],
     "📊 Data Science combines statistics, coding, and domain knowledge to extract insights from data. The typical pipeline is: Collect → Clean → Explore → Model → Communicate. What stage are you working on?"),
    (["hello","hi","hey","sup","yo","hiya"],
     "👋 Hey! I'm Buddy AI, your learning companion on Addafy. Ask me for challenge hints, fun facts, data science explanations, or just motivation. What's on your mind? 🚀"),
    (["who are you","what are you","what can you do"],
     "🤖 I'm Buddy AI, powered by Claude (Anthropic)! I help Addafy players with challenge hints, learning explanations, motivation, and fun facts. Ask me anything — I'm here to make learning fun! ⚡"),
]

def _fallback(msg: str) -> str:
    m = msg.lower()
    for keywords, reply in _FALLBACK:
        if any(k in m for k in keywords):
            return reply
    return (
        "🤔 Great question! I'm here to help with challenge hints, data science topics, "
        "motivation, and fun facts. Try asking me something specific — "
        "I love nerdy questions! 🚀"
    )

def get_buddy_response(api_history: list) -> str:
    """Call Anthropic API; fall back gracefully if key missing or error."""
    user_msg = ""
    for m in reversed(api_history):
        if m["role"] == "user":
            user_msg = m["content"]
            break

    try:
        import anthropic
        key = st.secrets.get("ANTHROPIC_API_KEY", "")
        if not key:
            raise ValueError("no key")
        client = anthropic.Anthropic(api_key=key)
        resp = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=350,
            system=_SYS,
            messages=api_history,
        )
        return resp.content[0].text
    except Exception:
        return _fallback(user_msg)
