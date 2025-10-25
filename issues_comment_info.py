import os
import requests
import time

def fetch_issues_with_comments(owner, repo):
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
        time.sleep(0.2)

    # After pagination
    print(f"\nTotal issues fetched: {len(all_issues)}\n")
    
    #Fetch comments for each issue
    issues_with_comments=[]
    for issue in all_issues:
        issue_data={"number":issue.get("number"),"title":issue.get("title"),"state":issue.get("state"),"comments_url":issue.get("comments_url"),
        "comments": [] } #nested list of comments

        #skip issues with zero comments to save API calls
        if issue.get("comments",0)==0:
            issues_with_comments.append(issue_data)
            continue
    
        comments_url=issue_data["comments_url"] #fetched dictionary key"comments__url" value to make a comment url for endpoint API call

        if comments_url:
            try:
                comments_response=requests.get(comments_url,headers=headers)
                if comments_response.status_code==200:
                    comments=comments_response.json()
                    for comment in comments:
                        comment_author=comment.get("user",{}).get("login","unknown")
                        comment_body=comment.get("body","").strip()
                        issue_data["comments"].append({"author":comment_author,"body":comment_body})
                else:
                    print(f"Failed to fetch comments for issue #{issue_data['number']} ({comments_response.status_code})")
            except requests.exceptions.ConnectionError:
                print(f"Error fetching comments for {issue_data['number']} issue. Check your internet connection.")
        issues_with_comments.append(issue_data)

    #Save structured data to a JSON file 
    import json

    with open(f"{repo}_issues_data.json","w",encoding="utf-8") as f:
        json.dump(issues_with_comments,f,indent=2,ensure_ascii=False)

    print(f"\n Data exported to {repo}_issues_data.json")

    #Print summary
    print("\n Final Data summary:\n")
    for issue in issues_with_comments:
        print(f"Issue # {issue['number']}: {issue['title']}")
        print(f"State: {issue['state']}")
        print(f"Comments ({len(issue['comments'])}):")
        for comment in issue['comments']:
            print(f"     - {comment['author']}:{comment['body'][:80]}") #print first 80 characters
        print("-"*50) #for divider

if __name__ == "__main__":
    owner = input("Enter the GitHub owner (e.g., google): ").strip()
    repo = input("Enter the repository name (e.g., docsy): ").strip()
    fetch_issues_with_comments(owner, repo)


