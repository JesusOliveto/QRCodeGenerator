import io

import streamlit as st
import qrcode
from PIL import Image


def generate_qr_bytes(data: str, box_size: int = 10, border: int = 4) -> bytes:
    """Genera un QR a partir de texto/URL y devuelve la imagen en bytes PNG."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


st.set_page_config(page_title="Generador de QR", layout="centered")
st.title("Generador de códigos QR")
st.write("Introduce un enlace (URL) o texto y genera un QR que puedas guardar como imagen PNG.")

url = st.text_input("Enlace o texto", placeholder="https://ejemplo.com")
col1, col2 = st.columns([3, 1])
with col2:
    generar = st.button("Generar QR")

if generar:
    if not url or not url.strip():
        st.error("Por favor ingresa un enlace o texto válido.")
    else:
        qr_bytes = generate_qr_bytes(url)
        st.image(qr_bytes, caption="QR generado", use_column_width=True)

        nombre = st.text_input("Nombre del archivo (sin extensión):", value="qr")
        st.download_button(
            label="Descargar PNG",
            data=qr_bytes,
            file_name=f"{nombre}.png",
            mime="image/png",
        )

        with st.expander("Vista previa/Detalles"):
            st.write("Longitud de bytes:", len(qr_bytes))

# Nota: Ejecuta con `streamlit run streamlit_app.py` desde la carpeta del proyecto.
