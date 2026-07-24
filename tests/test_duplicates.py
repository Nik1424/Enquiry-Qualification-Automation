"""
Test File: test_duplicates.py

Purpose:
Unit testing for Duplicate Lead Detection
"""

import sys
import os
import pandas as pd

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import detect_duplicates


def run_duplicate_tests():

    data = {
        "lead_name": [
            "Lead A",
            "Lead B",
            "Lead C",
            "Lead D",
            "Lead E"
        ],

        "mobile_no": [
            "9876543210",
            "9876543210",
            "9999999999",
            "8888888888",
            "7777777777"
        ],

        "email_id": [
            "abc@test.com",
            "xyz@test.com",
            "abc@test.com",
            "pqr@test.com",
            ""
        ]
    }

    df = pd.DataFrame(data)

    result = detect_duplicates(df)

    print("\n========== DUPLICATE DETECTION TEST ==========\n")

    print(
        result[
            [
                "lead_name",
                "mobile_no",
                "email_id",
                "duplicate_mobile",
                "duplicate_email",
                "duplicate_flag"
            ]
        ]
    )

    duplicate_count = result["duplicate_flag"].sum()

    print("\n---------------------------------------------")
    print(f"Total Duplicate Leads : {duplicate_count}")

    if duplicate_count == 3:
        print("Result : PASS ✅")
    else:
        print("Result : FAIL ❌")


if __name__ == "__main__":
    run_duplicate_tests()
    