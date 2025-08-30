import pickle
import streamlit as st

#Reading the model
diabetes_module = pickle.load(open('diabetes_model.sav', 'rb'))

#Web Title
st.title('Diabetes Preediction')

#Colomn
col1, col2 = st.columns(2)

#Input Value

with col1:
    Pregnancies = st.text_input ('Input the Pregnancies Value')
with col2:
    Glucose = st.text_input ('Input the Glucose Value')
Bloodpressure = st.text_input ('Input the BloodPressure Value')
with col1:
    Skinthickness = st.text_input ('Input the Skin Thickness Value')
Insulin = st.text_input ('Input the Insulin Value')
with col2:
    BMI = st.text_input ('Input the BMI Value')
with col1:
    DiabetesPedigreeFunction = st.text_input ('Input the Diabetes Pedigree Function')
with col2:
    Age = st.text_input ('Input the Age Value')
#Prediction Code of Model

diab_diagnosis = ''

# Create Button For Prediction
if st.button('Prediction Diabetes Test'):
    diab_prediction = diabetes_module.predict([[Pregnancies,Glucose,Bloodpressure,Skinthickness,Insulin,BMI,DiabetesPedigreeFunction,Age]])

    if(diab_prediction[0] == 1):
        diab_diagnosis = 'Diabetic'
    else:
        diab_diagnosis = 'NonDiabetic'
    st.success(diab_diagnosis)


