import streamlit as st
import smtplib
import re
from email.mime.text import MIMEText
from email.header import Header

# Título e identificación clara
st.title("📌 Sistema de Reporte de Soporte Técnico")

# Formulario de reporte
with st.form("form_reporte"):
    nombre = st.text_input("Nombre del usuario")
    correo_usuario = st.text_input("Correo electrónico")
    tipo_problema = st.selectbox(
        "Tipo de problema",
        ["", "Conexión", "Aplicación", "Cuenta", "Otro"]
    )
    prioridad = st.selectbox(
        "Nivel de prioridad",
        ["", "Baja", "Media", "Alta", "Crítica"]
    )
    descripcion = st.text_area("Descripción detallada del problema")
    enviar = st.form_submit_button("ENVIAR REPORTE")

# Validación y envío
if enviar:
    errores = []

    # Validar campos obligatorios
    if not nombre:
        errores.append("El nombre es obligatorio.")
    if not correo_usuario:
        errores.append("El correo electrónico es obligatorio.")
    else:
        # Validar formato de correo
        patron_correo = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(patron_correo, correo_usuario):
            errores.append("El correo electrónico no tiene un formato válido.")
    if not tipo_problema:
        errores.append("Debe seleccionar un tipo de problema.")
    if not prioridad:
        errores.append("Debe seleccionar un nivel de prioridad.")
    if not descripcion:
        errores.append("Debe ingresar una descripción de la incidencia.")

    # Mostrar errores si existen
    if errores:
        for error in errores:
            st.error(error)
    else:
        # Preparar mensaje
        mensaje = f"""
Nuevo reporte de soporte técnico:

- Usuario: {nombre}
- Correo: {correo_usuario}
- Tipo de problema: {tipo_problema}
- Prioridad: {prioridad}
- Descripción: {descripcion}
"""

        # Configuración de correo usando secrets
        remitente = st.secrets["email"]["user"]
        clave = st.secrets["email"]["password"]
        destinatario = st.secrets["email"]["admin"]

        # Crear mensaje con codificación UTF-8
        msg = MIMEText(mensaje, "plain", "utf-8")
        msg["Subject"] = Header("Nuevo reporte de soporte técnico", "utf-8")
        msg["From"] = remitente
        msg["To"] = destinatario

        try:
            # Conexión SMTP con Gmail
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(remitente, clave)
            server.sendmail(remitente, destinatario, msg.as_string())
            server.quit()

            st.success("¡Reporte enviado correctamente! Su reporte ha sido enviado al administrador.")
        except Exception as e:
            st.error(f"Error al enviar el reporte: {e}")

