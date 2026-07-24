# Enquiry Qualification Automation

A Python-based automation solution for qualifying ERPNext leads with minimal manual effort. The project fetches lead data from ERPNext, classifies products and application sectors, calculates lead priority, detects duplicates and stale leads, generates Excel reports, and updates CRM comments automatically.

## Overview

This project was designed to streamline the lead qualification process for sales and application engineering teams. Instead of reviewing every incoming lead manually, the workflow automates the most repetitive tasks:

- Fetch lead data from ERPNext CRM
- Classify the product requested by the lead
- Identify the likely application sector
- Assign an application engineer based on product routing rules
- Calculate a priority score for the lead
- Detect duplicate and stale leads
- Export reports to Excel
- Post a qualification summary as a comment in ERPNext

## What the project does

The application follows a simple but effective automation pipeline:

1. Connects to ERPNext using REST APIs
2. Pulls lead records from the Lead DocType
3. Builds a classification text from lead details such as remarks, product category, request type, and lead name
4. Uses keyword-based rules to:
   - classify the product
   - classify the application sector
   - assign an application engineer
   - calculate a priority score
5. Creates Excel reports for:
   - qualified leads
   - duplicate leads
   - stale leads
6. Adds an automated qualification comment back to ERPNext

## Key Features

- ERPNext API integration for fetching leads
- Product classification for mining, aggregates, construction, and industrial equipment leads
- Sector classification using business-specific keywords
- Priority scoring based on company details, contact presence, revenue, urgency, and buying status
- Duplicate lead detection using mobile number and email
- Stale lead detection for older active leads
- Excel report generation using Pandas and OpenPyXL
- Automated ERPNext comment updates
- Unit test coverage for major logic modules

## Tech Stack

- Python 3.x
- Pandas
- Requests
- python-dotenv
- OpenPyXL
- pytest

## Project Workflow

```mermaid
flowchart LR
    A[Fetch Leads from ERPNext] --> B[Build Classification Text]
    B --> C[Classify Product]
    B --> D[Classify Sector]
    B --> E[Calculate Priority Score]
    A --> F[Detect Duplicate Leads]
    A --> G[Detect Stale Leads]
    C --> H[Assign Application Engineer]
    D --> H
    E --> I[Generate Excel Reports]
    F --> I
    G --> I
    H --> I
    I --> J[Update ERPNext Comments]
```

## Folder Structure

```text
Enquiry_Automation/
├── analyzer.py
├── config.py
├── erp_client.py
├── main.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── LICENSE
├── reports/
├── screenshots/
└── tests/
    ├── test_api.py
    ├── test_duplicates.py
    ├── test_priority.py
    ├── test_product.py
    ├── test_sector.py
    └── test_stale.py
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Enquiry_Automation
```

### 2. Create and activate a virtual environment

On Windows:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

This project uses a local `.env` file for ERPNext credentials. Your real secrets stay on your machine and are not meant to be committed.

Copy the example environment file and create your own local version:

```bash
copy .env.example .env
```

Then edit the file and set:

```env
ERP_BASE_URL=https://your-erpnext-instance
ERP_API_KEY=your_api_key
ERP_API_SECRET=your_api_secret
```

Important:
- Keep your `.env` file local and private
- Do not share or commit it to GitHub
- If you later deploy this project in CI or GitHub Actions, use GitHub Secrets instead of storing credentials in the repository

## Usage

Run the automation workflow:

```bash
python main.py
```

This will:

- fetch leads from ERPNext
- generate qualification reports
- create duplicate and stale lead reports
- write Excel files to the project directory
- add comments to ERPNext records

## Testing

The project includes unit tests for the main business logic modules.

Run the test scripts directly:

```bash
python tests/test_product.py
python tests/test_sector.py
python tests/test_priority.py
python tests/test_duplicates.py
python tests/test_stale.py
```

## Example Output Files

The script generates Excel files such as:

- lead_qualification_report.xlsx
- duplicate_leads.xlsx
- stale_leads.xlsx

These files are created in the project root and can be reviewed manually after each run.

## Screenshots

Placeholder section for showcasing the project visually:

- Add a screenshot of the generated Excel report
- Add a screenshot of ERPNext comment updates
- Add a screenshot of the terminal workflow

Suggested location:

```text
screenshots/
```

## Future Enhancements

Potential improvements for the next phase of the project:

- Add a web dashboard for report monitoring
- Introduce machine learning-based classification
- Add email notifications for high-priority leads
- Support pagination and bulk processing for large lead datasets
- Add a GUI or Streamlit-based interface
- Improve exception handling and logging

## Contributing

Contributions are welcome. If you would like to improve this project:

1. Fork the repository
2. Create a new feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Author Note

This repository is structured to be professional, recruiter-friendly, and easy to understand for hiring managers and technical reviewers.
