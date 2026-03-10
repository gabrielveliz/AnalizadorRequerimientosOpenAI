import streamlit as st
from file_utils import extract_text
from analyzer import analyze_document

st.set_page_config(page_title="AI Requirement Analyzer", layout="wide")

st.title("AI Requirement Analyzer")
st.write("Sube un PDF, DOCX o TXT para analizar requerimientos y documentación.")

uploaded_file = st.file_uploader(
    "Selecciona un archivo",
    type=["pdf", "docx", "txt"]
)

if uploaded_file is not None:
    try:
        with st.spinner("Extrayendo texto del archivo..."):
            text = extract_text(uploaded_file)

        if not text.strip():
            st.warning("No se pudo extraer texto útil del archivo.")
        else:
            st.subheader("Vista previa del texto")
            st.text_area("Contenido extraído", text[:5000], height=250)

            if st.button("Analizar documento"):
                with st.spinner("Analizando con IA..."):
                    result = analyze_document(text)

                st.subheader("Resultado del análisis")
                st.markdown(result)

    except Exception as e:
        st.error(f"Ocurrió un error: {e}")