def get_email(linkedin_url):

    username = linkedin_url.split("/")[-1]

    return {
        "email": f"{username}@company.com"
    }