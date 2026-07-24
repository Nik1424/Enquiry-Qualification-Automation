"""
Test File: test_api.py

Purpose:
Integration testing for ERPNext API
"""

import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from erp_client import get


def run_api_test():

    print("\n========== ERPNEXT API TEST ==========\n")

    try:

        leads = get(
            "Lead",
            fields=[
                "name",
                "lead_name",
                "company_name",
                "status"
            ],
            limit=5
        )

        print(f"Connection Status : SUCCESS")
        print(f"Records Retrieved : {len(leads)}\n")

        print("----------------------------------------")

        for lead in leads:

            print(f"Lead ID      : {lead.get('name')}")
            print(f"Lead Name    : {lead.get('lead_name')}")
            print(f"Company      : {lead.get('company_name')}")
            print(f"Status       : {lead.get('status')}")
            print("----------------------------------------")

        print("\nResult : PASS ✅")

    except Exception as e:

        print(f"Connection Failed : {e}")
        print("\nResult : FAIL ❌")


if __name__ == "__main__":
    run_api_test()