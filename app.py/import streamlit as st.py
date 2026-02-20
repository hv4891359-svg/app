import streamlit as st

st.set_page_config(page_title="My First App")

st.title("Welcome Harsh 🚀")
st.write("This is my first Streamlit hosted application.")

name = st.text_input("Enter your name:")

if st.button("Submit"):
    st.success(f"Hello {name}, welcome to Streamlit!")