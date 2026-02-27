# Weather journal

A personal weather journal built with Flask. Search any city to get the current weather and keep track of all your searches.

## Features
- Search current weather by city (OWM API)
- Stores search history in SQlite
- Delete individual entries
- Responsive UI with bootstrap

## Setup
bash
git clone https://github.com/nonop-on-github/weather-journal
cd weather-journal
pip install -r requirements.txt
cp .env.example .env
flask run

## Routes
| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home + search form |
| `/weather` | POST | Fetch weather & save to DB |
| `/history` | GET | View search history |
| `/history/delete/<id>` | POST | Delete an entry |
