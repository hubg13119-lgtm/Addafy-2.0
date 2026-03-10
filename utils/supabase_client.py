import streamlit as st

_client = None

def get_supabase():
    global _client
    if _client:
        return _client
    try:
        from supabase import create_client
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        _client = create_client(url, key)
    except Exception:
        _client = None
    return _client
