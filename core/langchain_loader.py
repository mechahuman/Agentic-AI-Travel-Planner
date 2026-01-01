from langchain_community.document_loaders import JSONLoader
from pathlib import Path
import os
import json

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"


def load_json_as_documents(filename):
    loader = JSONLoader(
        file_path = str(DATA_DIR / filename),
        jq_schema = ".[ ]",
        text_content = False
    )

    return loader.load()

def documents_to_records(documents):
    return [json.loads(doc.page_content) for doc in documents]



