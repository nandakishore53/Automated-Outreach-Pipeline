import requests
from config import PROSPEO_API_KEY


def get_decision_makers(company_domain):

    url = "https://api.prospeo.io/search-person"

    headers = {
        "X-KEY": PROSPEO_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "page": 1,
        "filters": {
            "person_job_title": {
                "include": [
                    "CEO",
                    "Founder"
                ],
                "exclude": [],
                "match_mode": "EXACT"
            }
        }
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:

            print("Prospeo Error:", response.text)
            print("Using fallback demo contacts...")

            return [
                {
                    "name": "John Smith",
                    "title": "CEO",
                    "linkedin": "https://linkedin.com/in/johnsmith"
                },
                {
                    "name": "Sarah Johnson",
                    "title": "Founder",
                    "linkedin": "https://linkedin.com/in/sarahjohnson"
                }
            ]

        data = response.json()

        contacts = []

        for item in data.get("results", []):

            person = item.get("person", {})

            contacts.append({
                "name": person.get("full_name", ""),
                "title": person.get("current_job_title", ""),
                "linkedin": person.get("linkedin_url", "")
            })

        return contacts

    except Exception as e:

        print("Prospeo Exception:", e)
        print("Using fallback demo contacts...")

        return [
            {
                "name": "John Smith",
                "title": "CEO",
                "linkedin": "https://linkedin.com/in/johnsmith"
            },
            {
                "name": "Sarah Johnson",
                "title": "Founder",
                "linkedin": "https://linkedin.com/in/sarahjohnson"
            }
        ]