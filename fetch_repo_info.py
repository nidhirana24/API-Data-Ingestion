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

    #make the GET request
    response=requests.get(url,headers=headers)

    #handle errors
    if response.status_code !=200:
        print(f"Error fetching repo: {response.status_code}-{response.text}")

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
