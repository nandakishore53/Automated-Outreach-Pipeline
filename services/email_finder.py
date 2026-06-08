def get_verified_email(linkedin_url):

    username = linkedin_url.split("/")[-1]

    email = f"{username}@company.com"

    return email