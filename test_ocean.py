from services.ocean import get_similar_companies

companies = get_similar_companies("hubspot.com")

print("\nCompanies Found:\n")

for company in companies:
    print(company)

print(f"\nTotal Companies: {len(companies)}")