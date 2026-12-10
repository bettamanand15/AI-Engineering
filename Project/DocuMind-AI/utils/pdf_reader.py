""" import fitz  # PyMuPDF

def extract_text_from_pdfs(file_paths):
    all_text = ""
    for path in file_paths:
        doc = fitz.open(path)
        for page in doc:
            all_text += page.get_text()
    return all_text """

import fitz  # PyMuPDF
import pytesseract
from PIL import Image

# 🔥 SET YOUR TESSERACT PATH (CHANGE THIS PATH)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_pdfs(file_paths):
    all_text = ""

    for path in file_paths:
        doc = fitz.open(path)

        for page in doc:
            # TEXT
            all_text += page.get_text()

            # IMAGES INSIDE PDF
            image_list = page.get_images(full=True)

            for img in image_list:
                xref = img[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]

                img = Image.open(io.BytesIO(image_bytes))

                text = pytesseract.image_to_string(img)
                all_text += text

    return all_text


# 🔥 NEW: IMAGE SUPPORT
def extract_text_from_images(image_paths):
    all_text = ""

    for path in image_paths:
        img = Image.open(path)
        text = pytesseract.image_to_string(img)
        all_text += text

    return all_text