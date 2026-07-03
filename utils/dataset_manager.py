"""
=========================================================
dataset_manager.py
---------------------------------------------------------
Manage Excel datasets for the Smart Archiving System.
=========================================================
"""

import os
import shutil
import uuid
import pandas as pd

from config import (
    DATASET_PATHS,
    RESULTS_DIR,
    DEFAULT_SUBCATEGORIES
)


# ==========================================================
# Load Dataset
# ==========================================================

def load_dataset(language: str) -> pd.DataFrame:
    """
    Load dataset of the selected language.

    If the dataset does not exist,
    create an empty one automatically.
    """

    if language not in DATASET_PATHS:
        raise ValueError(f"Unsupported language: {language}")

    dataset_path = DATASET_PATHS[language]

    if not os.path.exists(dataset_path):

        columns = [

            "doc_id",

            "Domain",

            "Sub-domain",

            "Paragraph",

            "Filename"

        ]

        df = pd.DataFrame(columns=columns)

        df.to_excel(dataset_path, index=False)

        return df

    return pd.read_excel(dataset_path)


# ==========================================================
# Save Dataset
# ==========================================================

def save_dataset(language: str, dataframe: pd.DataFrame):

    dataframe.to_excel(

        DATASET_PATHS[language],

        index=False

    )


# ==========================================================
# Update Categories
# ==========================================================

def update_categories():

    """
    Read all datasets
    and return all available sub-categories.
    """

    categories = set()

    for language in DATASET_PATHS.keys():

        df = load_dataset(language)

        if "Sub-domain" not in df.columns:
            continue

        values = (

            df["Sub-domain"]

            .dropna()

            .astype(str)

            .tolist()

        )

        categories.update(values)

    if len(categories) == 0:

        return DEFAULT_SUBCATEGORIES

    return sorted(categories)


# ==========================================================
# Add Document
# ==========================================================

def add_document(

    language,

    domain,

    subdomain,

    paragraph,

    filename,

    source_file

):

    """
    Save uploaded document
    inside results folder
    then register it inside
    the Excel dataset.
    """

    df = load_dataset(language)

    doc_id = str(uuid.uuid4())

    # ---------------------------------------

    category_folder = os.path.join(

        RESULTS_DIR,

        subdomain

    )

    os.makedirs(

        category_folder,

        exist_ok=True

    )

    # ---------------------------------------
    # Handle duplicate filenames
    # ---------------------------------------

    original_name = filename

    name, extension = os.path.splitext(

        original_name

    )

    final_filename = original_name

    counter = 1

    while os.path.exists(

        os.path.join(

            category_folder,

            final_filename

        )

    ):

        final_filename = (

            f"{name}_{counter}{extension}"

        )

        counter += 1

    # ---------------------------------------
    # Copy uploaded file
    # ---------------------------------------

    destination = os.path.join(

        category_folder,

        final_filename

    )

    shutil.copy2(

        source_file,

        destination

    )

    # ---------------------------------------
    # Save metadata
    # ---------------------------------------

    new_row = {

        "doc_id": doc_id,

        "Domain": domain,

        "Sub-domain": subdomain,

        "Paragraph": paragraph,

        "Filename": final_filename

    }

    df = pd.concat(

        [

            df,

            pd.DataFrame([new_row])

        ],

        ignore_index=True

    )

    save_dataset(

        language,

        df

    )

    return doc_id
# ==========================================================
# Delete Document Record
# ==========================================================

def delete_document_record(language, filename):
    """
    Delete a document record from the dataset only.
    (The physical file is deleted by archive_manager.py)
    """

    df = load_dataset(language)

    if df.empty:
        return False

    original_count = len(df)

    df = df[df["Filename"] != filename]

    if len(df) == original_count:
        return False

    save_dataset(language, df)

    return True


# ==========================================================
# Get Document IDs
# ==========================================================

def get_doc_ids(language):

    df = load_dataset(language)

    if df.empty:
        return []

    if "doc_id" not in df.columns:
        return []

    return df["doc_id"].astype(str).tolist()


# ==========================================================
# Get Document By ID
# ==========================================================

def get_document(language, doc_id):

    df = load_dataset(language)

    if df.empty:
        return None

    result = df[
        df["doc_id"].astype(str) == str(doc_id)
    ]

    if result.empty:
        return None

    return result.iloc[0]


# ==========================================================
# Find Document By Filename
# ==========================================================

def find_by_filename(filename):

    for language in DATASET_PATHS.keys():

        df = load_dataset(language)

        if df.empty:
            continue

        if "Filename" not in df.columns:
            continue

        result = df[
            df["Filename"] == filename
        ]

        if not result.empty:

            return (

                language,

                result.iloc[0]

            )

    return None, None


# ==========================================================
# Search Documents
# ==========================================================

def search_documents(language, keyword):

    df = load_dataset(language)

    if df.empty:
        return pd.DataFrame()

    if not keyword:
        return pd.DataFrame()

    keyword = keyword.strip()

    if keyword == "":
        return pd.DataFrame()

    results = df[
        df["Paragraph"].str.contains(
            keyword,
            case=False,
            na=False
        )
    ]

    return results


# ==========================================================
# Get File Path
# ==========================================================

def get_file_path(doc_id, language):

    df = load_dataset(language)

    if df.empty:
        return None

    result = df[
        df["doc_id"].astype(str) == str(doc_id)
    ]

    if result.empty:
        return None

    subcategory = result.iloc[0]["Sub-domain"]

    filename = result.iloc[0]["Filename"]

    file_path = os.path.join(

        RESULTS_DIR,

        subcategory,

        filename

    )

    if os.path.exists(file_path):

        return file_path

    return None


# ==========================================================
# Dataset Statistics
# ==========================================================

def dataset_statistics():

    statistics = {}

    total_documents = 0

    total_categories = set()

    for language in DATASET_PATHS.keys():

        df = load_dataset(language)

        documents = len(df)

        categories = 0

        if "Sub-domain" in df.columns:

            categories = df["Sub-domain"].nunique()

            total_categories.update(

                df["Sub-domain"]

                .dropna()

                .tolist()

            )

        statistics[language] = {

            "documents": documents,

            "categories": categories

        }

        total_documents += documents

    statistics["total"] = {

        "documents": total_documents,

        "categories": len(total_categories)

    }

    return statistics