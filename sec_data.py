from excel_export import export_financial_statements
from sec_filings import get_sec_json
from datetime import date
import os
from dotenv import load_dotenv
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
load_dotenv()

def get_company_cik(ticker, contact_email):
    url = "https://www.sec.gov/files/company_tickers.json"
    company_tickers = get_sec_json(url, contact_email)
    ticker = ticker.strip().upper()
    for company in company_tickers.values():
        if company["ticker"].upper() == ticker:
            return company["cik_str"]

    raise ValueError(f"ticker '{ticker}' not found in SEC database.")

def get_company_facts(cik, contact_email):
    padded_cik = str(cik).zfill(10)
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{padded_cik}.json"
    return get_sec_json(url, contact_email)

def is_quarterly_record(record):
    start_date = date.fromisoformat(record["start"])
    end_date = date.fromisoformat(record["end"])
    duration_days = (end_date - start_date).days + 1
    return 80 <= duration_days <= 100

def is_annual_record(record):
    duration_days = (date.fromisoformat(record["end"]) - date.fromisoformat(record["start"])).days + 1
    return 350 <= duration_days <= 380

def get_annual_records(records, selected_years):
    records_by_year = {}
    for record in records:
        if record.get("form") == "10-K" and is_annual_record(record):
            year = record["end"][:4]
            if year in selected_years:
                if year not in records_by_year or record["filed"] > records_by_year[year]["filed"]:
                    records_by_year[year] = record
    return list(records_by_year.values())


