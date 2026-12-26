import streamlit as st

st.markdown("""
<style>
.stApp { background-color: #0A0A0A; }
.stButton > button {
    background-color: #22C55E;
    color: #0A0A0A;
    font-size: 18px;
    font-weight: 700;
    border: none;
    border-radius: 12px;
    padding: 14px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='color:#FFFFFF; font-size:60px; text-align:center;'>Verife<span style='color:#22C55E;'>X</span></h1>", unsafe_allow_html=True)

st.markdown("<p style='color:#A3A3A3; font-size:17px; text-align:center;'>Put link, I will tell if it is real or fake</p>", unsafe_allow_html=True)

if st.button("link"):
    st.write("linkkkkkkk!")
    st.chat_input("ask")
    st.rerun()

if st.button("photo"):
    st.write("photoooo!")
    st.chat_input("photo")

