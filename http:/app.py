import streamlit as st

st.title("مرحبا بك في أول تطبيق Streamlit")
st.write("راكي ناجحة 💪")

name = st.text_input("اكتبي اسمك")
if name:
    st.success(f"أهلا {name}")
