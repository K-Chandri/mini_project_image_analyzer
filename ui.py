# Import Streamlit for creating web app
import streamlit as st

# Import OpenCV for image processing
import cv2

# Import NumPy for array and byte handling
import numpy as np

# Set the title of the Streamlit web application
st.title("Computer Vision Mini Project")

# Create a file uploader widget to upload JPG or PNG images
uploaded = st.file_uploader("Upload an Image", type=["jpg", "png"])

# Check if the user has uploaded an image
if uploaded:

    # Read the uploaded image file as bytes
    uploaded_bytes = uploaded.read()

    # Convert the byte data into a NumPy array
    file_bytes = np.asarray(bytearray(uploaded_bytes), dtype=np.uint8)

    # Decode the NumPy array into an OpenCV image (BGR format)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    # Convert the color image (BGR) into grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Canny Edge Detection on the grayscale image
    # 50  -> lower threshold
    # 150 -> upper threshold
    edges = cv2.Canny(gray, 50, 150)

    # Display the original image in the Streamlit app
    # channels="BGR" is required because OpenCV uses BGR format
    st.image(image, caption="Original Image", channels="BGR")

    # Display the edge detected output image
    st.image(edges, caption="Edge Detection Output")
