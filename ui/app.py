
import streamlit as st
import requests

st.title("Super Cart Prediction UI") #Complete the code to define the title of the app.

# Input fields for product and store data
Product_Weight = st.number_input("Product Weight", min_value=4, value=12)
Product_Sugar_Content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
Product_Allocated_Area = st.number_input("Product Allocated Area", min_value=0.004, value=0.05, max_value=0.3, step=.002, format="%.3f")
Product_MRP = st.number_input("Product MRP", min_value=31, value=2500)
Store_Size = st.selectbox("Store Size", ["High", "Medium", "Small"])
Store_Location_City_Type = st.selectbox("City Type", ["Tier 1", "Tier 2", "Tier 3"])
Store_Type = st.selectbox("Store Type", ["Department Store","Food Mart", "Supermarket Type1", "Supermarket Type2"])
Product_Id_char = st.selectbox("Product Id", ["FD", "DR", "NC"])
Store_Age_Years = st.number_input("Store Age", min_value=0, value=25)
Product_Type_Category = st.selectbox("Product Type Category", ['Perishables', 'Non Perishables'])

product_data = {
    "Product_Weight": Product_Weight,
    "Product_Sugar_Content": Product_Sugar_Content,
    "Product_Allocated_Area": Product_Allocated_Area,
    "Product_MRP": Product_MRP,
    "Store_Size": Store_Size,
    "Store_Location_City_Type": Store_Location_City_Type,
    "Store_Type": Store_Type,
    "Product_Id_char": Product_Id_char,
    "Store_Age_Years": Store_Age_Years,
    "Product_Type_Category": Product_Type_Category
}

if st.button("Predict", type='primary'):
    response = requests.post("https://rajender0010-supercartpredictbe.hf.space/v1/predict", json=product_data)
    if response.status_code == 200:
        result = response.json()
        predicted_sales = result["Sales"]
        st.write(f"Predicted Product Store Sales Total: ${predicted_sales:.2f}")
    else:
        st.error(f"Error in API request-{response.status_code}")
