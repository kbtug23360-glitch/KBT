import streamlit as st

st.title("simple chatpot")

Question=st.text_input("Ask me anything")

if st.button("send"):
    st.write("you asked what is java",Question)
    st.write("chatbot is on the process i will reply soon")