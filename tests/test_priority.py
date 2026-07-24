"""
Test File: test_priority.py

Purpose:
Unit testing for Lead Priority Score Calculation
"""

import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import calculate_priority


def run_priority_tests():

    test_cases = [

        {
            "name": "High Priority Lead",

            "lead": {
                "company_name": "ABC Ltd",
                "mobile_no": "9876543210",
                "customer": "Customer-001",
                "annual_revenue": 1000000,
                "remarks": "Need urgent quotation with budget",
                "buying_status": "Very Hot"
            }
        },

        {
            "name": "Medium Priority Lead",

            "lead": {
                "company_name": "XYZ Pvt Ltd",
                "mobile_no": "9999999999",
                "customer": "",
                "annual_revenue": 500000,
                "remarks": "",
                "buying_status": "Warm"
            }
        },

        {
            "name": "Low Priority Lead",

            "lead": {
                "company_name": "",
                "mobile_no": "",
                "customer": "",
                "annual_revenue": 0,
                "remarks": "",
                "buying_status": "Cold"
            }
        }

    ]

    print("\n========== PRIORITY SCORE TEST ==========\n")

    for i, test in enumerate(test_cases, start=1):

        score = calculate_priority(test["lead"])

        print(f"TC-{i}")
        print(f"Scenario : {test['name']}")
        print(f"Priority Score : {score}")

        # Explain score breakdown
        lead = test["lead"]

        if lead.get("company_name"):
            print("✔ Company Present (+2)")

        if lead.get("mobile_no") or lead.get("phone"):
            print("✔ Contact Present (+1)")

        if lead.get("customer"):
            print("✔ Existing Customer (+3)")

        if float(lead.get("annual_revenue") or 0) > 0:
            print("✔ Revenue Available (+2)")

        if any(word in str(lead.get("remarks", "")).lower()
               for word in ["budget", "requirement", "quotation", "urgent", "existing"]):
            print("✔ Budget/Requirement Keyword (+2)")

        print(f"✔ Buying Status : {lead.get('buying_status')}")

        print("-" * 60)


if __name__ == "__main__":
    run_priority_tests()