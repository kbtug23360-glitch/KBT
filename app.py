import streamlit as st

st.title("hello moto , good morning")
st.write("hello how are you nwo")

name =st.text_input("enter your name")

if st.button("submit"):
   st.write("hello")