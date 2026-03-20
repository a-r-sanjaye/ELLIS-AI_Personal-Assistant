import requests
from bs4 import BeautifulSoup
import webbrowser

def research_topic(query):

    search_url = f"https://www.google.com/search?q={query}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(search_url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    results = []

    for g in soup.select("div.g"):

        title = g.find("h3")
        link = g.find("a")

        if title and link:
            results.append({
                "title": title.text,
                "link": link["href"]
            })

        if len(results) >= 5:
            break

    return results


def open_result(link):

    webbrowser.open(link)

