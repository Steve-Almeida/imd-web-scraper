🎬 IMDB Top 250 Movies Scraper

This project is a simple Python-based web scraper that extracts the Top 250 movies from IMDB using the BeautifulSoup4 library.

It collects details such as:

✅ Movie Rank

✅ Title


The data is saved into a JSON file for easy access and analysis.

🚀 Features

Scrapes the IMDB Top 250 Movies list

Extracts rank and title.

Saves the results into a JSON file


⚠️ Note

Currently, due to a bug, the scraper is fetching only 25 movies instead of all 250.
The intended functionality is to fetch the complete Top 250 list.

🛠️ Technologies Used

Python 3

BeautifulSoup4 (for web scraping)

Requests (for sending HTTP requests)

JSON module (for saving data)

📂 Installation & Usage

Clone the repository:

git clone https://github.com/Steve-Almeida/imd-web-scraper.git
cd imdb-top250-scraper


Install required dependencies:

pip install beautifulsoup4 requests


Run the script:

python imdb_scraper.py



📸 Sample Output (JSON Preview)
Rank	Title	
1	The Shawshank Redemption	
2	The Godfather	
3	The Dark Knight	
💡 Future Improvements

Fix the bug to fetch all 250 movies

Add extra details (e.g., director, genre, runtime)

Export data in CSV and Excel formats

👨‍💻 Author

Developed by Steve Almeida ✨