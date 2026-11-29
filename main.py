import streamlit as st
from PIL import Image

Camera_img = st.camera_input("Camera")
if Camera_img is not None:
    my_img = Image.open(Camera_img)
    greyscale_img = my_img.convert('L')
    st.image(greyscale_img)


