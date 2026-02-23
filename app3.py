import streamlit as st

st.title("basic calculator")

num1=st.number_input("Enter your first number")
num2=st.number_input("Enter your second number")

operation=st.selectbox("choose op",["add","sub","mul","div"])

if st.button("Caiculate"):
    if operation == "add":
        st.write(num1+num2)

    elif operation == "sub":
        st.write(num1-num2)

    elif operation == "mul":
        st.write(num1*num2)

    elif operation == "div":
        if num2!=0:
         st.write(num1/num2)
        else:
           st.write("0 not allow")

