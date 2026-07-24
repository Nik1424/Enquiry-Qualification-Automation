"""
Test File: test_product.py

Purpose:
Unit testing for Product Classification
"""

import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import classify_product


def run_product_tests():

    test_cases = [

        (
            "Customer requires a jaw crusher for granite quarry",
            "Jaw Crusher"
        ),

        (
            "Need cone crusher for secondary crushing",
            "Cone Crusher"
        ),

        (
            "Looking for wagon tippler",
            "Wagon Tippler"
        ),

        (
            "Need dry mortar plant",
            "Dry Mortar"
        ),

        (
            "Need vibrating screen",
            "Screen"
        ),

        (
            "Looking for apron feeder",
            "Feeder"
        ),

        (
            "Need stacker reclaimer",
            "Stacker"
        ),

        (
            "Unknown equipment",
            "General"
        )

    ]

    passed = 0

    print("\n========== PRODUCT CLASSIFICATION TEST ==========\n")

    for i, (text, expected) in enumerate(test_cases, start=1):

        actual = classify_product(text)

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
    run_product_tests()