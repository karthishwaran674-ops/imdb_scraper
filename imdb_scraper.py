from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

from bs4 import BeautifulSoup
import pandas as pd
import time
import os


# -------------------------------
# Chrome Setup
# -------------------------------
chrome_options = Options()
# chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=chrome_options)

# -------------------------------
# IMDb URL
# -------------------------------
url = "https://www.imdb.com/chart/top/"

print("Opening IMDb Top 250 page...")
driver.get(url)

# -------------------------------
# Wait for page to load
# -------------------------------
try:
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "ul.ipc-metadata-list"))
    )
    print("Page loaded successfully!")
except Exception as e:
    print("Error loading page:", e)
    driver.quit()
    exit()

# -------------------------------
# Parse HTML
# -------------------------------
soup = BeautifulSoup(driver.page_source, "html.parser")

movies = []

# -------------------------------
# Find movie containers
# -------------------------------
movie_list = soup.find_all("li", class_="ipc-metadata-list-summary-item")

print(f"Found {len(movie_list)} movies")

# -------------------------------
# Extract movie details
# -------------------------------
for movie in movie_list:
    
        # Title
        title_tag = movie.find("h3")
        title = title_tag.text.strip() if title_tag else "N/A"

        # Year
        year = "N/A"

        all_text = movie.text

        import re

        match = re.search(r"(19|20)\d{2}", all_text)

        if match:
         year = match.group()
        # Rating
        rating_tag = movie.find("span", class_="ipc-rating-star--rating")
        rating = rating_tag.text.strip() if rating_tag else "N/A"
        # Movie Link
        link_tag = movie.find("a")
        movie_link = "https://www.imdb.com" + link_tag["href"] if link_tag else "N/A"

        # Save data
        movies.append({
            "Title": title,
            "Year": year,
            "IMDb Rating": rating,
            "Movie URL": movie_link
        })

        print(f"Scraped: {title}")

        
# -------------------------------
# Create DataFrame
# -------------------------------
df = pd.DataFrame(movies)

# -------------------------------
# Create output folder
# -------------------------------
os.makedirs("output", exist_ok=True)

# -------------------------------
# Save CSV
# -------------------------------
csv_file = "output/imdb_movies.csv"
df.to_csv(csv_file, index=False)

print("\nData saved successfully!")
print(f"CSV File: {csv_file}")

# -------------------------------
# Close Browser
# -------------------------------
driver.quit()
print("Browser closed.")
