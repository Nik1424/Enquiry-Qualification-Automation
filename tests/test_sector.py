"""
Test File: test_sector.py

Purpose:
Unit testing for Sector Classification
"""

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import classify_sector


def run_sector_tests():

    test_cases = [

        (
            "Granite quarry with jaw crusher",
            "Aggregates"
        ),

        (
            "Coal mining project with wagon tippler",
            "Mining"
        ),

        (
            "NTPC thermal power plant",
            "Power"
        ),

        (
            "Road and highway infrastructure project",
            "Construction"
        ),

        (
            "Steel plant with blast furnace",
            "Steel"
        ),

        (
            "Port with ship loader",
            "Ports"
        ),

        (
            "Unknown customer requirement",
            "General"
        )

    ]

    passed = 0

    print("\n========== SECTOR CLASSIFICATION TEST ==========\n")

    for i, (text, expected) in enumerate(test_cases, start=1):

        actual = classify_sector(text)

        status = "PASS" if actual == expected else "FAIL"

        if status == "PASS":
            passed += 1

        print(f"TC-{i}")
        print(f"Input     : {text}")
        print(f"Expected  : {expected}")
        print(f"Actual    : {actual}")
        print(f"Result    : {status}")
        print("-" * 60)

    print(f"\nSummary : {passed}/{len(test_cases)} Test Cases Passed")
    


if __name__ == "__main__":
    run_sector_tests()