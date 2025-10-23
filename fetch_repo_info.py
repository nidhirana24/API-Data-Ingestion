import os
import requests

def fetch_repo_info(owner,repo):
    #get token from environment variable
    token=os.getenv("GITHUB_TOKEN")
    if not token:
        raise EnvironmentError("GITHUB_TOKEN not set. Please set it as an environment variable")
    #construct the API URL
    url= f"https://api.github.com/repos/{owner}/{repo}"
    #setup headers for authentication
    headers={"Authorization":f"token {token}"}

    #make the GET request that handles connection error using try-except block
    try:
        response= requests.get(url,headers=headers)
    except requests.exceptions.ConnectionError:
        print("Connection error. Please check your internet connection.")
        return

    #handle http status codes
    if response.status_code==404:
        print(f"Repository '{owner}/{repo}' not found. Check the spelling or if it exists.")
        return
    elif response.status_code==403:
        print("Access forbidden or rate limit reached.")
        limit=response.headers.get("X-RateLimit-Limit","Unknown")
        remaining=response.headers.get("X-RateLimit-Remaining","Unknown")
        reset=response.headers.get("X-RateLimit-Reset","Unknown")
        print(f"Limit: {limit}, Remaining: {remaining}, Resets at: {reset}")
        return
    elif response.status_code !=200:
        print(f"Error fetching repo: {response.status_code}-{response.text}")
        return


    #Parse JSON data
    data=response.json()

    #extract key details 
    repo_name=data.get("full_name","N/A")
    description=data.get("description","No description")
    stars= data.get("stargazers_count",0)
    created_at=data.get("created_at","N/A")

    #Print results
    print("\n Repository Information:")
    print(f"Name:{repo_name}")
    print(f"Stars:{stars}")
    print(f"Description:{description}")
    print(f"Created_at:{created_at}")

if __name__=="__main__":
    owner=input("Enter the Github owner(e.g. google): ").strip()
    repo=input("Enter the repository name(e.g. docsy): ").strip()
    fetch_repo_info(owner,repo)
