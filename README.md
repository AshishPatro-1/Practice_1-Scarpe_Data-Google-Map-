## Google Maps scraper (Selenium)

This repo contains `Scrape_data(GM)/combination.py`, a Selenium script that opens Google Maps *place* URLs and prints:

- **title**
- **rating**
- **address**
- **review text** (best-effort; Google Maps markup changes frequently)

## Purpose

Automate collecting basic information for a list of Google Maps places without manually copying details from the browser. The script is meant to be a starting point that you can extend (save to CSV/JSON, scrape more fields, etc.).

## Requirements

- Python 3.10+ (recommended)
- Google Chrome installed

## Set up a virtual environment (`.venv`)

From the project root (the folder that contains `Scrape_data(GM)`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -U selenium
```

If PowerShell blocks activation, run once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Run

Recommended (does not require activation; always uses the venv interpreter):

```powershell
.\.venv\Scripts\python.exe -u "Scrape_data(GM)\combination.py"
```

Or, after activating `.venv`:

```powershell
python -u "Scrape_data(GM)\combination.py"
```

## How it works (high level)

For each URL in the `urls` list, the script:

- Opens the page in Chrome (headless by default).
- Waits for the left-side place details panel to load.
- Extracts:
  - **title** from the tab title (`browser.title`)
  - **rating** from a node whose `aria-label` contains `"stars"`
  - **address** from `button[data-item-id="address"]`
  - **reviews** by attempting to open the reviews UI and then reading visible review text nodes

The results are printed to the console.

## Notes / troubleshooting

- **`ModuleNotFoundError: No module named 'selenium'`**: you’re not using the venv Python. Use `.\.venv\Scripts\python.exe ...` or activate `.venv` first.
- **Reviews show as `(not found)`**: Google Maps can render reviews differently (and sometimes differently in headless). If needed, run with a visible browser by removing:
  - `options.add_argument("--headless=new")`

