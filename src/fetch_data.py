import requests

def fetch_github_repos(username, per_page=10):
    """Fetches public repositories for a given GitHub username."""
    url = f"https://api.github.com/users/{username}/repos"
    params = {"per_page": per_page}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()
