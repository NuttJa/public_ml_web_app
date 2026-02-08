# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 15:52:14 2026

@author: nuttj
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu


#import  models

loan_model = pickle.load(open("C:/Users/nuttj/Downloads/trainmodel.sav", "rb"))
heart_model = pickle.load(open("C:/Users/nuttj/Downloads/heartmodel.sav", "rb"))


#side bar navigate


with st.sidebar:
    selected = option_menu(
        'Loan and heart disease prediction',
        ['Loan', 'Heart'],
        default_index=1
    )
    
#Loan prediction

if(selected == 'Loan'):
    st.title('Loan Prediction')
    
    #get inputdata
    person_age = st.text_input('person_age')
    person_gender = st.text_input('person_gender')
    person_education = st.text_input('person_education')
    person_income = st.text_input('person_income')
    person_emp_exp = st.text_input('person_emp_exp')
    person_home_ownership = st.text_input('person_home_ownership')
    loan_amnt = st.text_input('loan_amnt')
    loan_intent = st.text_input('loan_intent')
    loan_int_rate = st.text_input('loan_int_rate')
    loan_percent_income = st.text_input('loan_percent_income')
    cb_person_cred_hist_length = st.text_input('cb_person_cred_hist_length')
    credit_score = st.text_input('credit_score')
    previous_loan_defaults_on_file = st.text_input('previous_loan_defaults_on_file')
    
    #predict
    loan = ''
    
    
    if st.button('loan accept test'):
        loan_accept = loan_model.predict([[
        float(person_age),
        float(person_gender),
        float(person_education),
        float(person_income),
        float(person_emp_exp),
        float(person_home_ownership),
        float(loan_amnt),
        float(loan_intent),
        float(loan_int_rate),
        float(loan_percent_income),
        float(cb_person_cred_hist_length),
        float(credit_score),
        float(previous_loan_defaults_on_file)
    ]])
        
        if (loan_accept[0] == 0):
            loan = 'Accept'
        else:
            loan =  'Not Accept'
    
    st.success(loan)

if(selected == 'Heart'):
    st.title('Heart')
    
   
    
    #inputdata 
    age = st.text_input('age')
    sex = st.text_input('sex')
    cp = st.text_input('cp')
    trestbps = st.text_input('trestbps')
    chol = st.text_input('chol')
    fbs = st.text_input('fbs')
    restecg = st.text_input('restecg')
    thalach = st.text_input('thalach')
    exang = st.text_input('exang')
    oldpeak = st.text_input('oldpeak')
    slope = st.text_input('slope')
    ca = st.text_input('ca')
    thal = st.text_input('thal')
    
    #predict
    heart = ''
    if st.button('heart accept test'):
        heart = heart_model.predict([[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
        
        if (heart[0] == 0):
            heart = 'not have heart disease'
        else:
            heart =  'heart disease'
    
    st.success(heart)