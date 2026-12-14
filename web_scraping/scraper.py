import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://quotes.toscrape.com/"

# Get website data
response = requests.get(url)

# Check website connection
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    quotes_data = []

    # Extract quotes
    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:

        text = quote.find("span", class_="text").text

        author = quote.find("small", class_="author").text

        tags = quote.find_all("a", class_="tag")

        tag_names = [tag.text for tag in tags]

        quotes_data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tag_names)
        })

    # Create dataset
    df = pd.DataFrame(quotes_data)

    # Save as CSV
    df.to_csv("quotes_dataset.csv", index=False)

    print(df)
    print("Web Scraping Completed Successfully!")

else:
    print("Website connection failed!")