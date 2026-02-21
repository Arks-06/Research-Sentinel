from fastapi import FastAPI, BackgroundTasks, HTTPException
import time
import uuid
import database 
from research_agent import conduct_research
from file_manager import read_report

app = FastAPI()

def run_research_pipeline(job_id:str, topic:str):
    print(f"[{job_id}] STARTED: Research Pipiline is underway for {topic}")

    database.update_job_status(job_id, "RUNNING")
    
    try:
        report_path = conduct_research(topic, job_id)
        database.update_job_status(job_id, "COMPLETED", result = report_path)
        print(f"[{job_id}] COMPLETED: Report ready at {report_path}")
    except Exception as e:
        error_msg = f"Failed due to {str(e)}"
        database.update_job_status(job_id, "FAILED", result = error_msg)
        print(f"[{job_id}]ERROR: {error_msg}")


@app.post("/start-research")
async def start_res_task(topic:str, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())[:8]
    database.create_job(job_id, topic)
    background_tasks.add_task(run_research_pipeline, job_id, topic)

    return{
        "status": "Job started",
        "job_id": job_id, 
        "message": "Check your terminal logs!"
    }

@app.get("/status/{job_id}") 
def check_status(job_id:str):
    job = database.get_job(job_id)
    if not job: 
        raise HTTPException(status_code=404, detail="Job ID not found")
    return job

@app.get("/report/{job_id}")
def get_report(job_id:str):
    """
    Retrieves the generated markdown report for a completed job.
    """
    
    job = database.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code = 404, detail = "Job ID not found")
    
    if job['status'] != "COMPLETED":
        raise HTTPException(status_code=400, detail=f"Report not ready. Current status: {job['status']}")
    
    report_content = read_report(job_id)

    if not report_content:
        raise HTTPException(status_code=500, detail="Report file missing from server.")
        
    return {
        "job_id": job_id,
        "status": "COMPLETED",
        "content": report_content
    }