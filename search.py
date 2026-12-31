#!/usr/bin/env python3
import argparse, json, shutil, subprocess, sys, webbrowser
from pathlib import Path
from simplejustwatchapi import search

FREE_TYPES = {"ADS", "FREE"}
SITES = json.loads((Path(__file__).parent / "sites.json").read_text())
ALIASES = {
    "plex": "Plex", "tubi": "Tubi", "pluto tv": "Pluto TV",
    "the roku channel": "The Roku Channel", "roku channel": "The Roku Channel",
    "youtube": "YouTube Free Movies & TV", "fandango at home": "Fandango at Home (Free)",
    "xumo play": "Xumo Play", "sling tv freestream": "Sling Freestream",
    "popcornflix": "Popcornflix", "filmzie": "Filmzie", "fawesome": "Fawesome",
    "filmrise": "FilmRise", "runtime": "Runtime", "mometu": "Mometu",
    "reveel": "Reveel", "retrocrush": "RetroCrush", "crunchyroll": "Crunchyroll",
    "the cw": "The CW", "pbs": "PBS", "distrotv": "DistroTV",
    "samsung tv plus": "Samsung TV Plus (Web)", "abc": "ABC (Unlocked Episodes)",
    "nbc": "NBC (Free Episodes)", "cbs": "CBS (Free Episodes)", "fox": "FOX (Free Episodes)",
    "rakuten viki": "Rakuten Viki", "viki": "Rakuten Viki", "asiancrush": "AsianCrush",
    "kocowa": "KOCOWA+ (Free Tier)", "vix": "ViX", "kanopy": "Kanopy", "hoopla": "Hoopla",
    "shout! tv": "Shout! TV", "midnight pulp": "Midnight Pulp",
}

def main():
    p = argparse.ArgumentParser(description="Search free legal streaming offers for a title")
    p.add_argument("title", nargs="+")
    p.add_argument("--country", default="US")
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--all-offers", action="store_true", help="show paid offers too")
    p.add_argument("--year", type=int, help="only show this release year")
    p.add_argument("--direct-sites", action="store_true", help="list FreeVault sites JustWatch does not index")
    p.add_argument("--open", action="store_true", help="open the first free offer in 1DM browser on Android")
    p.add_argument("--browser-package", default="idm.internet.download.manager.plus", help="Android package for --open")
    a = p.parse_args()
    title = " ".join(a.title)
    results = search(title, country=a.country, language="en", count=a.count)
    if not results:
        print(f"No JustWatch results for {title}")
        return 1
    first_free_url = None
    for e in results:
        if a.year and e.release_year != a.year:
            continue
        print(f"\n{e.title} ({e.release_year})")
        shown = 0
        for o in e.offers:
            free = o.monetization_type in FREE_TYPES
            site = ALIASES.get(o.package.name.lower())
            if not a.all_offers and not free:
                continue
            mark = "FREE" if free else o.monetization_type
            vault = " [FreeVault]" if site else ""
            print(f"  {mark} {o.package.name}{vault}\n    {o.url}")
            if free and first_free_url is None:
                first_free_url = o.url
            shown += 1
        if not shown:
            print("  No free offers found")
    if a.open:
        if first_free_url:
            am = shutil.which("am")
            opened = False
            if am:
                r = subprocess.run([am, "start", "-a", "android.intent.action.VIEW", "-d", first_free_url, "-p", a.browser_package], check=False, capture_output=True, text=True)
                opened = r.returncode == 0 and "Error" not in (r.stdout + r.stderr)
            if not opened:
                opener = shutil.which("termux-open-url")
                if opener:
                    subprocess.run([opener, first_free_url], check=False)
                else:
                    webbrowser.open(first_free_url)
            print(f"\nOpened: {first_free_url}")
        else:
            print("\nNothing to open: no free offer found")
    if not a.direct_sites:
        return 0
    print("\nFreeVault sites not indexed by JustWatch still need direct site search:")
    for s in SITES:
        if s["name"] not in ALIASES.values():
            print(f"  {s['name']}: {s['url']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
