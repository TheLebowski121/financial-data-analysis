# Financial Data Acquisition & Analysis

**Python | SEC EDGAR | XBRL | Yahoo Finance | Pandas | Excel | Financial Modeling**

A Python-based financial research and data analytics project focused on acquiring, cleaning, standardizing, and analyzing real-world financial data from publicly traded companies.

The project combines SEC financial statement extraction, market data analysis, and comparable-company research to develop a reusable foundation for financial modeling, company valuation, and investment research.

## Project Overview

Financial analysis requires reliable historical data. However, collecting and organizing information from SEC filings, financial statements, and market data providers can be time-consuming.

This project explores how Python can automate these processes while maintaining the accuracy and flexibility required for fundamental financial analysis.

Originally developed as a way to practice Python, Pandas, and financial calculations, the project has evolved into a broader effort to build an independent financial data acquisition and analysis platform.

**The long-term objective is to integrate fundamental financial data, market analytics, and valuation methodologies into a unified financial research system.**

## Core Project Components

### 1. SEC Financial Data Acquisition

**Files:** `sec_filings.py`, `sec_data.py`

This is the primary area of active development.

The SEC data pipeline retrieves historical financial information directly from the Securities and Exchange Commission's publicly available EDGAR datasets.

Current capabilities include:

- Retrieving SEC company information and financial reporting data.
- Identifying companies through ticker symbols and CIK identifiers.
- Extracting standardized financial information using XBRL taxonomy tags.
- Filtering annual reporting periods.
- Processing historical financial observations.
- Identifying and organizing core income statement metrics.
- Preparing financial information for Excel-based analysis.

The initial implementation focuses on Amazon (AMZN), with the objective of extending the system to additional publicly traded companies.

### 2. Market Data & Financial Analytics

**File:** `main.py`

This module represents the project's original development and experimentation with financial data analysis using Python and Yahoo Finance.

It currently uses Apple (AAPL) as a case study.

Existing functionality includes:

- Historical stock price retrieval.
- Daily and average stock return calculations.
- Price-to-earnings ratio retrieval.
- Dividend and stock split analysis.
- Major and institutional shareholder information.
- Income statement, balance sheet, and cash flow retrieval.
- Revenue growth calculations.
- Net profit margin and free cash flow margin analysis.

The script currently uses predefined company and date inputs.

**Future development:** Transform this experimental script into a reusable market analytics module supporting dynamic company selection, risk metrics, benchmark comparisons, and financial visualization.

### 3. Comparable Company Research & Analysis

**Files:** `comps_research.py`, `comps_analysis.py`

These modules support the project's exploration of comparable-company research and financial benchmarking.

Their purpose is to develop a framework for analyzing companies relative to industry peers using financial performance and valuation metrics.

Planned improvements include:

- Peer company identification.
- Financial performance comparisons.
- Trading multiple calculations.
- Enterprise value and equity value analysis.
- Historical valuation benchmarking.
- Integration with SEC financial statement data.

These modules remain under development and are not yet presented as a complete automated valuation system.

### 4. Excel Financial Statement Export

**File:** `excel_export.py`

The Excel component is intended to transform processed financial data into structured workbooks suitable for financial modeling and investment analysis.

The project includes an Amazon financial statement template and generated historical financial statement files.

The longer-term goal is to produce standardized, multi-year financial statements that analysts can use directly in valuation models.

## Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core application development |
| SEC EDGAR API | Public company filings and financial information |
| XBRL | Structured financial reporting data |
| Yahoo Finance / yfinance | Historical market data and financial information |
| Pandas | Data manipulation, cleaning, and calculations |
| Requests | HTTP communication with APIs |
| OpenPyXL | Excel workbook creation and manipulation |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control and project documentation |
| VS Code | Development environment |

## Project Structure

```text
Python-finance-data-acquisition/
│
├── main.py                 # Yahoo Finance analysis and experimentation
├── sec_filings.py          # SEC API communication and company identification
├── sec_data.py             # SEC XBRL financial data processing
├── excel_export.py         # Financial statement Excel export
├── comps_research.py       # Comparable-company research
├── comps_analysis.py       # Comparable-company analysis
│
├── templates/
│   └── NYSE_Amazon_Template.xlsx
│
├── output/
│   ├── AMZN_Financial_Statements.xlsx
│   └── sAMZN_Financial_Statements.xlsx
│
├── .env.example            # Example environment configuration
├── .gitignore              # Excluded files and sensitive information
├── requirements.txt        # Python dependencies
├── RUN_GUIDE.md            # Instructions for running the project
└── README.md               # Project documentation
```

The local `.env` file and `.venv` directory are excluded from this simplified structure.

## SEC Financial Data Pipeline

The financial data pipeline follows five main stages.

**1. Company Identification**

Identify a company using its ticker symbol and retrieve the corresponding SEC Central Index Key (CIK).

