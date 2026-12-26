import streamlit as st

# Application title
st.title("My First Streamlit Application")

# Introduction
st.write("Welcome to my first Streamlit application!")

# Display a subheading
st.header("Learning Streamlit")

# Display information
st.info("Streamlit helps us build web applications using Python.")

# Display a success message
st.success("Streamlit is working successfully!")

# Text input
name = st.text_input("Enter your name:")

# Button
if st.button("Submit"):
    if name:
        st.write(f"Hello, {name}! Welcome to Streamlit.")
    else:
        st.warning("Please enter your name.")