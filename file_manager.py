import os

reports_dir = "reports"
os.makedirs(reports_dir, exist_ok = True)

def save_report(job_id: str, content: str):
    """
    Saves the research content to a markdown file.
    """

    filename = f"{reports_dir}/report_{job_id}.md"

    with open(filename, "w", encoding = "utf-8") as f:
        f.write(content)

    print(f"Report saved successfully: {filename}")
    return filename

def read_report(job_id: str):
    """
    Reads a report back (we will use this in Day 7 for the API).
    """
    filename = f"{reports_dir}/report_{job_id}.md"
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    return None