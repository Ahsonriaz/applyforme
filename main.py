
# PUT THIS AT THE VERY TOP OF YOUR main.py FILE (before other imports)
import sys
import logging

logging.getLogger("uvicorn").setLevel(logging.CRITICAL)
logging.getLogger("uvicorn.access").setLevel(logging.CRITICAL)
logging.getLogger("uvicorn.error").setLevel(logging.CRITICAL)

class FilteredOutput:
    """Filter out browser/selenium/tensorflow messages"""
    def __init__(self, stream):
        self.stream = stream
        self.filters = [
            "PHONE_REGISTRATION_ERROR",
            "Session info: chrome",
            "selenium.dev",
            "Stacktrace:",
            "GetHandleVerifier",
            "BaseThreadInitThunk",
            "RtlUserThreadStart",
            "(No symbol)",
            "NoSuchElementException",
            "registration_request.cc",
            "google_apis",
            "DevTools listening on",
            "TensorFlow Lite",
            "XNNPACK delegate"
        ]
    
    def write(self, text):
        if not any(f in text for f in self.filters):
            self.stream.write(text)
            self.stream.flush()
    
    def flush(self):
        self.stream.flush()
    
    def isatty(self):
        return self.stream.isatty()
    
    def fileno(self):
        return self.stream.fileno()

# Filter both stdout and stderr
sys.stderr = FilteredOutput(sys.stderr)
sys.stdout = FilteredOutput(sys.stdout)


from fastapi import FastAPI, Form
from get_jobs import return_job_details_to_nodejs
from easy_apply_playwright import easily_apply
from combined import apply_jobs_dice
from fastapi.responses import JSONResponse
from typing import List
import uvicorn
from pydantic import BaseModel

import logging

app = FastAPI()

class JobRequest(BaseModel):
    job_title: str = "None"
    location: str = "USA"
    date_posted: str = "None"
    employment_type: str = "None"
    employer_type: str = "None"
    work_setting: str = "None"
    jobs_limit: int = 30
    easy_apply: str = "False"

@app.post("/jobs")
def get_jobs(request: JobRequest):
    try:
        result = return_job_details_to_nodejs(
            job_title=request.job_title,
            location=request.location,
            date_posted=request.date_posted,
            employment_type=request.employment_type,
            employer_type=request.employer_type,
            work_setting=request.work_setting,
            jobs_limit=request.jobs_limit,
            easy_apply=request.easy_apply
        )
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
class EasyApplyRequest(BaseModel):
    username: str
    password: str
    job_ids: List[str]

@app.post("/easy_apply")
def apply_jobs(request: EasyApplyRequest):  # Changed function name to avoid duplicate
    try:
        result = easily_apply(
            EMAIL=request.username,
            PASSWORD=request.password,
            job_ids=request.job_ids
        )
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
class CombinedRequest(BaseModel):
    job_title: str = "None"
    location: str = "USA"
    date_posted: str = "None"
    employment_type: str = "None"
    employer_type: str = "None"
    work_setting: str = "None"
    jobs_limit: int = 30
    easy_apply: str = "False"
    username: str
    password: str

@app.post("/get_and_apply")
def get_and_apply_jobs(request: CombinedRequest):  # Changed function name to avoid duplicate
    try:
        result = apply_jobs_dice(
            job_title=request.job_title,
            location=request.location,
            date_posted=request.date_posted,
            employment_type=request.employment_type,
            employer_type=request.employer_type,
            work_setting=request.work_setting,
            jobs_limit=request.jobs_limit,
            easy_apply=request.easy_apply,
            EMAIL=request.username,
            PASSWORD=request.password
        )
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)