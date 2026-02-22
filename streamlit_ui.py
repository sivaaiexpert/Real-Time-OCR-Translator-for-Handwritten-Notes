import streamlit as st
from PIL import Image
import os

from utils.image_preprocessing import preprocess_image
from utils.ocr_extraction import extract_text_from_image
from utils.translator import translate_text

def run_app():
    st.title("📝 Real-Time OCR Translator")
    uploaded_file = st.file_uploader("Upload Handwritten Note", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Image")

        # ✅ Create 'output' folder if it doesn't exist
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)

        save_path = os.path.join(output_dir, "temp_img.jpg")
        img.save(save_path)

        processed_img = preprocess_image(save_path)
        extracted_text = extract_text_from_image(processed_img)
        translated_text = translate_text(extracted_text)

        st.subheader("🔍 Extracted Text:")
        st.write(extracted_text)

        st.subheader("🌐 Translated Text (English):")
        st.write(translated_text)
