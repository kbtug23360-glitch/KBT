import streamlit as st

st.title("Simple Form")


with st.form("my_form"):
    
    name = st.text_input("Enter your name")
    email = st.text_input("Enter your email")
    age = st.number_input("Enter your age", min_value=1, step=1)
    
    gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])
    
    submit = st.form_submit_button("Submit")





if submit:
    st.success("Form Submitted Successfully!")
    st.write("Name:", name)
    st.write("Email:", email)
    st.write("Age:", int(age))
    st.write("Gender:", gender)