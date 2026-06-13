import pandas as pd 
import pickle as pk 
import streamlit as st
import sklearn

model=pk.load(open(r'C:\Users\user\Desktop\ML Project\house_prediction_model.pkl','rb'))
st.header('Bengaluru House prices prediction')
data=pd.read_csv(r'C:\Users\user\Desktop\ML Project\cleaned_data.csv')

location=st.selectbox("choose the location",data['location'].unique().tolist())
sqft=st.number_input('Enter Total sqft',min_value=1)
beds=st.number_input('Enter total no of Bedroom',min_value=1)
bath=st.number_input('Enter total no of Bathrooms',min_value=1)
balc=st.number_input('Enter total no of Balconies',min_value=0)

input = pd.DataFrame([['Electronic City Phase II',1056.0,2.0,1.0,39.0,2]], columns=['location', 'total_sqft', 'bath', 'balcony', 'price', 'bedroom'])

if st.button("Predict price"):
    input =pd.DataFrame([[location,sqft,beds,bath,balc]], columns=['location', 'total_sqft', 'bedroom', 'bath', 'balcony'])
    output = model.predict(input)
    st.write('Price of the House is '+str(output[0]*100000))