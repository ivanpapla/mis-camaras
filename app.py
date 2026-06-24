import streamlit as st

st.set_page_config(page_title="Mi Seguridad", layout="wide")

st.title("🛡️ Mi Seguridad - Ivan")
st.write("Panel unificado de cámaras")

# Datos de tu DVR Dahua
DAHUA_SN = "3F03CF8PAPAK7W2"
DAHUA_USER = "admin"
DAHUA_PASS = "1553"

st.header("📸 Cámaras Dahua (DVR)")
st.info(f"Conectando al DVR Serial: {DAHUA_SN}...")

# Cuadrícula de 8 canales
cols = st.columns(4)
for i in range(8):
    with cols[i % 4]:
        st.subheader(f"Canal {i+1}")
        # En el próximo paso agregaremos el motor de video real
        st.code(f"Estado: Buscando stream...", language="text")

st.markdown("---")

st.header("☁️ Cámaras Genéricas (YCC365)")
st.write("Iniciá sesión en el panel de abajo para ver tus cámaras YCC:")

# Embebemos el portal oficial
st.components.v1.iframe("https://eyeplus.closeli.com/device/player?deviceId=xxxxS_60fb000680af", height=600, scrolling=True)

st.sidebar.title("Configuración")
st.sidebar.success("Conexión P2P: Activa")
st.sidebar.write(f"Usuario: {DAHUA_USER}")
