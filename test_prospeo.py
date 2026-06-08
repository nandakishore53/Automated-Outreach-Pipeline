from services.prospeo import get_decision_makers

print("Testing Prospeo...\n")

contacts = get_decision_makers("google.com")

print("\n===== FINAL CONTACTS =====")

for contact in contacts[:5]:
    print(contact)

print(f"\nTotal Contacts: {len(contacts)}")