import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- PASO 1: PEGA TU CLAVE AQUÍ ABAJO (Dentro de las comillas) ---
# Asegúrate de que empiece por AIza... (borra la T si se te coló)
# --- CONFIGURACIÓN ---
api_key = "PON_TU_CLAVE_AQUI"

# Configuración
genai.configure(api_key=api_key)
model = genai.GenerativeModel('models/gemini-2.5-flash-preview-09-2025')

# Diseño
st.set_page_config(page_title="NapkinOps", page_icon="☁️")
st.title("☁️ NapkinOps: De Dibujo a Código")

# Subir imagen
uploaded_file = st.file_uploader("Sube tu diagrama", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Tu Diseño", use_column_width=True)
    
    opcion = st.selectbox("Formato:", ["Docker Compose", "Terraform", "Python"])

    if st.button("Generar Código 🚀"):
        with st.spinner('Analizando...'):
            try:
                prompt = f"Actúa como experto DevOps. Convierte este diagrama en código {opcion}."
                response = model.generate_content([prompt, image])
                st.success("¡Hecho!")
                st.code(response.text)
            except Exception as e:
                st.error(f"Error: {e}")