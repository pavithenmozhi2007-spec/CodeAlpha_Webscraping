import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Website URL
url = "https://books.toscrape.com/"

# Store book details
books_data = []

print("Book Scraping Started...")

while url:

    # Get website data
    response = requests.get(url)

    # Read HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    for book in books:

        # Book title
        title = book.h3.a["title"]

        # Book price
        price = book.find("p", class_="price_color").text
        price = price.replace("£", "").replace("Â", "")

        # Book rating
        rating = book.find("p", class_="star-rating")["class"][1]

        # Availability
        availability = book.find(
            "p", class_="availability"
        ).text.strip()

        # Book URL
        book_link = book.h3.a["href"]
        book_url = urljoin(url, book_link)

        # Store details
        books_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Product_URL": book_url
        })

    print("Books collected:", len(books_data))

    # Next page
    next_page = soup.find("li", class_="next")

    if next_page:
        next_link = next_page.a["href"]
        url = urljoin(url, next_link)
    else:
        url = None

# Create CSV dataset
df = pd.DataFrame(books_data)

df.to_csv("books_dataset.csv", index=False)

print("\nScraping Completed Successfully!")
print("Total Books:", len(df))

print("\nFirst 5 Books:")
print(df.head())

print("\nCSV file created successfully!")