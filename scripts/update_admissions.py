#!/usr/bin/env python3
"""Read graduate admission dates, scores and quotas from Bogazici University's
admissions page and save them to _data/admissions.json, which the Positions
page displays.

Usage: python3 scripts/update_admissions.py [saved_page.html]

It stops with an error, and leaves the data file unchanged, if anything
expected is missing from the page. Uses only the Python standard library.
"""
import html
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

URL = "https://adaylar.bogazici.edu.tr/en-EN/Page/Admissions/Graduate/Mechanical_Engineering"
OUT = Path(__file__).resolve().parent.parent / "_data" / "admissions.json"

MONTH = ("(?:January|February|March|April|May|June|July|August|September"
         "|October|November|December)")
DATE = rf"\d{{1,2}} {MONTH} \d{{4}}"
# One or more days, e.g. "14 - 21 December 2026", "25, 28, 29 December 2026"
# or "28 December 2026 - 4 January 2027"
DATES = rf"\d{{1,2}}(?: {MONTH}(?: \d{{4}})?)?(?: ?[-–,&] ?\d{{1,2}}(?: {MONTH}(?: \d{{4}})?)?)* {MONTH} \d{{4}}|{DATE} ?[-–] ?{DATE}|{DATE}"


def page_text(source):
    source = re.sub(r"<!--.*?-->|<(script|style)\b.*?</\1>", "", source, flags=re.S | re.I)
    # Inline tags can split a single number, so remove them without a space.
    source = re.sub(r"</?(?:span|font|u|ins|strong|b|em|i|a)\b[^>]*>", "", source, flags=re.I)
    source = html.unescape(re.sub(r"<[^>]+>", " ", source))
    return re.sub(r"[\s​﻿]+", " ", source)


def find(pattern, text, what):
    match = re.search(pattern, text, flags=re.I)
    if not match:
        raise ValueError(f"Could not find {what}. Has the page layout changed?")
    return match.group(1).strip()


def check_dates(value, what):
    """Reject impossible dates such as 31 June."""
    tail = re.search(rf"({MONTH}) (\d{{4}})$", value)
    days = re.findall(r"\b\d{1,2}\b", value)
    if not tail or not days:
        raise ValueError(f"Unexpected date for {what}: {value}")
    datetime.strptime(f"{days[-1]} {tail.group(1)} {tail.group(2)}", "%d %B %Y")
    if any(not 1 <= int(day) <= 31 for day in days):
        raise ValueError(f"Unexpected date for {what}: {value}")
    return value


def read_dates(text):
    start = text.find("Application Period for")
    if start < 0:
        raise ValueError("Could not find the application period. Has the page layout changed?")
    text = text[start:start + 2000]

    def date(label, what):
        return check_dates(find(rf"{label}[^:]*: ?({DATES})", text, what), what)

    def date_time(label, what):
        value = find(rf"{label}: ?({DATE} \d{{1,2}}[.:]\d{{2}})", text, what)
        day, time = value.rsplit(" ", 1)
        return f"{check_dates(day, what)}, {time.replace('.', ':')}"

    return {
        "term": find(r"Application Period for (\d{4}/\d{4} \w+) Term", text, "the term"),
        "opens": date_time("Online Application System Opens", "the opening date"),
        "closes": date_time("Online Application System Closes", "the closing date"),
        "buept": date(r"English Proficiency Test \(BUEPT\)", "the BUEPT date"),
        "exams": date("Departmental Exams", "the exam dates"),
        "registration": date("Registration of Newly Admitted Graduate Students on Primary List",
                             "the registration date"),
    }


def read_program(text, name, degree):
    """degree is the start of a program entry, as a regular expression."""
    section = find(rf"\b{name} Program Webpage(.*?)(?:Program Webpage|$)", text, name)
    entry = find(rf"(?:^|\s){degree} ?Quota (.*?)(?:M\.S\. \(|Ph\.D\.|$)", section, f"{name} {degree}")
    if re.match(r"The program will not accept", entry, flags=re.I):
        return {"gpa": "–", "ales": "–", "gre": "–", "quota": "Not accepting"}
    what = f"{name} {degree}"
    result = {
        "gpa": re.sub(r"\s", "", find(r"GPA (\d\.\d{1,2} ?/ ?4\.00)", entry, f"{what} GPA")),
        "ales": find(r"ALES Quantitative: ?(\d{2,3})\b", entry, f"{what} ALES score"),
        "gre": find(r"GRE Quantitative score of (\d{3})\b", entry, f"{what} GRE score"),
        "quota": find(r"^(\d+)\b", entry, f"{what} quota"),
    }
    if not 50 <= int(result["ales"]) <= 100 or not 130 <= int(result["gre"]) <= 170:
        raise ValueError(f"Unexpected score for {what}: {result}")
    return result


def main():
    if len(sys.argv) > 1:
        source = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            source = response.read().decode("utf-8")
    text = page_text(source)

    msc, phd = r"M\.S\. \(With Thesis\)", r"Ph\.D\."
    data = {
        **read_dates(text),
        "cse_msc": read_program(text, "Computational Science and Engineering", msc),
        "me_msc": read_program(text, "Mechanical Engineering", msc),
        "me_phd": read_program(text, "Mechanical Engineering", phd),
    }
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(OUT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"ERROR: {error}")
