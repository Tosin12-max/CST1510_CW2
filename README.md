# COVID-19 Country Explorer

A Streamlit app for browsing, searching and editing COVID-19 statistics by country. It has a login system, a dashboard with filters, and an optional AI assistant that answers questions about the data.

**Data:** https://disease.sh/v3/covid-19/countries (loaded from the API, about 230 countries)

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

Then open the Home page and **register** a new account, and log in.

The Ask AI page is optional. To use it, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app (login, data, dashboard, manage, AI) |
| `app_model/` | the code: database, users, records, login state, AI |
| `tests/` | automatic tests |

## Tests

```
python -m pytest -v
```

## GenAI use

I used Claude to review my repository and plan my video. I wrote my code and can explain it. also help with the user class and its tests i can expplain all my code.