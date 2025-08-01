from fetcher.scraper import fetch_case_details

case_type = "W.P.(C)"  # Use an actual available option from the dropdown
case_number = "12345"
filing_year = "2023"

data = fetch_case_details(case_type, case_number, filing_year)
print(data)