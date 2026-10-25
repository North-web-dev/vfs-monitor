"""Central target configuration.

Defines which VFS route the whole toolkit (login, monitors, booking executor)
operates on: country, destination mission, portal language, VAC centre and the
list of visa categories.

Default target is **Russia -> France** (``visa.vfsglobal.com/rus/ru/fra``).
Select another preset with the ``VFS_TARGET`` environment variable, e.g.
``VFS_TARGET=lva`` to restore the original Uzbekistan -> Latvia target.

Values marked ``CONFIRM`` must be verified against the live portal through
DevTools while logged in with a real account (the ``/master/center`` and
``/master/loadmastervalues`` endpoints sit behind Cloudflare and cannot be read
without a solved ``cf_clearance`` from a residential IP).
"""
from __future__ import annotations

import os

LIFT_API = "https://lift-api.vfsglobal.com"

PRESETS: dict[str, dict] = {
    # ---- Russia -> France (current target) --------------------------------
    "fra": {
        "COUNTRY": "rus",   # applicant country = where the visa centre is
        "MISSION": "fra",   # destination mission = France
        "LANG": "ru",       # portal language segment in the route
        # VAC centre code. VFS France in Russia operates several centres
        # (Moscow, Saint Petersburg, Ekaterinburg, ...). CONFIRM the exact
        # codes from the live ``/master/center/fra/rus`` response.
        "CENTER": "",
        # visaCategoryCode -> human label. CONFIRM from the live portal
        # (``/master/loadmastervalues`` / the category dropdown on the
        # "schedule appointment" page).
        "CATEGORIES": {},
        # A category that is (almost) always available, used as a liveness
        # control by the monitors. CONFIRM once categories are known.
        "CONTROL_CAT": "",
        # Turnstile sitekey embedded in the France login page. CONFIRM from
        # live DevTools (network tab, challenges.cloudflare.com request).
        "TURNSTILE_SITEKEY": "0x4AAAAAABhlz7Ei4byodYjs",
        # culture code used by the public /master/centerwithslots endpoint.
        "CULTURE": "ru-RU",
    },
    # ---- Uzbekistan -> Latvia (original project target) -------------------
    "lva": {
        "COUNTRY": "uzb",
        "MISSION": "lva",
        "LANG": "en",
        "CENTER": "TAS",
        "CATEGORIES": {
            "LNGSTUD": "Students UZB",
            "LSHMEDCL": "Work UZB/TKM",
            "LNGWORK": "Cargo drivers UZB/TKM",
            "LNGRSDTJK": "Work TJK",
            "LNGWORKTJK": "Cargo drivers TJK",
        },
        "CONTROL_CAT": "LNGSTUD",
        "TURNSTILE_SITEKEY": "0x4AAAAAABhlz7Ei4byodYjs",
        "CULTURE": "en-us",
    },
}

TARGET = os.getenv("VFS_TARGET", "fra")
if TARGET not in PRESETS:
    raise SystemExit(f"unknown VFS_TARGET={TARGET!r}; known: {', '.join(PRESETS)}")

_p = PRESETS[TARGET]

COUNTRY: str = _p["COUNTRY"]
MISSION: str = _p["MISSION"]
LANG: str = _p["LANG"]
CENTER: str = _p["CENTER"]
CATEGORIES: dict[str, str] = dict(_p["CATEGORIES"])
CONTROL_CAT: str = _p["CONTROL_CAT"]
TURNSTILE_SITEKEY: str = _p["TURNSTILE_SITEKEY"]
CULTURE: str = _p["CULTURE"]

# route segment used in the ``route`` header and the login page URL:
# ``<country>/<lang>/<mission>`` (e.g. ``rus/ru/fra`` or ``uzb/en/lva``).
ROUTE: str = f"{COUNTRY}/{LANG}/{MISSION}"
LOGIN_PAGE: str = f"https://visa.vfsglobal.com/{ROUTE}/login"
# ``accept-language`` header value derived from the portal language.
ACCEPT_LANGUAGE: str = f"{LANG},en-US;q=0.9,en;q=0.8"
# ``languageCode`` field sent in login / appointment request bodies.
LANGUAGE_CODE: str = f"{LANG}-{COUNTRY.upper()[:2]}" if LANG != "en" else "en-US"
