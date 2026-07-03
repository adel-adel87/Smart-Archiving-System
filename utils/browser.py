"""
browser.py
--------------------------------------------------
Browse archived documents.
"""

import os

from config import RESULTS_DIR
from utils.file_reader import (
    extract_text_from_pdf,
    extract_text_from_word,
    extract_text_from_image
)

from utils.dataset_manager import (
    find_by_filename
)


SUPPORTED_EXTENSIONS = (
    ".pdf",
    ".docx",
    ".txt",
    ".png",
    ".jpg",
    ".jpeg"
)


# =====================================================
# Get Categories
# =====================================================

def get_subcategories():

    if not os.path.exists(RESULTS_DIR):

        return []

    folders = []

    for item in os.listdir(RESULTS_DIR):

        path = os.path.join(RESULTS_DIR, item)

        if os.path.isdir(path):

            folders.append(item)

    return sorted(folders)


# =====================================================
# Get Files
# =====================================================

def get_files_in_subfolder(subcategory):

    folder = os.path.join(

        RESULTS_DIR,

        subcategory

    )

    if not os.path.exists(folder):

        return []

    files = [

        f

        for f in os.listdir(folder)

        if

        f.lower().endswith(SUPPORTED_EXTENSIONS)

    ]

    return sorted(files)


# =====================================================
# Read Document
# =====================================================

def read_document(file_path):

    extension = os.path.splitext(

        file_path

    )[1].lower()

    if extension == ".txt":

        with open(

            file_path,

            encoding="utf-8"

        ) as f:

            return f.read()

    if extension == ".pdf":

        return extract_text_from_pdf(file_path)

    if extension == ".docx":

        return extract_text_from_word(file_path)

    if extension in [

        ".png",

        ".jpg",

        ".jpeg"

    ]:

        return extract_text_from_image(file_path)

    return ""


# =====================================================
# Browse Document
# =====================================================

def browse_document(

    subcategory,

    filename

):

    file_path = os.path.join(

        RESULTS_DIR,

        subcategory,

        filename

    )

    if not os.path.exists(file_path):

        return None

    text = read_document(file_path)

    language, row = find_by_filename(filename)

    doc_id = None

    if row is not None:

        doc_id = row["doc_id"]

    return {

        "doc_id": doc_id,

        "language": language,

        "content": text,

        "path": file_path

    }


# =====================================================
# Get File Path
# =====================================================

def get_file_path(

    subcategory,

    filename

):

    path = os.path.join(

        RESULTS_DIR,

        subcategory,

        filename

    )

    if os.path.exists(path):

        return path

    return None


# =====================================================
# Abstract
# =====================================================

def get_abstract(

    subcategory,

    filename,

    words=100

):

    document = browse_document(

        subcategory,

        filename

    )

    if document is None:

        return ""

    text = document["content"]

    if not text:

        return ""

    sentence = text.split(".")

    if sentence:

        return sentence[0]

    return " ".join(

        text.split()[:words]

    )