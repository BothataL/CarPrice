import streamlit as st
import pickle
import numpy as np
#import os
st.title("Welcome to the car price prediction app")
st.header("Please fill in the details of the car")

vehicle_age=st.number_input("Enter vehicle age",0,29)
km_driven=st.number_input("Enter kilo meters driven",100,3800000)
engine=st.number_input("Enter engine power",793,6592)
max_power=st.number_input("Enter maximum power",39,626)
seats=st.number_input("Enter number of seats",0,9,5)
mileage=st.number_input("Enter mileage",4,34)
seller_type=st.number_input("Enter seller type: Dealer=0,Individual=1,Trustmark=2",0,2)
transmission_type=st.number_input("Enter transmission type:Automatic=0,Manual=1",0,1)
fuel_type=st.number_input("Enter fuel type:CNG=0,Diesel=1,LPG=2,Petrol=3",0,3)

#create a button to predict output
predict_clicked=st.button("Get the prediction")

if predict_clicked==True:
    model=pickle.load(open("Car_price_prediction/Model_Development/rfr.pkl", 'rb'))

    #load the test data into numpy array
    data=[np.array([vehicle_age,km_driven,engine,max_power,seats,mileage,seller_type,transmission_type,fuel_type])]

    #call the model to predict the price
    result=model.predict(data)
    st.write("The car price is ", result)


