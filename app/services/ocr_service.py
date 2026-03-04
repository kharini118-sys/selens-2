import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

def extract_text_from_pdf(file_path):

    text = ""

    if file_path.lower().endswith(".pdf"):
        images = convert_from_path(file_path)
        for img in images:
            text += pytesseract.image_to_string(img)

    elif file_path.lower().endswith((".png", ".jpg", ".jpeg")):
        img = Image.open(file_path)
        text += pytesseract.image_to_string(img)

    return text