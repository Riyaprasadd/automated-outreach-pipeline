import csv

from ocean import get_similar_companies
from prospeo import get_contacts
from eazyreach import get_email
from brevo import send_email
from logger import log


print("\n==============================")
print(" AUTOMATED OUTREACH PIPELINE ")
print("==============================\n")

log("Pipeline Started")

domain = input("Enter company domain: ")

log(f"Input Domain: {domain}")

print("\nFinding similar companies...\n")

companies = get_similar_companies(domain)

log(f"Companies Found: {len(companies)}")

print("Companies Found:")

for company in companies:

    print("-", company)

all_contacts = []

print("\nFinding decision makers...\n")

for company in companies:

    try:

        contacts = get_contacts(company)

        all_contacts.extend(contacts)

        print(f"✓ Contacts found for {company}")

    except Exception as e:

        print(f"✗ Error processing {company}")

        log(f"Error processing {company}: {e}")

log(f"Contacts Found: {len(all_contacts)}")

print("\nDecision Makers:\n")

for contact in all_contacts:

    print(
        contact["name"],
        "|",
        contact["title"]
    )

all_leads = []

print("\nFinding work emails...\n")

for contact in all_contacts:

    try:

        email_data = get_email(
            contact["linkedin"]
        )

        all_leads.append({

            "name": contact["name"],

            "email": email_data["email"]

        })

    except Exception as e:

        print(
            f"Email lookup failed for {contact['name']}"
        )

        log(f"Email lookup failed: {e}")

seen = set()

unique_leads = []

for lead in all_leads:

    if lead["email"] not in seen:

        seen.add(lead["email"])

        unique_leads.append(lead)

all_leads = unique_leads

log(f"Emails Found: {len(all_leads)}")

with open(
    "leads.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["name", "email"]
    )

    writer.writeheader()

    writer.writerows(all_leads)

log("CSV Exported")

print("\nCSV Exported Successfully")

print("\n===== SUMMARY =====")

print(
    "Companies Found:",
    len(companies)
)

print(
    "Contacts Found:",
    len(all_contacts)
)

print(
    "Verified Emails:",
    len(all_leads)
)

choice = input(
    "\nSend Emails? (Y/N): "
)

if choice.upper() == "Y":

    print("\nSending Emails...\n")

    log("Email Sending Started")

    for lead in all_leads:

        send_email(

            lead["email"],

            lead["name"]

        )

        log(
            f"Email Sent To: {lead['email']}"
        )

    print("\nPipeline Completed Successfully!")

    log("Pipeline Completed Successfully")

else:

    print("\nOperation Cancelled.")

    log("Pipeline Cancelled")