**2. Data Acquisition**

Retrieve financial information through the SEC's publicly accessible Company Facts API.

**3. XBRL Extraction**

Identify financial statement values using standardized XBRL reporting tags.

**4. Data Cleaning & Standardization**

Filter observations by reporting periods, evaluate fiscal-year information, and organize historical records into consistent datasets.

**5. Excel Export**

Prepare and export financial information into Excel workbooks for further financial analysis.

## Example: Amazon Historical Financial Data

Amazon (NASDAQ: AMZN) serves as the initial test company for the SEC financial data pipeline.

The following figures were successfully retrieved for fiscal year 2021:

| Financial Metric | FY 2021 |
|---|---:|
| Revenue | $469.822 billion |
| Operating Expenses | $444.943 billion |
| Operating Income | $24.879 billion |
| Net Income | $33.364 billion |

These results demonstrate the project's initial ability to extract and organize historical financial information from SEC datasets.

## Getting Started

### Prerequisites

- Python 3.10 or newer (recommended)
- Internet connection
- Access to public SEC EDGAR data

### Installation

Clone the repository:

```bash
git clone <REPOSITORY_URL>
cd Python-finance-data-acquisition
```

Create a Python virtual environment:

```powershell
py -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install project dependencies:

```powershell
pip install -r requirements.txt
```

### SEC API Configuration

The SEC financial data pipeline requires appropriate request identification.

Use `.env.example` as a reference for configuring your local `.env` file.

Never commit `.env` or sensitive configuration information to GitHub.

### Running the SEC Financial Data Pipeline

```powershell
python sec_data.py
```

### Running the Yahoo Finance Analysis

```powershell
python main.py
```

The current Yahoo Finance script analyzes Apple using predefined ticker and date values.

For more detailed startup instructions, see `RUN_GUIDE.md`.

## Development Roadmap

### Phase 1 — Financial Data Foundations

- [x] Establish Python-based financial data analysis.
- [x] Retrieve market data using Yahoo Finance.
- [x] Calculate basic stock returns and financial ratios.
- [x] Connect to SEC EDGAR APIs.
- [x] Implement ticker-to-CIK identification.
- [x] Extract historical financial data using XBRL.
- [x] Implement initial annual financial reporting filters.
- [x] Develop initial Excel export functionality.

### Phase 2 — Financial Statement Development

- [ ] Expand income statement line-item coverage.
- [ ] Implement comprehensive balance sheet extraction.
- [ ] Implement cash flow statement extraction.
- [ ] Improve cross-company XBRL tag mapping.
- [ ] Validate financial statement relationships.
- [ ] Standardize historical financial statement exports.

### Phase 3 — Market Analytics

- [ ] Refactor `main.py` into reusable functions.
- [ ] Implement dynamic ticker and date selection.
- [ ] Calculate volatility and risk-adjusted returns.
- [ ] Introduce Sharpe ratio, beta, and maximum drawdown.
- [ ] Compare securities against market benchmarks.
- [ ] Generate interactive financial visualizations.

### Phase 4 — Valuation & Investment Research

- [ ] Expand comparable-company research.
- [ ] Calculate valuation multiples such as EV/EBITDA, EV/Revenue, and P/E.
- [ ] Integrate market data with SEC financial statements.
- [ ] Develop comparable-company valuation outputs.
- [ ] Build discounted cash flow modeling capabilities.
- [ ] Automate financial ratio and valuation benchmarking.

### Phase 5 — Integrated Financial Research Platform

- [ ] Integrate financial statements, market analytics, and valuation modules.
- [ ] Support historical multi-company comparisons.
- [ ] Explore international financial reporting data sources.
- [ ] Develop an interactive financial research interface.
- [ ] Improve automated validation, testing, and documentation.

## Long-Term Vision

The ultimate objective is to develop a financial research platform that combines three complementary capabilities:

**Fundamental Data:** Historical financial statements and SEC reporting information.

**Market Analytics:** Security prices, investment returns, risk measures, and market-based valuation inputs.

**Investment Valuation:** Comparable-company analysis, discounted cash flow modeling, and financial benchmarking.

Together, these components would provide a reusable analytical foundation for equity research, investment banking, private equity, and other investment-related applications.

## Data Sources & Limitations

The project uses publicly available SEC EDGAR datasets and financial information retrieved through Yahoo Finance.

Financial reporting classifications, XBRL tags, reporting periods, and data availability can vary across companies.

Extracted financial information should be validated against original regulatory filings before use in professional financial analysis.

This project is independently developed for educational, analytical, and research purposes and is not affiliated with or endorsed by the SEC or Yahoo Finance.

## Author

**Jorge Aguilar**  
Finance & International Business | Financial Data Analytics | Python Development  
GitHub: [TheLebowski121](https://github.com/TheLebowski121)

---

*Building the connection between financial analysis and software engineering through real-world financial data, automation, and investment research.*
