"""
Test File: test_stale.py

Purpose:
Unit testing for Stale Lead Detection
"""

import sys
import os
import pandas as pd
from datetime import datetime, timedelta

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import detect_stale_leads


def run_stale_tests():

    now = datetime.now()

    data = {
        "lead_name": [
            "Lead A",
            "Lead B",
            "Lead C",
            "Lead D"
        ],

        "creation": [
            now - timedelta(hours=72),   # Stale
            now - timedelta(hours=50),   # Stale
            now - timedelta(hours=24),   # Fresh
            now - timedelta(hours=10)    # Fresh
        ],

        "status": [
            "Open",
            "Lead",
            "Open",
            "Converted"
        ]
    }

    df = pd.DataFrame(data)

    result = detect_stale_leads(df)

    print("\n========== STALE LEAD TEST ==========\n")

    print(
        result[
            [
                "lead_name",
                "status",
                "lead_age_hours",
                "stale_flag"
            ]
        ]
    )

    stale_count = result["stale_flag"].sum()

    print("\n----------------------------------------")
    print(f"Total Stale Leads : {stale_count}")

    if stale_count == 2:
        print("Result : PASS ✅")
    else:
        print("Result : FAIL ❌")


if __name__ == "__main__":
    run_stale_tests()