def get_contacts(domain):

    return [
        {
            "name": f"CEO of {domain}",
            "title": "CEO",
            "linkedin": f"https://linkedin.com/in/{domain}-ceo"
        },
        {
            "name": f"CTO of {domain}",
            "title": "CTO",
            "linkedin": f"https://linkedin.com/in/{domain}-cto"
        }
    ]