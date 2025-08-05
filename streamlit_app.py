import streamlit as st
import os

# --- Substitution Cipher Functions ---

def cifrado_sustitucion(mensaje, clave):
    """
    Encrypts a message using the Caesar cipher (substitution with shift).
    Cifra un mensaje usando el cifrado César (sustitución con desplazamiento).
    """
    mensaje_cifrado = ""

    for caracter in mensaje:
        if caracter.isalpha():  # Only encrypt letters
            desplazamiento = clave % 26  # Ensure the key is within the alphabet range
            if caracter.islower():
                nuevo_caracter = chr((ord(caracter) - ord('a') + desplazamiento) % 26 + ord('a'))
            else:
                nuevo_caracter = chr((ord(caracter) - ord('A') + desplazamiento) % 26 + ord('A'))
        else:
            nuevo_caracter = caracter  # Do not modify special characters

        mensaje_cifrado += nuevo_caracter

    return mensaje_cifrado

def descifrado_sustitucion(mensaje_cifrado, clave):
    """
    Decrypts a message encrypted with the Caesar cipher.
    Descifra un mensaje cifrado con el cifrado César.
    """
    return cifrado_sustitucion(mensaje_cifrado, -clave)  # Invert the shift

# --- Streamlit User Interface ---

st.set_page_config(page_title="Cifrador por Sustitución", layout="centered")

st.title("🔐 Cifrador por Sustitución")
st.subheader("(Cifrado César)")
st.markdown("---")
st.write("Script desarrollado por **Marcos Sebastian Cunioli** - Especialista en Ciberseguridad")
st.markdown("---")

# Encryption Section
st.header("Cifrar Mensaje")
mensaje_original = st.text_area("Ingrese el mensaje a cifrar:", height=100, key="cifrar_mensaje")
clave_cifrado = st.number_input(
    "Ingrese la clave numérica (desplazamiento, ej. 3):",
    min_value=0,
    value=3,
    step=1,
    key="cifrar_clave"
)

if st.button("Cifrar Mensaje", key="btn_cifrar"):
    if mensaje_original:
        cifrado = cifrado_sustitucion(mensaje_original, clave_cifrado)
        st.success(f"**Texto cifrado:** `{cifrado}`")

        # Button to download the encrypted text
        st.download_button(
            label="Descargar Texto Cifrado",
            data=cifrado,
            file_name="mensaje_cifrado_sustitucion.txt",
            mime="text/plain"
        )
    else:
        st.warning("Por favor, ingrese un mensaje para cifrar.")

st.markdown("---")

# Decryption Section
st.header("Descifrar Mensaje")

opcion_descifrado = st.radio(
    "¿Cómo desea descifrar el mensaje?",
    ("Ingresar texto cifrado directamente", "Cargar desde un archivo"),
    key="opcion_descifrado"
)

if opcion_descifrado == "Ingresar texto cifrado directamente":
    mensaje_cifrado_input = st.text_area("Ingrese el texto cifrado:", height=100, key="descifrar_input")
    clave_descifrado_input = st.number_input(
        "Ingrese la clave numérica (desplazamiento para descifrado):",
        min_value=0,
        value=3,
        step=1,
        key="descifrar_clave_input"
    )
    if st.button("Descifrar Texto", key="btn_descifrar_input"):
        if mensaje_cifrado_input:
            descifrado = descifrado_sustitucion(mensaje_cifrado_input, clave_descifrado_input)
            st.info(f"**Texto descifrado:** `{descifrado}`")
        else:
            st.warning("Por favor, ingrese el texto cifrado y la clave para descifrar.")

elif opcion_descifrado == "Cargar desde un archivo":
    archivo_cargado = st.file_uploader("Cargue un archivo de texto (.txt) con el mensaje cifrado:", type="txt", key="file_uploader")
    clave_descifrado_file = st.number_input(
        "Ingrese la clave numérica (desplazamiento para descifrado del archivo):",
        min_value=0,
        value=3,
        step=1,
        key="descifrar_clave_file"
    )
    if st.button("Descifrar Archivo", key="btn_descifrar_file"):
        if archivo_cargado is not None:
            contenido_archivo = archivo_cargado.read().decode("utf-8").strip()
            if contenido_archivo:
                descifrado = descifrado_sustitucion(contenido_archivo, clave_descifrado_file)
                st.info(f"**Texto descifrado desde archivo:** `{descifrado}`")
            else:
                st.error("El archivo cargado está vacío o no se pudo leer.")
        else:
            st.warning("Por favor, cargue un archivo y una clave válida para descifrar.")

st.markdown("---")
st.markdown("Una herramienta de criptografía clásica para fines educativos y demostrativos.")
