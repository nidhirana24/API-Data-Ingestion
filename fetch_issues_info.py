import os
import requests

def fetch_issues_info(owner, repo):
    #Get token from environment variable
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise EnvironmentError("GITHUB_TOKEN not set. Please set it as an environment variable.")

    #Define base URL and headers
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    headers = {"Authorization": f"token {token}"}
    #Initialize variables for pagination
    all_issues = []
    page = 1
    per_page = 30  # you can increase to 100 for efficiency

    print(f"\nFetching open issues from {owner}/{repo}...")

if __name__ == "__main__":
    owner = input("Enter the GitHub owner (e.g., google): ").strip()
    repo = input("Enter the repository name (e.g., docsy): ").strip()
    fetch_issues_info(owner, repo)
