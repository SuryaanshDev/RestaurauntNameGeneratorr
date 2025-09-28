import streamlit as st
import langchain_helper

st.title("Restraunt Name Generator")

cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "American", "Mexican", "Japanese", "Chineese"))



if (cuisine):
    response = langchain_helper.generate_restraunt_name_and_items(cuisine)

    st.header(response['restaurant_name'].strip())
    menu_items = response['menu_items'].strip().split(",")

    st.write("**Menu Items**")

    for item in menu_items:
        st.write("-", item)