# Weather Journal

A personal weather journal built with Flask. Search any city to get the current weather and keep track of all your past searches.

## Features
- Search current weather by city (OpenWeatherMap API)
- Stores search history in SQLite
- Delete individual entries
- Responsive UI with Bootstrap 5

## Setup
```bash
git clone https://github.com/nonop-on-github/weather-journal
cd weather-journal
pip install -r requirements.txt
cp .env.example .env  # fill in your API key
flask run
```

## Routes
| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home + search form |
| `/weather` | POST | Fetch weather & save to DB |
| `/history` | GET | View search history |
| `/history/delete/<id>` | POST | Delete an entry |
