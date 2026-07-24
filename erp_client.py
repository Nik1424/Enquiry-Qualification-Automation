"""
ERPNext API Client.

This module provides helper functions for communicating
with ERPNext using the REST API.

Functions:
- get_headers()
- get()
- get_doc()
"""


import json
import os
from pathlib import Path

import requests

from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

BASE_URL = os.getenv("ERP_BASE_URL")
API_KEY = os.getenv("ERP_API_KEY")
API_SECRET = os.getenv("ERP_API_SECRET")

if not all([BASE_URL, API_KEY, API_SECRET]):
    raise ValueError(
        "ERPNext credentials are missing. Create a local .env file from .env.example and add your own values. Do not commit this file."
    )


def get_headers():
    """
    Create the HTTP headers required for ERPNext API
    authentication.

    Returns:
        dict:
            HTTP headers containing the API token and
            content type.
    """
    return {
        "Authorization": f"token {API_KEY}:{API_SECRET}",
        "Content-Type": "application/json"
    }


def get(
    doctype,
    filters=None,
    fields=None,
    limit=500
):
    """
    Retrieve multiple records from an ERPNext DocType.

    Args:
        doctype (str):
            ERPNext DocType name.

        filters (list, optional):
            Filters to apply while fetching records.

        fields (list, optional):
            Fields to retrieve.

        limit (int):
            Maximum number of records to fetch.

    Returns:
        list:
            List of ERPNext records.
    """

    url = f"{BASE_URL}/api/resource/{doctype}"

    params = {
    "limit_page_length": limit
    }

    if filters:
        params["filters"] = json.dumps(filters)

    if fields:
        params["fields"] = json.dumps(fields)

    try:

        response = requests.get(
        url,
        headers=get_headers(),
        params=params,
        timeout=30
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as e:

        raise Exception(
        f"ERPNext API Error: {e}"
        )

    return response.json().get("data", [])

def add_comment(doctype, name, text):
    """
    Add a comment to an ERPNext document.

    Args:
        doctype (str): ERPNext DocType (e.g. "Lead")
        name (str): Document ID (e.g. "LEAD-00001")
        text (str): Comment text

    Returns:
        dict: ERPNext API response
    """

    payload = {
        "comment_type": "Comment",
        "reference_doctype": doctype,
        "reference_name": name,
        "content": text
    }

    url = f"{BASE_URL}/api/resource/Comment"

    response = requests.post(
        url,
        headers=get_headers(),
        json=payload
    )

    response.raise_for_status()

    return response.json()