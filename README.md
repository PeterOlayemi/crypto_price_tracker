# Crypto Price Tracker

A small command-line cryptocurrency price tracker developed for quick lookups and demonstrations.  
Provides live price checks for one or more cryptocurrencies and outputs results to the console.

## Project overview
This script queries a public cryptocurrency price API and displays the latest prices for requested symbols (e.g., BTC, ETH). It is intended as a compact, easy-to-run example of making HTTP requests, parsing JSON, and presenting data on the command line.

## Features
- Fetches current crypto prices from a public API
- Displays prices and basic metadata in the console
- Minimal, single-file implementation for easy inspection and modification

## Files
- `crypto_tracker.py` — main script
- `LICENSE` — project license
- `README.md` — this file

## Requirements
- Python 3.7+
- Typical dependency: `requests` (or the HTTP client used by the script)

Install dependencies:

```bash
pip install requests
