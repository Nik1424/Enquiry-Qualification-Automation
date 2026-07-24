from erp_client import get, add_comment
from analyzer import classify_product,classify_sector,calculate_priority,detect_duplicates,detect_stale_leads
from config import AE_ROUTING
import pandas as pd



def generate_lead_qualification_report():

    """
    Generate the Lead Qualification Report.

    This function fetches Lead records from ERPNext,
    classifies Product and Application Sector,
    assigns the appropriate Application Engineer,
    calculates the Lead Priority Score,
    adds a qualification comment to ERPNext,
    exports the report to Excel,
    and returns the resulting DataFrame.
    """

    try:

        # ==========================================================
        # FETCH LEADS
        # ==========================================================

        leads = get(
            "Lead",
            fields=[
                "name",
                "lead_name",
                "company_name",
                "remarks",
                "product_category",
                "request_type",
                "status",
                "buying_status",
                "mobile_no",
                "phone",
                "email_id",     
                "customer",
                "annual_revenue",
                "creation"       
]
        )

        results = []

        # ==========================================================
        # PROCESS LEADS
        # ==========================================================

        for lead in leads:

            try:

                remarks = str(
                    lead.get("remarks") or ""
                ).strip()

                product_category = str(
                    lead.get("product_category") or ""
                ).strip()

                request_type = str(
                    lead.get("request_type") or ""
                ).strip()

                lead_name = str(
                    lead.get("lead_name") or ""
                ).strip()

                # ----------------------------------------------
                # Build Classification Text
                # ----------------------------------------------

                classification_text = " ".join(
                    filter(
                        None,
                        [
                            remarks,
                            product_category,
                            request_type,
                            lead_name
                        ]
                    )
                )

                if not classification_text:
                    classification_text = lead_name

                # ----------------------------------------------
                # Product Classification
                # ----------------------------------------------

                product = classify_product(
                    classification_text
                )

                # ----------------------------------------------
                # Sector Classification
                # ----------------------------------------------

                sector = classify_sector(
                    classification_text
                )

                # ----------------------------------------------
                # AE Routing
                # ----------------------------------------------

                assigned_engineer = AE_ROUTING.get(
                    product,
                    "Unassigned"
                )

                # ----------------------------------------------
                # Priority Score
                # ----------------------------------------------

                priority_score = calculate_priority(
                    lead
                )

                # ----------------------------------------------
                # Build Comment
                # ----------------------------------------------

                comment = f"""
Enquiry Qualification Automation Completed

Lead Name: {lead_name}

Product: {product}

Application Sector: {sector}

Assigned Engineer: {assigned_engineer}

Priority Score: {priority_score}

Generated automatically by Enquiry Qualification Automation.
"""

                try:

                    add_comment(
                        "Lead",
                        lead["name"],
                        comment
                    )

                except Exception as e:

                    print(
                        f"Failed to add comment for {lead['name']} : {e}"
                    )

                # ----------------------------------------------
                # Store Result
                # ----------------------------------------------

                results.append({

                        "lead_id": lead["name"],

                        "lead_name": lead_name,

                        "company_name": lead.get("company_name"),

                        "status": lead.get("status"),

                        "creation": lead.get("creation"),

                        "mobile_no": lead.get("mobile_no"),

                        "phone": lead.get("phone"),

                        "email_id": lead.get("email_id"),

                        "customer": lead.get("customer"),

                        "buying_status": lead.get("buying_status"),

                        "annual_revenue": lead.get("annual_revenue"),

                        "classification_text": classification_text,

                        "product": product,

                        "application_sector": sector,

                        "assigned_engineer": assigned_engineer,

                        "priority_score": priority_score

                        })

            except Exception as e:

                print(
                    f"Skipping Lead {lead['name']} : {e}"
                )

        # ==========================================================
        # CREATE DATAFRAME
        # ==========================================================

        lead_report_df = pd.DataFrame(results)

        print("\n===== LEAD QUALIFICATION REPORT =====\n")

        print(lead_report_df)

        # ==========================================================
        # EXPORT TO EXCEL
        # ==========================================================

        lead_report_df.to_excel(
            "lead_qualification_report.xlsx",
            index=False
        )

        print(
            "\n✓ Lead Qualification Report generated successfully."
        )

        return lead_report_df

    except Exception as e:

        print(
            f"Error generating Lead Qualification Report : {e}"
        )

        return pd.DataFrame()



# ==========================================================
# DUPLICATE CHECK
# ==========================================================

def generate_duplicate_report(lead_df):
    """
    Generate the Duplicate Lead Report.

    This function detects duplicate Lead records using Mobile Number
    and Email Address, generates a duplicate lead report, exports it
    to an Excel file, and returns the resulting DataFrame.

    Args:
        lead_df (pandas.DataFrame):
            Lead data retrieved from ERPNext.

    Returns:
        pandas.DataFrame: DataFrame containing duplicate Lead records.
    """

    try:

        # Detect Duplicate Leads
        lead_df = detect_duplicates(lead_df)

        # Filter Duplicate Records
        duplicates_df = lead_df[
            lead_df["duplicate_flag"]
        ]

        print("\n===== DUPLICATE LEADS =====\n")
        print(duplicates_df)

        # Export Excel Report
        duplicates_df.to_excel(
            "duplicate_leads.xlsx",
            index=False
        )

        print("\n✓ Duplicate Lead Report generated successfully.")

        return duplicates_df

    except Exception as e:

        print(f"Error generating Duplicate Report : {e}")

        return pd.DataFrame()
    


# ==========================================================
# STALE LEAD ALERT
# ==========================================================
def generate_stale_lead_report(lead_df):
    """
    Generate the Stale Lead Report.

    This function identifies stale Leads based on Lead Age and Status,
    generates a stale lead report, exports it to an Excel file, and
    returns the resulting DataFrame.

    Args:
        lead_df (pandas.DataFrame):
            Lead data retrieved from ERPNext.

    Returns:
        pandas.DataFrame: DataFrame containing stale Lead records.
    """

    try:

        # Detect Stale Leads
        lead_df = detect_stale_leads(lead_df)

        # Filter Stale Leads
        stale_leads_df = lead_df[
            lead_df["stale_flag"]
        ]

        print("\n===== STALE LEADS =====\n")

        print(
            stale_leads_df[
                [
                    "lead_name",
                    "status",
                    "creation",
                    "lead_age_hours"
                ]
            ]
        )

        # Export Excel Report
        stale_leads_df.to_excel(
            "stale_leads.xlsx",
            index=False
        )

        print("\n✓ Stale Lead Report generated successfully.")

        return stale_leads_df

    except Exception as e:

        print(f"Error generating Stale Lead Report : {e}")

        return pd.DataFrame()
    


def main():

    """
    Execute the Enquiry Qualification Automation workflow.

    This function coordinates the complete automation process by
    generating the Lead Qualification Report,
    Duplicate Lead Report,
    and Stale Lead Report.
    """

    lead_df = generate_lead_qualification_report()

    if not lead_df.empty:

        generate_duplicate_report(lead_df)

        generate_stale_lead_report(lead_df)

if __name__ == "__main__":

    main()
