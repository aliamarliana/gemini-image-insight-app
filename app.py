# ============================================================
# 📘 Q&A Chatbot with Gemini Vision Model
# ------------------------------------------------------------
# This Streamlit app uses Google's Gemini Vision model to analyze
# uploaded images and generate contextual responses.
# Example use case: estimating calories from food images.
# ============================================================

from dotenv import load_dotenv
from PIL import Image
import google.generativeai as genai
import streamlit as st
import os

# ============================================================
# 1️⃣ Load Environment Variables
# ------------------------------------------------------------
# The .env file contains sensitive keys like GOOGLE_API_KEY.
# Loading them at runtime helps keep credentials secure.
# ============================================================
load_dotenv()

# Configure Gemini with the API key from environment variables
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ============================================================
# 2️⃣ Define Utility Functions
# ------------------------------------------------------------
# These helper functions handle model interaction and file setup.
# ============================================================

def get_gemini_response(system_prompt, image_data, user_prompt):
    """
    Generate a response from the Gemini Vision model.
    
    Parameters:
        system_prompt (str): Instructional or context-setting text for the model.
        image_data (list): Encoded image bytes and metadata.
        user_prompt (str): The user's textual query.
        
    Returns:
        str: The model-generated response.
    """
    model = genai.GenerativeModel("gemini-pro-vision")
    response = model.generate_content([system_prompt, image_data[0], user_prompt])
    return response.text


def prepare_image_input(uploaded_file):
    """
    Convert the uploaded file into the proper format for the Gemini API.
    
    Parameters:
        uploaded_file (UploadedFile): Image file from Streamlit uploader.
        
    Returns:
        list: A list containing a dictionary with MIME type and byte data.
    """
    if uploaded_file is not None:
        image_bytes = uploaded_file.getvalue()
        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": image_bytes
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("⚠ No image file was uploaded.")


# ============================================================
# 3️⃣ Initialize Streamlit Application
# ------------------------------------------------------------
# Set up the UI components and user input workflow.
# ============================================================

st.set_page_config(page_title="🍎 Gemini Vision Demo")
st.header("Gemini Vision - Nutrition Analysis Chatbot")

# Text input for user's question or custom prompt
user_input = st.text_input("Enter your question or description:", key="user_input")

# Image uploader (accepts JPG, JPEG, PNG)
uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

# Display uploaded image preview
if uploaded_file is not None:
    display_image = Image.open(uploaded_file)
    st.image(display_image, caption="Uploaded Image Preview", use_column_width=True)

# Submit button to process the image
submit_button = st.button("Analyze Image")

# ============================================================
# 4️⃣ Define the System Prompt
# ------------------------------------------------------------
# This serves as a structured instruction for the model.
# It defines the expected output format and task.
# ============================================================
nutrition_prompt = """
You are a professional nutritionist. 
Analyze the food items present in the image and estimate their total calorie content.
Provide the output in the following format:

1. Item 1 - [Calories]
2. Item 2 - [Calories]
...
Total Calories: [Sum]
"""

# ============================================================
# 5️⃣ Generate and Display Model Response
# ------------------------------------------------------------
# When the user clicks "Analyze Image", ensure that both
# a text prompt and an image are provided before processing.
# If both inputs are valid, send them to the Gemini model and
# display the AI-generated response in a formatted output.
# ============================================================
if submit_button:
    if uploaded_file and user_input:
        try:
            image_data = prepare_image_input(uploaded_file)
            response = get_gemini_response(nutrition_prompt, image_data, user_input)
            st.subheader("💡 Model’s Response:")
            st.write(response)
        except Exception as e:
            st.error(f"❌ An error occurred: {e}")
    else:
        st.warning("⚠️ Please provide both a text prompt and an image before submitting.")
