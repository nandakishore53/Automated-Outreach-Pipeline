import requests
from config import OCEAN_API_KEY


def get_similar_companies(domain):

    url = "https://api.ocean.io/v3/search/companies"

    headers = {
        "x-api-token": OCEAN_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "size": 10,
        "companiesFilters": {
            "lookalikeDomains": [
                domain
            ]
        },
        "fields": [
            "domain",
            "name"
        ]
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        print("Ocean Status:", response.status_code)

        if response.status_code != 200:
            print(response.text)
            return []

        data = response.json()

        companies = []

        for item in data.get("companies", []):

            company = item.get("company", {})

            company_domain = company.get("domain")

            if company_domain:
                companies.append(company_domain)

        return companies

    except Exception as e:

        print("Ocean Error:", e)
        return []