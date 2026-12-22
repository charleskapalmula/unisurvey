import streamlit as st
import requests
WEB_APP_URL="https://script.google.com/macros/s/AKfycbxYP8mIQkTtANVUg4CJdzOaF7dhQzqLdzDfzYKyKWioW1j-ndpd2t60b1dD1gZnwPvS/exec"
st.title("university students survey")
name=st.text_input("what is your full name?")
university_name=st.selectbox("what is the name of your university",["unima","mubas","must","mzuni","luanar"])
year_of_study=st.text_input("what year of study are you in")
challenges=st.text_input("what challenges do you face as a university student?")
suggestions=st.text_input("what should the university do to solve the challenges you face?")
if st.button("submit"):
  data = {
    "name": name,
    "university": university_name,
    "year_of_study": year_of_study,
    "challenges": challenges,
    "suggestions": suggestions
  }
  response = requests.post(WEB_APP_URL, data=data)
  if response.status_code == 200:
    st.success(f"thank you {name}!")
  else:
    st.error("there was an error submitting your responses. please try again.")