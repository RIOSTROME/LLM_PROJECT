import streamlit as st
import groq as Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Rahul G")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","software engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("difficulty",["begineer","intermediate","advanced"])
