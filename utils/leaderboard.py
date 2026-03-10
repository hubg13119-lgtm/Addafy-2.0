from utils.supabase_client import get_supabase

DEMO = [
    {"username":"PriyaS",    "coins":12450,"streak":47,"badges":["🏆","🔥","🧠"]},
    {"username":"ArjunM",    "coins":11200,"streak":38,"badges":["🥈","⚡"]},
    {"username":"ZaraK",     "coins":10890,"streak":35,"badges":["🥉","🎨"]},
    {"username":"RahulD",    "coins": 9750,"streak":29,"badges":["💪"]},
    {"username":"NishaP",    "coins": 8900,"streak":24,"badges":["🧠","🔥"]},
    {"username":"KaranV",    "coins": 8200,"streak":21,"badges":["⚡"]},
    {"username":"MeenakshiR","coins": 7650,"streak":18,"badges":["🎨"]},
    {"username":"SureshT",   "coins": 6900,"streak":15,"badges":[]},
    {"username":"DivyaB",    "coins": 5800,"streak":12,"badges":["🔥"]},
    {"username":"AmitS",     "coins": 4700,"streak": 9,"badges":[]},
]

def get_leaderboard(limit=10):
    sb = get_supabase()
    if sb:
        try:
            r = sb.table("users").select("username,coins,streak,badges").order("coins",desc=True).limit(limit).execute()
            if r.data:
                return r.data
        except Exception:
            pass
    return DEMO[:limit]

def user_rank(username):
    for i, u in enumerate(get_leaderboard(100), 1):
        if u.get("username") == username:
            return i
    return "—"
