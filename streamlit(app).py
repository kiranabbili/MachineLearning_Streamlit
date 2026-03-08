import streamlit as st
import time as t
import pandas as pd
import numpy as np

st.image("tiny_robot.png")
st.title("My First Streamlit App")
st.write("Hello! This is Kiran Abbili!")
st.write(range(50))
st.markdown("## kiran")
st.markdown(":moon:")
st.latex(r'''a x^2+b x+c''')
st.checkbox('Login')
st.button("Click here")
st.radio("pick your gender", ["male", "female", "other"])
st.selectbox("pick your course", ["ML", "cloud", "cyber security"])
st.multiselect("pick your course", ["ML", "cloud", "cyber security"])
st.select_slider("rating",["bad","good","excellent"])
st.slider("enter your number",0,100)
number=st.number_input("pick your number",0,100)
name = st.text_input("Enter your name")
if number:
    st.write("your number",number)

if name:
    st.write("Hello", name)
st.text_area("welcome to my website")
st.date_input(" date",)
st.time_input(" time",)
st.file_uploader("upload your file")
st.color_picker("color")
st.progress(90)
with st.spinner("wait"):
    t.sleep(5)

st.balloons()
st.sidebar.title("welcome")
st.sidebar.text_input("mail id:")
st.sidebar.text_input("password:")
st.sidebar.button("Submit")
st.sidebar.radio("Professional expert", ["student","working","other"])


st.title("bar chart")
data=pd.DataFrame(np.random.randn(50,2),columns=["x","y"])
st.bar_chart(data)
st.title("Line chart")
st.line_chart(data)
st.title("Area chart")
st.area_chart(data)



    

