import streamlit as st
import requests
import os

st.title("🎨 Artwork Generator")
prompt = st.text_input("请输入关键词（例如：wolf）")

if st.button("生成图像"):
    api_key = st.secrets["OPENAI_API_KEY"]
    headers = {"Authorization": f"Bearer {api_key}"}
    data = {
        "model": "gpt-image-1",
        "prompt": prompt,
        "size": "1024x1024"
    }
    response = requests.post("https://api.openai.com/v1/images/generations",
                             headers=headers, json=data)
    image_url = response.json()["data"][0]["url"]
    st.image(image_url, caption=prompt)
