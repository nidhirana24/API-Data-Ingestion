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

    #Loop through all pages until empty
    while True:
        params = {"state": "open", "per_page": per_page, "page": page}
        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            print(f"Failed to fetch issues: {response.status_code} - {response.text}")
            break

        issues = response.json()
        if not issues:
            break  # exit loop when no issues left

        all_issues.extend(issues)
        print(f"Fetched page {page} with {len(issues)} issues.")
        page += 1
    # Parse and display key details
    print(f"\nTotal issues fetched: {len(all_issues)}\n")
    for issue in all_issues:
        title = issue.get("title", "N/A")
        number = issue.get("number", "N/A")
        state = issue.get("state", "N/A")
        comments_url = issue.get("comments_url", "N/A")

        print(f"Issue #{number}: {title}")
        print(f"  State: {state}")
        print(f"  Comments URL: {comments_url}\n")

if __name__ == "__main__":
    owner = input("Enter the GitHub owner (e.g., google): ").strip()
    repo = input("Enter the repository name (e.g., docsy): ").strip()
    fetch_issues_info(owner, repo)
