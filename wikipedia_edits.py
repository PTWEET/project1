import sys
import requests

API_URL = "https://en.wikipedia.org/w/api.php"


def getRecentChanges(articleName):
    params = {
        "action": "query",
        "format": "json",
        "prop": "revisions",
        "titles": articleName,
        "rvprop": "timestamp|user",
        "rvlimit": 30,
        "redirects": 1
    }

    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if "redirects" in data.get("query", {}):
        redirectedTitle = data["query"]["redirects"][0]["to"]
        print(f"Redirected to {redirectedTitle}")

    pages = data["query"]["pages"]

    page = next(iter(pages.values()))

    if "missing" in page:
        print("wikipedia page not found.")
        sys.exit(2)

    revisions = page.get("revisions", [])

    for revision in revisions:
        print(f"{revision['timestamp']} {revision['user']}")


def main():
    if len(sys.argv) < 2:
        print("please provide a wikipedia article name.")
        sys.exit(1)

    articleName = " ".join(sys.argv[1:])

    try:
        getRecentChanges(articleName)
        sys.exit(0)
    except requests.exceptions.RequestException:
        print("network error while contacting wikipedia.")
        sys.exit(3)


if __name__ == "__main__":
    main()