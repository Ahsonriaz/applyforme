import requests

apollo_API_key = "7422sAgxU05dQcYpsWc4Vg"

def get_recruiter_info():
    url = "https://api.apollo.io/v1/mixed_people/search"

    headers = {
        "accept": "application/json",
        "Cache-Control": "no-cache",
        "Content-Type": "application/json",
        "x-api-key": apollo_API_key
    }

    payload = {
        "q_organization_names": ["Microsoft"],
        "q_titles": ["Recruiter", "Talent Acquisition"],
        "page": 1,
        "per_page": 5,
        "person_locations": ["Seattle, WA, United States"]
    }

    response = requests.post(url, headers=headers, json=payload)

    print(response.status_code)
    print(response.json())

def get_company_info(company_domains):

    url = "https://api.apollo.io/api/v1/organizations/bulk_enrich"

    headers = {
        "accept": "application/json",
        "Cache-Control": "no-cache",
        "Content-Type": "application/json",
        "x-api-key": "F7CLuH0Cb9yvbc46L3S04Q"
    }

    # The domains must be passed in the **JSON body**, not the URL
    payload = {
        "domains": company_domains
    }

    response = requests.post(url, headers=headers, json=payload)

    return response.json()


def get_domain_from_company(company_name):
    url = f"https://autocomplete.clearbit.com/v1/companies/suggest?query={company_name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        if data:
            return data
    return None

def get_from_dict(dictionary):
    # your original data

    # fields you want to keep
    fields = [
        'name','website_url', 'linkedin_url', 'twitter_url', 'primary_phone', 
        'phone', 'sanitized_phone', 'estimated_num_employees', 
        'city', 'state', 'country', 'postal_code'
    ]

    # extract only organizations
    organizations = dictionary['organizations']

    # create a new list with only the fields you want
    filtered_organizations = [
        {field: org.get(field, "") if org else "" for field in fields}
        for org in organizations
    ]
    # result
    return filtered_organizations


def get_company_details(company_names):

    print('GETTING COMPANY DETAILS...')

    domains = []

    print(company_names)


    for company in company_names:
        domain = get_domain_from_company(company)
        if domain:
            domains.append(domain[0]['domain'])
        else:
            domains.append('N/A')

    info = get_company_info(domains)

    return get_from_dict(info)

