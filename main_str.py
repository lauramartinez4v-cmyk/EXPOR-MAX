import os
from pathlib import Path

import openai
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent


def obtener_api_key():
    try:
        return st.secrets["OPENAI_API_KEY"]
    except Exception:
        return os.getenv("OPENAI_API_KEY")


def cargar_archivos():
    api_key = obtener_api_key()
    if not api_key:
        try:
            with open(BASE_DIR / "clave_api.txt", encoding="utf-8") as archivo:
                api_key = archivo.readline().strip()
        except FileNotFoundError:
            api_key = None

    if not api_key:
        st.error(
            "No se encontró una clave de OpenAI. Agrega OPENAI_API_KEY en Streamlit Cloud o en el archivo clave_api.txt."
        )
        st.stop()

    openai.api_key = api_key

    try:
        with open(BASE_DIR / "productos_Tienda Deportiva.csv", encoding="utf-8") as archivo:
            producto_csv = archivo.read()

        with open(BASE_DIR / "reglas.txt", encoding="utf-8") as archivo:
            reglas = archivo.read()

        return reglas, producto_csv
    except FileNotFoundError as exc:
        st.error(f"No se encontró el archivo necesario: {exc.filename}")
        st.stop()


def enviar_mensajes(messages, model="gpt-4", temperature=0.7):
    response = openai.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


def main():
    st.set_page_config(page_title="Chatbot Tienda Deportiva", page_icon="🏃")
    reglas, producto_csv = cargar_archivos()

    if "contexto" not in st.session_state:
        st.session_state.contexto = [
            {"role": "system", "content": f"{reglas}\n{producto_csv}"}
        ]

    st.title("🏃⚽ Chatbot Inteligente - Tienda Deportiva")

    st.write("""
    ¡Bienvenido a **Tienda Deportiva**! 🏆

    Aquí encontrarás:
    👕 Camisetas deportivas
    👖 Pantalones y bermudas
    🧥 Sudaderas y calentadores
    👟 Zapatos deportivos
    🧦 Polines
    🧢 Gorras
    ⚽ Balones
    🎒 Mochilas deportivas

    📅 Horario de atención:
    Lunes a sábado
    🕗 08:00 a 18:00

    💬 Escribe el nombre del producto o realiza cualquier consulta y con gusto te atenderemos.
    """)

    mensaje = st.text_input(
        "💬 Escribe aquí tu consulta o el producto que deseas comprar:"
    )

    if st.button("Enviar"):
        if mensaje:
            st.session_state.contexto.append({"role": "user", "content": mensaje})
            respuesta = enviar_mensajes(st.session_state.contexto)
            st.session_state.contexto.append({"role": "assistant", "content": respuesta})
            st.success(respuesta)
        else:
            st.warning("Por favor escribe un mensaje antes de enviar.")

    st.subheader("Historial de conversación:")
    for chat in st.session_state.contexto[1:]:
        if chat["role"] == "user":
            st.markdown(f"**Usuario:** {chat['content']}")
        elif chat["role"] == "assistant":
            st.markdown(f"**Asistente:** {chat['content']}")


if __name__ == "__main__":
    main()
