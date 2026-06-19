import requests


def extract_github_repositories():
    url = "https://api.github.com/search/repositories"

    params = {
        "q": "language:python",
        "sort": "stars",
        "order": "desc",
        "per_page": 100
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()
    return data["items"]