import streamlit as st
import requests
import pandas as pd


st.set_page_config(page_title="Contact App", page_icon="📕")
st.title("Contact app using API")
st.write("Click tha button below to fetch users data from API")

if st.button("fetch data"):
    response=requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    
    st.success("data fetch successfully")
    
    
    user_list=[]
    for user in users:
        user_data={
            "ID": user["id"],
            "NAME": user["name"],
            "UserName": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "city":user["address"]["city"],
            "company": user["company"]
        }
        user_list.append(user_data)
        
    df=pd.DataFrame(user_list)
    st.subheader('user information')
    st.dataframe(df, use_container_width=True)
    




