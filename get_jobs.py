import os
import sys
from get_job_id import run_dice
from get_job_desc import get_descs
from company_info import get_company_details
import pandas as pd
from datetime import datetime
import json

def structure_json(first_dict, company_lookup):
# Create the combined output
    combined_jobs = []

    for i in range(len(first_dict['title'])):
        job_title = first_dict['title'][i] if i < len(first_dict['title']) else ""
        company_name = first_dict['company'][i] if i < len(first_dict['company']) else ""
        location = first_dict['location'][i] if i < len(first_dict['location']) else ""
        job_id = first_dict['job_id'][i] if i < len(first_dict['job_id']) else ""
        job_details = first_dict['job details'][i] if i < len(first_dict['job details']) else ""
        job_desc = first_dict['job_description'][i] if i < len(first_dict['job_description']) else ""
        
        # Parse location
        location_parts = location.split(',')
        city = location_parts[0].strip() if len(location_parts) > 0 else ""
        state = location_parts[1].strip() if len(location_parts) > 1 else ""
        country = location_parts[2].strip() if len(location_parts) > 2 else ""
        
        # Get salary from job details if available
        salary = ""
        if "USD" in job_details:
            salary_part = job_details.split("USD")[1].split("|")[0].strip()
            salary = f"USD {salary_part}"
        
        # Find company info
        company_info = company_lookup.get(company_name, {})
        
        # Create job object according to schema
        job = {
            "tenant_id": "",
            "ceipal_encrypted_id": "",
            "isDeleted": False,
            "deletedAt": None,
            "number_of_openings": "",
            "id": "",
            "type": "Full Time" if "Full Time" in job_details else "",
            "contact_information": {
                "name": "",
                "designation": "",
                "email": "",
                "phone": company_info.get('phone')
            },
            "contract_to_higher": "",
            "desc": job_desc,
            "rate": "",
            "company_information": {
                "company_name": company_name,
                "loc_city": company_info.get('city', city),
                "loc_state": company_info.get('state', state),
                "linkedin": company_info.get('linkedin_url')
            },
            "skills_imploded": "",
            "skills": [],
            "source": "dice",
            "added_by": "",
            "status": "open",
            "immediate_attention": "",
            "title": job_title,
            "source_website": f"https://www.dice.com/job-detail/{job_id}",
            "job_location": location,
            "job_country": company_info.get('country', country),
            "zipcode": company_info.get('postal_code', ""),
            "priority": "",
            "tax_term": "",
            "job_rate_tax_term": "",
            "user": "",
            "job_rate": "",
            "salary": salary,
            "is_remote": "Yes" if "On Site" not in job_details else "No",
            "jobId": job_id,
            "numberOfYears": "",
            "vendor": "",
            "diceSearch": job_id,
            "joobleSearch": "",
            "hasUnsavedCandidates": False,
            "totalUnsavedCandidates": 0,
            "dateUnsavedCadidatesUpdated": None,
            "assessmentId": "",
            "assignTo": [],
            "isLinkedinPipeline": False,
            "createdAt": datetime.now().isoformat(),
            "updatedAt": datetime.now().isoformat()
        }
        
        combined_jobs.append(job)

    # Output as JSON
    output = json.dumps(combined_jobs, indent=2)
    return output

def return_job_details_to_nodejs(job_title, location = "USA", date_posted = 'Last 7 Days',
                                 employment_type = 'None', employer_type = 'None',
                                 work_setting = 'None', jobs_limit = 30, easy_apply = "False"):

    # Define Filters
    '''
    options filters
    ** FOR NO FILTER SET PARAMETER = 'None' **
    ** DEFAULT IS NO FILTERS ** 
    date_posted: ONE, THREE, SEVEN
    employment_type: Full-time, Part-time, Contract, Third Party
    employer_type: Direct Hire, Recruiter, Other
    work_settings: On-Site, Remote, Hybrid 
    '''

    # date_posted = 'None'
    output = None

    # job_title = 'Data' 
    # location = 'USA'

    # returns a dictionary with keys {title, location, company, job_id}
    # structure of dict: 
    # my_dict = {
    # "title": [],
    # "company": [],
    # "location": [],
    # "job_id": [],
    # }
    try:
        job_dict_det = dict()

        print(f"Jobs Limit is: {jobs_limit}")

        jobs_per_page = 20
        result = (jobs_limit + jobs_per_page - 1) // jobs_per_page

        print(f"NUMBER OF PAGES PARSED ARE: {result}")

        # Step 2: Loop and merge results
        for i in range(result):  # Suppose your function runs 5 times
            result = run_dice(job_title = job_title,page=i+1, location = location, 
                    date_posted = date_posted, easy_apply= easy_apply)
            for key, value in result.items():
                job_dict_det.setdefault(key, []).extend(value)
    except:

        print('could not get jobs')
    
    print("FETCHED JOB IDS \n\n\n################################################3\n\n\n")
    job_dict_det = {key: value[:jobs_limit] for key, value in job_dict_det.items()}

    print(F"Here are the jobs we will apply for \n\n {job_dict_det['title']} \n\n###########################\n\n")



    # print(f"Number of rows: {len(next(iter(job_dict_det.values())))}")

    # try:
    #     companies = job_dict_det['company']
    #     company_details = get_company_details(companies)

    #     company_lookup = {company['name']: company for company in company_details}
    # except:
    #     print('could not fetch companies')
    
    
    # job_dict_descs = {
    #     'job_description': [],
    #     'job details' : [],
    #     'date posted': [],
    # }

    # counter = 1
    # try:
    #     for id in job_dict_det['job_id']:
    #         desc, details, posted_when = get_descs(id)
    #         job_dict_descs['job_description'].append(desc)
    #         job_dict_descs['job details'].append(details)
    #         job_dict_descs['date posted'].append(posted_when)
    #         print(id)
    #         print('Job Number: ', counter)
    #         counter += 1
    # except:
    #     print('could not get job descriptions')


    # STRUCTURE OF MASTER LIST
    '''
    dict{title, company, location, job_id, job_description, job_details}
    '''
    # try:
    #     master_dict = {**job_dict_det, **job_dict_descs}

        
    #     output = structure_json(master_dict, company_lookup)
    # except:
    #     print('no jobs could be fetched')

    return job_dict_det

# sample: return_job_details_to_nodejs('Data Engineer')

# print(return_job_details_to_nodejs('Data', location= "USA", date_posted= "ONE", jobs_limit= 3))


