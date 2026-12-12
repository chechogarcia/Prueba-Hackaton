import streamlit as st
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=st.secrets["NIM_API_KEY"],
)
MODEL = st.secrets.get("NIM_MODEL", "nvidia/nemotron-3-ultra-550b-a55b")

st.title("Prueba hackatón")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

for m in st.session_state.mensajes:
    st.chat_message(m["role"]).write(m["content"])

if pregunta := st.chat_input("Escribe tu pregunta"):
    st.session_state.mensajes.append({"role": "user", "content": pregunta})
    st.chat_message("user").write(pregunta)
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": "Respondes en español, en lenguaje claro y breve."}]
        + st.session_state.mensajes,
    )
    respuesta = r.choices[0].message.content
    st.session_state.mensajes.append({"role": "assistant", "content": respuesta})
    st.chat_message("assistant").write(respuesta)