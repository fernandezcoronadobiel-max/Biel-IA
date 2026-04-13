import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import textwrap
import time

st.set_page_config(page_title="BielIA", page_icon="🤖")

# 🔑 Codi premium
PREMIUM_CODE = "090313"

# 🧠 Estat inicial
if "messages" not in st.session_state:
    st.session_state.messages = []
if "premium" not in st.session_state:
    st.session_state.premium = False

st.title("🤖 BielIA")
st.write("Xat amb mode normal i mode **BielIA Premium**.")

# 🟣 Apartat Premium
with st.expander("🔐 BielIA Premium"):
    st.write("Introdueix el codi per activar el mode premium.")
    code_input = st.text_input("Codi premium:", type="password")
    if st.button("Activar premium"):
        if code_input == PREMIUM_CODE:
            st.session_state.premium = True

            # Missatge de benvinguda premium
            st.markdown("""
            <div style='padding: 15px; border-radius: 10px; background-color: #d4f8d4; border: 2px solid #4CAF50;'>
                <h2 style='color: #2e7d32; text-align: center;'>🎉 Benvingut al Mode BielIA Premium 🎉</h2>
                <p style='text-align: center; color: #2e7d32;'>Ara tens accés a funcions exclusives com crear imatges i llegir arxius.</p>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.error("❌ Codi incorrecte.")

if st.session_state.premium:
    st.markdown("**Estat:** 🟢 Premium actiu")
else:
    st.markdown("**Estat:** ⚪ Mode normal")

st.markdown("---")

# 🧠 IA que respon diferent segons el mode
def generar_resposta(user_msg: str) -> str:
    historial = " | ".join([m[1] for m in st.session_state.messages if m[0] == "Usuari"])

    if st.session_state.premium:
        resposta = (
            f"He analitzat el que has dit abans: {historial}. "
            f"Ara et dono una resposta més completa sobre: {user_msg}. "
            f"Si vols, puc ampliar-ho encara més."
        )
        return resposta
    else:
        time.sleep(2)
        return f"He rebut el teu missatge: {user_msg}"

# 🖼️ Crear imatge (només premium)
def crear_imatge_des_de_prompt(prompt: str):
    img = Image.new("RGB", (800, 400), color=(240, 240, 255))
    draw = ImageDraw.Draw(img)

    text = f"Imatge de: {prompt}"
    wrapped = textwrap.fill(text, width=30)

    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()

    draw.text((20, 20), wrapped, fill=(0, 0, 80), font=font)
    return img

# 📂 Llegir arxiu (només premium)
def llegir_arxiu(uploaded_file):
    if uploaded_file.type == "text/plain":
        return uploaded_file.read().decode("utf-8")

    elif uploaded_file.type == "application/json":
        return uploaded_file.read().decode("utf-8")

    elif uploaded_file.type == "text/csv":
        return uploaded_file.read().decode("utf-8")

    elif uploaded_file.type == "application/pdf":
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
        except:
            return "No he pogut llegir el PDF."

    else:
        return "Format no suportat."

# 💬 Zona de xat
st.subheader("💬 Xat BielIA")

for role, msg in st.session_state.messages:
    if role == "Usuari":
        st.markdown(f"**Tu:** {msg}")
    else:
        st.markdown(f"**BielIA:** {msg}")

user_input = st.text_input("Escriu un missatge:")

col1, col2 = st.columns(2)

with col1:
    if st.button("Enviar al xat"):
        if user_input.strip():
            st.session_state.messages.append(("Usuari", user_input))
            resposta = generar_resposta(user_input)
            st.session_state.messages.append(("BielIA", resposta))
            st.experimental_rerun()

# 🟡 Creació d’imatges i lectura d’arxius (només premium)
with col2:
    if st.session_state.premium:
        img_prompt = st.text_input("Prompt per crear imatge (premium):")
        if st.button("Crear imatge"):
            if img_prompt.strip():
                img = crear_imatge_des_de_prompt(img_prompt)
                st.image(img, caption=f"Imatge generada per: {img_prompt}")

        st.markdown("### 📂 Pujar arxiu (premium)")
        uploaded_file = st.file_uploader("Puja un arxiu:", type=["txt", "pdf", "csv", "json"])
        if uploaded_file:
            contingut = llegir_arxiu(uploaded_file)
            st.markdown("### 📄 Contingut de l'arxiu:")
            st.write(contingut)
    else:
        st.info("Per crear imatges o llegir arxius, activa el mode BielIA Premium.")

# 🧹 Reiniciar xat
st.markdown("---")
if st.button("🧹 Netejar conversa"):
    st.session_state.messages = []
    st.experimental_rerun()
