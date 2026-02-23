import streamlit as st

st.title("Basic Calculator")

num1 = st.number_input("Enter your first number", step=1, format="%d")
num2 = st.number_input("Enter your second number", step=1, format="%d")

op = st.selectbox("Choose operation", ["add", "subtract", "multiply", "divide"])

if st.button("Calculate"):
    if op == "add":
        result = int(num1) + int(num2)
    elif op == "subtract":
        result = int(num1) - int(num2)
    elif op == "multiply":
        result = int(num1) * int(num2)
    elif op == "divide":
        result = int(num1) // int(num2)   # integer division

    st.success(int(result))