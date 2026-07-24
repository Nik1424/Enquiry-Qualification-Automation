"""
Business logic for the Enquiry Qualification Automation project.

This module contains helper functions for:
- Product Classification
- Sector Classification
- Lead Priority Scoring
- Duplicate Lead Detection
- Stale Lead Detection
"""


import pandas as pd

from datetime import datetime

from config import (
    PRODUCT_KEYWORDS,
    SECTOR_KEYWORDS,
    SCORE_WEIGHTS,
)



def classify_product(text):
    """
    Classify a product based on Item Name, Description,
    and Item Code.

    Args:
        text (str):
            Combined Item Name, Description, and Item Code.

    Returns:
        str:
            Classified product category.
    """
    text = str(text or "").upper()

    for product, keywords in PRODUCT_KEYWORDS.items():

        for keyword in keywords:

            if keyword.upper() in text:
                return product

    return "General"




def classify_sector(text):
    """
    Classify the application sector based on Item
    information.

    Args:
        text (str):
            Combined Item Name, Description, and Item Code.

    Returns:
        str:
            Classified application sector.
    """
    text = str(text or "").lower()

    for sector, keywords in SECTOR_KEYWORDS.items():

        for keyword in keywords:

            if keyword in text:
                return sector

    return "General"



def calculate_priority(lead):
    """
    Calculate the priority score of a Lead.

    The score is calculated using business rules such as
    company information, contact details, customer status,
    annual revenue, budget keywords, and buying status.

    Args:
        lead (dict):
            Lead record retrieved from ERPNext.

    Returns:
        int:
            Calculated priority score.
    """

    score = 0

    # Company
    if lead.get("company_name"):
        score += SCORE_WEIGHTS["company"]

    # Contact
    if lead.get("mobile_no") or lead.get("phone"):
        score += SCORE_WEIGHTS["phone"]

    # Future Ready - Existing Customer
    if lead.get("customer"):
        score += SCORE_WEIGHTS["repeat"]

    # Annual Revenue
    try:
        annual_revenue = float(
        lead.get("annual_revenue") or 0
        )
    except (TypeError, ValueError):
        annual_revenue = 0
        
    if annual_revenue > 0:
        score += SCORE_WEIGHTS["revenue"]

    # Budget / Requirement
    remarks = str(
        lead.get("remarks", "")
    ).lower()

    priority_keywords = [
        "budget",
        "requirement",
        "quotation",
        "existing",
        "urgent"
    ]

    if any(keyword in remarks for keyword in priority_keywords):
        score += SCORE_WEIGHTS["budget"]

    # Buying Status
    buying_status = str(
        lead.get("buying_status", "")
    ).lower()

    if "very hot" in buying_status:
        score += SCORE_WEIGHTS["very_hot"]

    elif "hot" in buying_status:
        score += SCORE_WEIGHTS["hot"]

    elif "warm" in buying_status:
        score += SCORE_WEIGHTS["warm"]

    elif "cold" in buying_status:
        score += SCORE_WEIGHTS["cold"]

    return score




def detect_duplicates(lead_df):
    """
    Detect duplicate Lead records.

    Duplicate Leads are identified using Mobile Number
    and Email Address.

    Args:
        lead_df (pandas.DataFrame):
            Lead DataFrame.

    Returns:
        pandas.DataFrame:
            Updated DataFrame containing duplicate flags.
    """

    lead_df["email_id"] = (
        lead_df["email_id"]
        .fillna("")
        .str.strip()
    )

    lead_df["duplicate_mobile"] = (
        lead_df["mobile_no"].notna()
        &
        lead_df.duplicated(
            subset=["mobile_no"],
            keep=False
        )
    )

    lead_df["duplicate_email"] = (
        lead_df["email_id"].ne("")
        &
        lead_df.duplicated(
            subset=["email_id"],
            keep=False
        )
    )

    lead_df["duplicate_flag"] = (
        lead_df["duplicate_mobile"]
        |
        lead_df["duplicate_email"]
    )

    return lead_df



def detect_stale_leads(lead_df):
    """
    Identify stale Lead records.

    A Lead is considered stale if it is older than
    48 hours and remains in an active status.

    Args:
        lead_df (pandas.DataFrame):
            Lead DataFrame.

    Returns:
        pandas.DataFrame:
            Updated DataFrame containing stale lead flags.
    """

    # Convert creation column to datetime
    lead_df["creation"] = pd.to_datetime(
        lead_df["creation"]
    )

    # Current time
    current_time = datetime.now()

    # Calculate lead age in hours
    lead_df["lead_age_hours"] = (
        current_time - lead_df["creation"]
    ).dt.total_seconds() / 3600

    # Active Lead Statuses
    active_statuses = [
        "Open",
        "Lead",
        "Replied"
    ]

    # Mark stale leads
    lead_df["stale_flag"] = (
        (lead_df["lead_age_hours"] > 48)
        &
        (lead_df["status"].isin(active_statuses))
    )

    return lead_df