import streamlit as st
import json
import requests
import os

st.set_page_config(page_title="Sheti Mitra AI", page_icon="🌾")

# Key aata ithe nahi - Streamlit chya Secrets madhe asel
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

st.title("🌾 Sheti Mitra AI")
st.write("Namaskar! Mi tuza Sheti Mitra aahe. Mala shetibaddal kahihi vichar!")

# Memory vacha
try:
    with open("memory.json", "r", encoding="utf-8") as f:
        memory = json.load(f)
except:
    memory = {"chats": []}

user_q = st.text_input("Tuza prashna lih:")

if st.button("Vichar"):
    if user_q and GEMINI_API_KEY:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={GEMINI_API_KEY}"
        data = {"contents": [{"parts": [{"text": f"Tu Marathi shetkaryacha mitra aahes. Sop्या Marathit uttar de. Prashna: {user_q}"}]}]}
        res = requests.post(url, json=data)
        if res.status_code == 200:
            ans = res.json()["candidates"][0]["content"]["parts"][0]["text"]
            st.success(ans)
        else:
            st.error(f"Error:{res.status_code} - {res.text[:500]}")
    elif not GEMINI_API_KEY:
        st.error("API Key set nahi! Streamlit Secrets madhe tak!")
    else:
        st.warning("Prashna lih!")

st.divider()
st.caption("Vaishnavi Jujare ❤️")
