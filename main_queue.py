from fastapi import FastAPI, Query, BackgroundTasks
from fastapi.responses import JSONResponse
import uvicorn
import threading
import uuid
import time
from get_jobs import return_job_details_to_nodejs

# Create a lock to prevent concurrent scraping
selenium_lock = threading.Lock()

# In-memory storage for results
scraping_results = {}

app = FastAPI()

# Function to handle scraping in the background
def scrape_jobs_background(job_title, location, date_posted, employment_type, employer_type, work_setting, jobs_limit, task_id):
    with selenium_lock:
        try:
            # This is where the actual scraping happens
            result = return_job_details_to_nodejs(
                job_title=job_title,
                location=location,
                date_posted=date_posted,
                employment_type=employment_type,
                employer_type=employer_type,
                work_setting=work_setting,
                jobs_limit=jobs_limit
            )
            # Store the result in the dictionary
            scraping_results[task_id] = result
        except Exception as e:
            print(f"Error while scraping: {e}")
            scraping_results[task_id] = {"error": str(e)}

# Endpoint to accept job requests
@app.post("/jobs")
def get_jobs(
    background_tasks: BackgroundTasks,  # This allows background tasks to be added
    job_title: str = "None",
    location: str = "USA",
    date_posted: str = "None",
    employment_type: str = "None",
    employer_type: str = "None",
    work_setting: str = "None",
    jobs_limit: int = 5
):
    # Create a unique task ID
    task_id = str(uuid.uuid4())
    
    # Add the scraping task to the background
    background_tasks.add_task(scrape_jobs_background, job_title, location, date_posted, employment_type, employer_type, work_setting, jobs_limit, task_id)
    
    # Immediately return a response to the user with the task ID
    return JSONResponse(content={"message": "Job scraping has started in the background.", "task_id": task_id})

# Endpoint to retrieve the result of a job scraping task
@app.get("/jobs/result/{task_id}")
def get_job_result(task_id: str):
    # Check if the task ID is in the results
    result = scraping_results.get(task_id)
    
    if result is None:
        return JSONResponse(content={"message": "Job scraping is still in progress."}, status_code=202)
    
    return JSONResponse(content=result)

# Run FastAPI app when this script is executed directly
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
