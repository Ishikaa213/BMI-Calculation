import streamlit as st
st.header("Ishii BMI Calculator")
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=0, max_value=120)
height = st.number_input("Enter your height in cm", min_value=0.0)
weight = st.number_input("Enter your weight in kg", min_value=0.0)
st.selectbox("Select your gender ",["Male","    Female"])
if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    st.write ("You BMI is: ", bmi)
    if bmi<19:
        st.write("You are Underweight")
    elif bmi>=19 and bmi<25:
        st.write("You are Normal")
    elif bmi>=25 and bmi<30:
        st.write("You are Overweight")
    else:        st.write("You are Obese")