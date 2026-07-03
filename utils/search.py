"""
search.py
--------------------------------------------------
Document Search Module
"""

import pandas as pd

from utils.auth import is_logged_in
from utils.dataset_manager import (
    load_dataset,
    get_doc_ids
)


# ==========================================================
# Update Document IDs
# ==========================================================

def update_doc_ids(language):

    if not is_logged_in():

        return []

    return get_doc_ids(language)


# ==========================================================
# View Document by ID
# ==========================================================

def view_document_by_id(language, doc_id):

    if not is_logged_in():

        return "Please login first."

    df = load_dataset(language)

    if "doc_id" not in df.columns:

        return "Dataset error."

    result = df[

        df["doc_id"].astype(str)

        ==

        str(doc_id)

    ]

    if result.empty:

        return "Document not found."

    return result.iloc[0]["Paragraph"]


# ==========================================================
# Search Documents
# ==========================================================

def search_documents(language, keyword):

    if not is_logged_in():

        return "Please login first."

    if keyword is None:

        return "Enter a search keyword."

    keyword = keyword.strip()

    if keyword == "":

        return "Enter a search keyword."

    df = load_dataset(language)

    results = df[

        df["Paragraph"]

        .str.contains(

            keyword,

            case=False,

            na=False

        )

    ]

    if results.empty:

        return "No documents found."

    output = []

    output.append(

        f"Search Results ({language})"

    )

    output.append("")

    for _, row in results.iterrows():

        output.append(

            f"Doc ID : {row['doc_id']}"

        )

        output.append(

            f"Domain : {row['Domain']}"

        )

        output.append(

            f"Category : {row['Sub-domain']}"

        )

        output.append("")

        paragraph = row["Paragraph"]

        if len(paragraph) > 200:

            paragraph = paragraph[:200] + "..."

        output.append(paragraph)

        output.append("")

        output.append(

            "-" * 50

        )

    return "\n".join(output)


# ==========================================================
# Show Dataset Index
# ==========================================================

def show_index():

    if not is_logged_in():

        return "Please login first."

    output = []

    languages = [

        "ar",

        "en",

        "ru"

    ]

    for language in languages:

        output.append(

            f"\n====== {language.upper()} ======\n"

        )

        df = load_dataset(language)

        for _, row in df.iterrows():

            output.append(

                f"Doc ID : {row['doc_id']}"

            )

            output.append(

                f"Domain : {row['Domain']}"

            )

            output.append(

                f"Category : {row['Sub-domain']}"

            )

            paragraph = row["Paragraph"]

            if len(paragraph) > 150:

                paragraph = paragraph[:150] + "..."

            output.append(paragraph)

            output.append("")

    return "\n".join(output)


# ==========================================================
# Classification Results
# ==========================================================

def show_classifications(document_store):

    if not is_logged_in():

        return "Please login first."

    if len(document_store) == 0:

        return "No classification data."

    output = []

    for document in document_store:

        output.append(

            f"{document['title']}"

        )

        output.append(

            f"Category : {document['category']}"

        )

        output.append(

            f"Accuracy : {round(document['confidence']*100,2)} %"

        )

        output.append("")

    return "\n".join(output)