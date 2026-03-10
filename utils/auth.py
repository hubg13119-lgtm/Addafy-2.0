import hashlib
import streamlit as st
from utils.supabase_client import get_supabase

# ── In-memory store (demo / no-Supabase fallback) ──────────────────────────
_USERS: dict = {
    "demo@addafy.com": {
        "id":                  "demo-001",
        "email":               "demo@addafy.com",
        "username":            "DemoPlayer",
        "password_hash":       hashlib.sha256(b"demo123").hexdigest(),
        "coins":               850,
        "streak":              7,
        "badges":              ["🔥 Week Warrior", "🧠 Quiz Master"],
        "completed_challenges":[],
    }
}

def _h(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

# ── Public API ──────────────────────────────────────────────────────────────
def signup_user(email: str, username: str, password: str):
    email = email.strip().lower()
    sb = get_supabase()
    if sb:
        try:
            dup = sb.table("users").select("id").eq("email", email).execute()
            if dup.data:
                return False, "Email already registered."
            udup = sb.table("users").select("id").eq("username", username).execute()
            if udup.data:
                return False, "Username already taken."
            sb.table("users").insert({
                "email": email, "username": username,
                "password_hash": _h(password),
                "coins": 0, "streak": 0,
                "badges": [], "completed_challenges": [],
            }).execute()
            return True, "Account created! Please log in."
        except Exception as e:
            return False, f"Error: {e}"
    else:
        # fallback
        if email in _USERS:
            return False, "Email already registered."
        if any(u["username"] == username for u in _USERS.values()):
            return False, "Username already taken."
        _USERS[email] = {
            "id": f"local-{len(_USERS)+1}",
            "email": email, "username": username,
            "password_hash": _h(password),
            "coins": 0, "streak": 0,
            "badges": [], "completed_challenges": [],
        }
        return True, "Account created! Please log in."

def login_user(email: str, password: str):
    email = email.strip().lower()
    sb = get_supabase()
    if sb:
        try:
            res = sb.table("users").select("*").eq("email", email).execute()
            if not res.data:
                return None, "No account found with that email."
            u = res.data[0]
            if u["password_hash"] != _h(password):
                return None, "Incorrect password."
            return u, "Welcome back!"
        except Exception as e:
            return None, f"Error: {e}"
    else:
        u = _USERS.get(email)
        if not u:
            return None, "No account found with that email."
        if u["password_hash"] != _h(password):
            return None, "Incorrect password."
        return dict(u), "Welcome back!"

def update_coins(user_id: str, delta: int):
    sb = get_supabase()
    if sb:
        try:
            cur = sb.table("users").select("coins").eq("id", user_id).execute()
            if cur.data:
                new = (cur.data[0]["coins"] or 0) + delta
                sb.table("users").update({"coins": new}).eq("id", user_id).execute()
        except Exception:
            pass
    # also update in-memory fallback
    for u in _USERS.values():
        if u["id"] == user_id:
            u["coins"] = u.get("coins", 0) + delta
            break

def mark_done(user_id: str, challenge_id: str):
    sb = get_supabase()
    if sb:
        try:
            cur = sb.table("users").select("completed_challenges").eq("id", user_id).execute()
            done = list(cur.data[0].get("completed_challenges") or [])
            if challenge_id not in done:
                done.append(challenge_id)
                sb.table("users").update({"completed_challenges": done}).eq("id", user_id).execute()
        except Exception:
            pass
    for u in _USERS.values():
        if u["id"] == user_id:
            done = u.get("completed_challenges") or []
            if challenge_id not in done:
                done.append(challenge_id)
            u["completed_challenges"] = done
            break

def refresh_session(user_id: str):
    """Re-fetch user and update st.session_state.user."""
    sb = get_supabase()
    if sb:
        try:
            res = sb.table("users").select("*").eq("id", user_id).execute()
            if res.data:
                st.session_state.user = res.data[0]
                return
        except Exception:
            pass
    # fallback: pull from in-memory
    for u in _USERS.values():
        if u["id"] == user_id:
            st.session_state.user = dict(u)
            return
