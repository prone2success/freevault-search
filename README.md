# FreeVault Search

Search a movie or series title across free legal streaming offers, using the FreeVault site list from https://moviesfree.apps.grok.bot

## Use

```bash
pip install -r requirements.txt
python3 search.py "The Matrix"
python3 search.py "Bridgerton" --country US
python3 search.py "The Matrix" --all-offers
python3 search.py "The Matrix" --year 1999 --open   # opens first free offer; in Termux uses termux-open-url, no link copying
```

Free offers are ADS and FREE monetization types from JustWatch. Sites in sites.json that JustWatch does not index are listed for direct search. Catalogs and regional availability change.

Unofficial JustWatch data through simple-justwatch-python-api. Not affiliated with JustWatch or FreeVault.
