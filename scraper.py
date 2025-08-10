import requests
from bs4 import BeautifulSoup

# News website to scrape (You can change this URL)
url = "https://www.indiatimes.com"

# Headers to mimic a browser
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "accept-language":"en-GB,en-US;q=0.9,en;q=0.8"

}

try:
    # Fetch HTML contents
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract headlines from <h2> tags
    headlines = soup.find_all("h3")

    # Save to file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for idx, headline in enumerate(headlines, 1):
            text = headline.get_text(strip=True)
            if text:
                file.write(f"{idx}. {text}\n")

    print(" Headlines saved to headlines.txt")

except requests.exceptions.RequestException as e:
    print("Error: {e}")