if __name__ == "__main__":

    years_input = input("Enter reporting years (comma-separated, e.g., 2020,2021): ")
    selected_years = [year.strip() for year in years_input.split(",")]
    contact_email = os.environ["SEC_CONTACT_EMAIL"]

    cik = get_company_cik("AMZN", contact_email)

    submissions_url = f"https://data.sec.gov/submissions/CIK{str(cik).zfill(10)}.json"
    submissions = get_sec_json(submissions_url, contact_email)

    recent = submissions["filings"]["recent"]
    annual_filings = [
        (date, accn) for form, date, accn in zip(recent["form"], recent["reportDate"], recent["accessionNumber"])
        if form == "10-K" and date[:4] in selected_years
    ]
    print("Matching 10-K filings:", annual_filings)
    print("Older filing history:", submissions["filings"]["files"])

    archive_name = submissions["filings"]["files"][0]["name"]
    archive_url = f"https://data.sec.gov/submissions/{archive_name}"
    older_filings = get_sec_json(archive_url, contact_email)


    older_annual_filings = [
        (date, accn) for form, date, accn in zip(older_filings["form"], older_filings["reportDate"], older_filings["accessionNumber"])
        if form == "10-K" and date[:4] in selected_years
    ]
    print("Older annual filings:", older_annual_filings)

    filing_accession = annual_filings[0][1]
    accession_clean = filing_accession.replace("-", "")
    filing_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession_clean}/index.json"
    print("2020 filing index:", filing_url)


    filing_index = get_sec_json(filing_url, contact_email)
    print("Filing documents:", [item["name"] for item in filing_index["directory"]["item"]])

    summary_url = filing_url.replace("index.json", "FilingSummary.xml")
    print("Filing summary URL:", summary_url)

    import requests
    response = requests.get(summary_url, headers={"User-Agent": contact_email}, timeout=30)
    response.raise_for_status()
    summary_root = ET.fromstring(response.content)
    print("Filing summary root:", summary_root.tag)

    for report in summary_root.findall(".//Report"):
        report_name = report.findtext("ShortName", "")
        if "revenue" in report_name.lower() or "income" in report_name.lower():
            print("Relevant report:", report_name, "| File:", report.findtext("HtmlFileName"))


    for report in summary_root.findall(".//Report"):
        if report.findtext("ShortName", "").startswith("Consolidated Statements"):
            print("Primary statement:", report.findtext("ShortName"), "| File:", report.findtext("HtmlFileName"))



    revenue_url = filing_url.replace("index.json", "R3.htm")
    revenue_response = requests.get(revenue_url, headers={"User-Agent": contact_email}, timeout=30)
    revenue_response.raise_for_status()
    print("Revenue report downloaded:", revenue_response.status_code, "Bytes:", len(revenue_response.content))



    revenue_soup = BeautifulSoup(revenue_response.content, "html.parser")
    sales_by_category = {}  # NEW


    filing_years = []
    for header_row in revenue_soup.find_all("tr"):
        header_text = header_row.get_text(" | ", strip=True)
        if "Dec. 31," in header_text:
            filing_years = [part.strip()[-4:] for part in header_text.split("|") if "Dec. 31," in part]
            print("Filing years:", filing_years)
            break


    for row in revenue_soup.find_all("tr"):

        row_text = row.get_text(" | ", strip=True)
        if row_text in ("Net product sales", "Net service sales"):
            print("Sales category found:", row_text)
            next_row = row.find_next("tr")
            print("Sales values:", next_row.get_text(" | ", strip=True))
            cells = next_row.find_all(["td", "th"])
            values = [cell.get_text(" ", strip=True) for cell in cells[1:]]
            values = [int(value.replace("$", "").replace(",", "").replace(" ", "")) for value in values]

            years = filing_years
            if len(years) != len(values):
                raise ValueError(f"Year/value mismatch: {years} vs {values}")
            sales_by_category[row_text] = dict(zip(years, [value * 1_000_000 for value in values]))
            print("Sales by year:", row_text, sales_by_category[row_text])






    print("Recent filing forms:", submissions["filings"]["recent"]["form"][:10])

    facts = get_company_facts(cik, contact_email)
    gaap_facts = facts["facts"]["us-gaap"]

    revenue_records = facts["facts"]["us-gaap"]["RevenueFromContractWithCustomerExcludingAssessedTax"]["units"]["USD"]
    operating_expense_records = gaap_facts["CostsAndExpenses"]["units"]["USD"]
    product_sales_records = gaap_facts["SalesRevenueGoodsNet"]["units"]["USD"]
    annual_product_sales_records = get_annual_records(product_sales_records, selected_years)
    print("Total product sales records:", len(product_sales_records))
    print("Recent product sales records:", product_sales_records[-3:])
    print("product_sales:",  [(r["end"], r["val"]) for r in annual_product_sales_records])
    print("Annual product sales count:", len(annual_product_sales_records))

    print("10-K product sales records:", sum(r.get("form") == "10-K" for r in product_sales_records))
    print("Product sales reporting years:", sorted(set(r["end"][:4] for r in product_sales_records)))

    print("2018 annual candidates:", [
    (r["start"], r["end"], r["val"], r["form"])
    for r in product_sales_records
    if r.get("form") == "10-K" and r["end"].startswith("2018")
])



    cost_of_revenue_records = gaap_facts["CostOfGoodsAndServicesSold"]["units"]["USD"]
    annual_cost_of_revenue_records = get_annual_records(cost_of_revenue_records, selected_years)
    print("cost_of_revenue:",  [(r["end"], r["val"]) for r in annual_cost_of_revenue_records])


    annual_operating_expense_records = get_annual_records(operating_expense_records, selected_years)

    operating_income_records = facts["facts"]["us-gaap"]["OperatingIncomeLoss"]["units"]["USD"]

    annual_operating_income_records = get_annual_records(operating_income_records, selected_years)

    net_income_records = facts["facts"]["us-gaap"]["NetIncomeLoss"]["units"]["USD"]
    annual_net_income_records = get_annual_records(net_income_records, selected_years)

    quarterly_revenue_records =[]
    quarters_seen = set()

    for record in revenue_records:
        frame = record.get("frame")
        quarterly_key = (record["start"], record["end"])

        if is_quarterly_record(record) and record["end"][:4] in selected_years and quarterly_key not in quarters_seen:
            quarters_seen.add(quarterly_key)
            quarterly_revenue_records.append(record)

    annual_revenue_records = get_annual_records(revenue_records, selected_years)

    annual_financial_data = {}
    annual_financial_data["Revenue"] = annual_revenue_records
    annual_financial_data["Cost of Goods Sold"] = annual_cost_of_revenue_records
    annual_financial_data["Operating Expenses"] = annual_operating_expense_records
    annual_financial_data["Operating Income"] = annual_operating_income_records
    annual_financial_data["Net Income"] = annual_net_income_records
    financial_data_by_year = {}
    for metric, records in annual_financial_data.items():
        for record in records:
            year = record["end"][:4]
            if year not in financial_data_by_year:
                financial_data_by_year[year] = {}
            financial_data_by_year[year][metric] = record["val"]

    for year, metrics in sorted(financial_data_by_year.items()):
        print(f"\nFinancial Statement - {year}")
        for metric, value in metrics.items():
            formatted_value = f"(${abs(value):,.0f})" if value < 0 else f"${value:,.0f}"
            print(f"{metric}: {formatted_value}")



    for year, financials in financial_data_by_year.items():
        financials["Net Product Sales"] = sales_by_category.get("Net product sales", {}).get(year)
        financials["Net Service Sales"] = sales_by_category.get("Net service sales", {}).get(year)
        print(f"{year} sales: Product={financials['Net Product Sales']}, Service={financials['Net Service Sales']}")

    print("Financial data by year:", financial_data_by_year)

    export_financial_statements(
        annual_data=financial_data_by_year,
        template_path="templates/NYSF_Amazon_Template.xlsx",
        output_path="output/AMZN_Financial_Statements.xlsx",
    )
