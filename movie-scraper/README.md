# 🎬 Movie Scraper

Scrapes the top 100 movies of all time from Empire Online (via Internet Archive) and saves them to a text file.

## How It Works
- Fetches the archived Empire Online "Best Movies" page using `requests`
- Parses movie titles with `BeautifulSoup`
- Outputs a numbered list to `movies.txt`

## Usage
```bash
python main.py
```

## Dependencies
- `requests`
- `beautifulsoup4`
