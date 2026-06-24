import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Mi Seguridad", layout="wide")

st.title("🛡️ Mi Seguridad - Ivan")
st.write("Panel unificado de tus cámaras")

# Sección para el DVR Dahua
st.header("DVR Dahua (8 Canales)")
st.info("Conectando con el SN: 3F03CF8PAPAK7W2")

# Creamos una cuadrícula de 4 columnas para las 8 cámaras
cols = st.columns(4)
for i in range(8):
    with cols[i % 4]:
        st.subheader(f"Cámara {i+1}")
        # Espacio para el video (por ahora un mensaje)
        st.write(f"Cargando canal {i+1}...")
        st.divider()

# Sección para las cámaras YCC365
st.header("Cámaras Genéricas (YCC365)")
st.write("Iniciá sesión abajo para ver tus cámaras genéricas:")

# Cargamos el portal que nos pasaste
st.components.v1.iframe("https://eyeplus.closeli.com/device/player?deviceId=xxxxS_60fb000680af", height=600, scrolling=True)

st.sidebar.markdown("---")
st.sidebar.write("Configuración: DVR Dahua P2P")
