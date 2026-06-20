import streamlit as st

st.title("Hello from streamlit-demo!")

st.write("This is a simple Streamlit app.")

if st.button("Click me!"):
    st.write("You clicked the button!")

for i in range(10):
    st.write(f"Count: {i}")
