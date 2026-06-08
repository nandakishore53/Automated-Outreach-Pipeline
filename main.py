from services.ocean import get_similar_companies
from services.prospeo import get_decision_makers
from services.email_finder import get_verified_email
from services.brevo import send_email


def get_company_domain():
    return input("Enter company domain: ")


def main():

    print("\n=== Automated Outreach Pipeline ===\n")

    domain = get_company_domain()

    print(f"\nFinding similar companies for {domain}...\n")

    companies = get_similar_companies(domain)
    print("\n=== SIMILAR COMPANIES FOUND ===")

    for company in companies:
      print(company)

    all_contacts = []
    seen_emails = set()

    for company in companies:

        print(f"\nProcessing: {company}")

        try:
            contacts = get_decision_makers(company)
        except Exception as e:
            print(f"Error processing {company}: {e}")
            continue

        for contact in contacts[:3]:

            email = get_verified_email(
                contact["linkedin"]
            )

            contact["email"] = email

            if email not in seen_emails:
                seen_emails.add(email)
                all_contacts.append(contact)
            else:
                continue

            print(
                f"{contact['name']} | "
                f"{contact['title']} | "
                f"{contact['email']}"
            )

    print(f"\nTotal Contacts Found: {len(all_contacts)}")

    print("\n=== CONTACT SUMMARY ===")

    for contact in all_contacts:
        print(
            f"{contact['name']} | "
            f"{contact['title']} | "
            f"{contact['email']}"
        )

    print("\n=== SAFETY CHECKPOINT ===")

    print(
        f"\nReady to send emails to "
        f"{len(all_contacts)} contacts."
    )

    choice = input(
        "\nProceed with email sending? (yes/no): "
    )

    if choice.lower() != "yes":
        print("\nEmail sending cancelled.")
        return

    print("\nSending Emails...\n")

    for contact in all_contacts:
        send_email( {
        "name": "Nanda Kishore",
        "email": "nandujuttuka@gmail.com"
    }
    )

    print("\nAll emails sent successfully.")


if __name__ == "__main__":
    main()