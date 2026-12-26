import streamlit as st
import fastapi as FastAPI

st.markdown("""
<style>
.stApp{background-color:0A0A0A;}
</style>
""",unsafe_allow_html=True)
st.markdown("<h1> style 'color : 22C55E;text-align: centre;font_size:60px;'style </h1>",unsafe_allow_html=True)
st.write("put link i will tell it real or fake ")

if st.button("Check Karo"):
    st.write("Button daba!")
