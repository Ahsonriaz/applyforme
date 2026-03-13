from get_jobs import return_job_details_to_nodejs
from easy_apply_playwright import easily_apply
import json

def create_job_summary(result):
    """
    Create a summary dict from job application results
    
    Args:
        result: Can be a dict with 'title', 'company', 'location', 'job_id' keys
                or any job application result object
    
    Returns:
        dict: Summary with successful and failed counts
    """
    
    # If result is a dict with job lists
    if isinstance(result, dict) and 'job_id' in result:
        total_jobs = len(result['job_id'])
        
        # Count successful and failed (you'll need to update based on your actual response)
        # Assuming you have a status field or error field
        successful = 0
        failed = 0
        
        # Example: if you track success/failure per job
        if 'status' in result:
            successful = result['status'].count('success')
            failed = result['status'].count('failed')
        else:
            # If no status field, assume all were attempted
            successful = total_jobs
            failed = 0
        
        summary = {
            "total_jobs": total_jobs,
            "successful": successful,
            "failed": failed,
            "success_rate": f"{(successful/total_jobs*100):.1f}%" if total_jobs > 0 else "0%"
        }
        
        return summary
    
    # If result is a list of job results
    elif isinstance(result, list):
        total = len(result)
        successful = sum(1 for job in result if job.get('success') or job.get('status') == 'success')
        failed = total - successful
        
        summary = {
            "total_jobs": total,
            "successful": successful,
            "failed": failed,
            "success_rate": f"{(successful/total*100):.1f}%" if total > 0 else "0%"
        }
        
        return summary
    
    # If result is a string message
    elif isinstance(result, str):
        # Parse from string if needed
        return {
            "total_jobs": 0,
            "successful": 0,
            "failed": 0,
            "message": result
        }
    
    return {"error": "Unknown result format"}

def apply_jobs_dice(
        job_title,
        location,
        date_posted,
        employment_type,
        employer_type,
        work_setting,
        jobs_limit,
        easy_apply,
        EMAIL,
        PASSWORD
    ) :
    result1 = return_job_details_to_nodejs(
                job_title=job_title,
                location=location,
                date_posted=date_posted,
                employment_type=employment_type,
                employer_type=employer_type,
                work_setting=work_setting,
                jobs_limit=jobs_limit,
                easy_apply=easy_apply
    )


    job_ids = result1['job_id']

    result2 = easily_apply(
    EMAIL=EMAIL,
    PASSWORD=PASSWORD,
    job_ids=job_ids
    )

    print(f"Hi {EMAIL}, below are the results of the job applications: \n\n")
    print(create_job_summary(result2))

    return result2