"""
file_reader.py
--------------------------------------
Responsible for reading all supported
document formats.
"""

import os
import tempfile

import cv2
import pdfplumber
import docx2txt
import numpy as np
import pytesseract

from PIL import Image


# -----------------------------------------------------
# PDF
# -----------------------------------------------------

def extract_text_from_pdf(path: str) -> str:

    text = ""

    try:

        with pdfplumber.open(path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:

                    text += page_text + "\n"

    except Exception as e:

        print(e)

    return text.strip()


# -----------------------------------------------------
# DOCX
# -----------------------------------------------------

def extract_text_from_word(path: str) -> str:

    try:

        return docx2txt.process(path).strip()

    except Exception as e:

        print(e)

        return ""


# -----------------------------------------------------
# IMAGE OCR
# -----------------------------------------------------

def extract_text_from_image(path: str) -> str:

    try:

        image = Image.open(path)

        image = image.convert("L")

        image = np.array(image)

        image = cv2.fastNlMeansDenoising(
            image,
            None,
            30,
            7,
            21
        )

        config = "--oem 3 --psm 6 -l eng+ara"

        text = pytesseract.image_to_string(
            image,
            config=config
        )

        return text.strip()

    except Exception as e:

        print(e)

        return ""


# -----------------------------------------------------
# MAIN READER
# -----------------------------------------------------

def read_file_content(file_obj):

    suffix = os.path.splitext(file_obj.name)[1]

    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix
        ) as tmp:

            temp_path = tmp.name

            file_obj.seek(0)

            tmp.write(file_obj.read())

        suffix = suffix.lower()

        if suffix == ".pdf":

            text = extract_text_from_pdf(temp_path)

        elif suffix == ".docx":

            text = extract_text_from_word(temp_path)

        elif suffix == ".txt":

            with open(
                temp_path,
                encoding="utf-8"
            ) as f:

                text = f.read()

        elif suffix in [

            ".png",

            ".jpg",

            ".jpeg"

        ]:

            text = extract_text_from_image(
                temp_path
            )

        else:

            return (
                "Unsupported file format.",
                None
            )

        if not text.strip():

            return (

                "No readable text found.",

                None

            )

        return (

            None,

            text

        )

    finally:

        if temp_path and os.path.exists(temp_path):

            os.remove(temp_path)