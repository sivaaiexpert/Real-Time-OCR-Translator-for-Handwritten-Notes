### 📝 Real-Time OCR Translator
A Streamlit-based Optical Character Recognition (OCR) application that extracts text from handwritten or printed images and translates it into English in real time. This project uses OpenCV for image preprocessing, Tesseract OCR for text extraction, and Deep Translator for language translation.

### 🚀 Features
- Upload handwritten or printed images
- Image preprocessing using OpenCV (grayscale, blur, thresholding)
- Text extraction using Tesseract OCR
- Automatic language detection and translation to English
- Interactive UI built with Streamlit
- Real-time OCR and translation pipeline


### Project Structure

<img width="426" height="269" alt="image" src="https://github.com/user-attachments/assets/211526a0-85fe-4f4c-b684-1397796d3e26" />

### 🛠️ Tech Stack
- Python
- OpenCV
- Tesseract OCR
- Streamlit
- Pillow
- Deep Translator

### 📌 How It Works
- User uploads an image via the Streamlit interface
- Image is preprocessed (grayscale + noise reduction + thresholding)
- Tesseract OCR extracts text from the processed image
- Extracted text is automatically translated to English
- Results are displayed in real-time on the UI

The app pipeline is triggered through the Streamlit UI runner in the main entry file. 

### ▶️ Usage

Run the application:
   ***streamlit run main.py***

Then:
- Upload a handwritten or printed image
- View extracted text
- See the translated English output instantly

The UI allows image upload, OCR extraction, and translation display in one interface. 

### 🔬 Core Modules
🖼️ Image Preprocessing
- Uses OpenCV techniques like grayscale conversion, Gaussian blur, and Otsu thresholding to improve OCR accuracy. 

🔎 OCR Extraction
- Text is extracted from processed images using Tesseract OCR engine. 

🌐 Translation
- Extracted text is translated automatically using Google Translator via deep-translator. 

🎯 Use Cases
- Digitizing handwritten notes
- Document text extraction
- Multilingual text translation
- Academic and research projects

### 📸 Demo Workflow
Upload Image → Preprocess → OCR Extraction → Translation → Display Results
