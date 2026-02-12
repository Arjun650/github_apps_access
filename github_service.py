import os
import requests
from dotenv import load_dotenv
from github_auth import get_installation_token
from pagination import paginate

load_dotenv()

ORG_NAME = os.getenv("GITHUB_ORG_NAME")


def get_headers():
    token = get_installation_token()
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }


def get_user_repositories():
    url = f"https://git.viasat.com/api/v3/orgs/{ORG_NAME}/repos"
    return paginate(url, get_headers())


def get_repo_collaborators(repo_name):
    # Use affiliation parameter to get collaborators with permissions
    url = f"https://git.viasat.com/api/v3/repos/{ORG_NAME}/{repo_name}/collaborators?affiliation=all"
    
    # Fetch directly to check the response structure
    results = []
    page = 1
    headers = get_headers()
    
    while True:
        paginated_url = f"{url}&per_page=100&page={page}"
        response = requests.get(paginated_url, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        
        if not data:
            break
        
        results.extend(data)
        page += 1
    
    return results

def get_repo_teams(repo_name):
    url = f"https://git.viasat.com/api/v3/repos/{ORG_NAME}/{repo_name}/teams"
    return paginate(url, get_headers())
