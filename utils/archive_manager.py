"""
archive_manager.py
----------------------------------------------
Archive Management Module
"""

import os
import shutil
import pandas as pd

from config import (
    ARCHIVE_DIR,
    RESULTS_DIR,
    DATASET_PATHS
)

from utils.auth import is_logged_in, is_manager
from utils.dataset_manager import (
    load_dataset,
    save_dataset
)


# ==========================================================
# Update Archive
# ==========================================================

def update_archive():

    archive = []

    for language in DATASET_PATHS:

        try:

            df = load_dataset(language)

            df["language"] = language

            archive.append(df)

        except Exception as e:

            print(e)

    if not archive:

        return False

    combined = pd.concat(

        archive,

        ignore_index=True

    )

    csv_path = os.path.join(

        ARCHIVE_DIR,

        "archive_data.csv"

    )

    excel_path = os.path.join(

        ARCHIVE_DIR,

        "archive_data.xlsx"

    )

    combined.to_csv(

        csv_path,

        index=False

    )

    combined.to_excel(

        excel_path,

        index=False

    )

    return True


# ==========================================================
# Delete Document
# ==========================================================

def delete_document(

    language,

    subcategory,

    filename

):

    if not is_logged_in():

        return False, "Please login first."

    if not is_manager():

        return False, "Access denied."

    file_path = os.path.join(

        RESULTS_DIR,

        subcategory,

        filename

    )

    if os.path.exists(file_path):

        os.remove(file_path)

    df = load_dataset(language)

    df = df[df["Filename"] != filename]

    save_dataset(language, df)

    update_archive()

    return True, "Document deleted successfully."


# ==========================================================
# Download Document
# ==========================================================

def download_document(

    subcategory,

    filename

):

    if not is_logged_in():

        return None

    file_path = os.path.join(

        RESULTS_DIR,

        subcategory,

        filename

    )

    if os.path.exists(file_path):

        return file_path

    return None


# ==========================================================
# Move Document
# ==========================================================

def move_document(

    source_category,

    destination_category,

    filename

):

    source = os.path.join(

        RESULTS_DIR,

        source_category,

        filename

    )

    destination_folder = os.path.join(

        RESULTS_DIR,

        destination_category

    )

    os.makedirs(

        destination_folder,

        exist_ok=True

    )

    destination = os.path.join(

        destination_folder,

        filename

    )

    shutil.move(

        source,

        destination

    )

    return destination


# ==========================================================
# Archive Statistics
# ==========================================================

def archive_statistics():

    archive_file = os.path.join(

        ARCHIVE_DIR,

        "archive_data.xlsx"

    )

    if not os.path.exists(

        archive_file

    ):

        return {

            "documents": 0,

            "languages": 0

        }

    df = pd.read_excel(

        archive_file

    )

    return {

        "documents": len(df),

        "languages": df["language"].nunique()

    }