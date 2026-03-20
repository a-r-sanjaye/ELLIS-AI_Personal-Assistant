import webbrowser

def find_jobs(role, location="online"):
    """
    Simulates a job search by opening a search query on LinkedIn or Indeed.
    """
    
    query = f"{role} jobs in {location}"
    search_url = f"https://www.linkedin.com/jobs/search/?keywords={role.replace(' ', '%20')}&location={location.replace(' ', '%20')}"
    
    webbrowser.open(search_url)
    
    return f"Searching for {role} jobs in {location} on LinkedIn. Opening results in your browser..."

def get_job_categories():
    return [
        "Software Engineering",
        "Data Science",
        "Product Management",
        "Design",
        "Marketing",
        "Sales"
    ]
