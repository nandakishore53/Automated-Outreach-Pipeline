import requests
from config import BREVO_API_KEY


def send_email(contact):

    url = "https://api.brevo.com/v3/smtp/email"

    headers = {
        "accept": "application/json",
        "api-key": BREVO_API_KEY,
        "content-type": "application/json"
    }

    payload = {
        "sender": {
            "name": "Nanda Kishore",
            "email": "nandujuttuka@gmail.com"
        },
        "to": [
            {
                "email": contact["email"],
                "name": contact["name"]
            }
        ],
        "subject": "Automated Outreach Demo",
        "htmlContent": f"""
        <html>
        <body>
            <h3>Hello {contact['name']}</h3>

            <p>
                This email was sent automatically
                through my outreach pipeline project.
            </p>

            <p>
                Regards,<br>
                Nanda Kishore
            </p>
        </body>
        </html>
        """
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print(
        f"{contact['email']} -> "
        f"{response.status_code}"
    )
    if response.status_code != 201:
        print(response.text)