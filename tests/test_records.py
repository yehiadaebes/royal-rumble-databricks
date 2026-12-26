"""Check the finished Excel file against well-known records.

Run `python local/run_notebooks.py` first, then `pytest`.
"""
from pathlib import Path

import pytest
from openpyxl import load_workbook

BOOK = Path(__file__).resolve().parents[1] / "output" / "royal_rumble_records.xlsx"


@pytest.fixture(scope="module")
def book():
    return load_workbook(BOOK, data_only=True)


def rows(book, tab):
    header, *data = [r for r in book[tab].iter_rows(min_row=3, values_only=True)]
    return [dict(zip(header, r)) for r in data]


def value(book, tab, wrestler, column):
    return next(r[column] for r in rows(book, tab) if r["Wrestler"] == wrestler)


def test_most_wins(book):
    assert value(book, "Wins", "Steve Austin", "Wins") == 3


def test_career_records(book):
    assert value(book, "Career eliminations", "Kane", "Eliminations") == 46
    assert value(book, "Appearances", "Kane", "Appearances") == 20
    assert rows(book, "Career time")[0]["Wrestler"] == "Chris Jericho"


def test_single_match_records(book):
    top = [r for r in rows(book, "Most elims in a match") if r["Rank"] == 1]
    assert {(r["Wrestler"], r["Eliminations"]) for r in top} == {("Brock Lesnar", 13), ("Braun Strowman", 13)}
    assert rows(book, "Longest times")[0]["Wrestler"] == "Daniel Bryan"


def test_two_winners_in_1994(book):
    winners = {r["Wrestler"] for r in rows(book, "All entrants") if r["Year"] == 1994 and r["Status"] == "winner"}
    assert winners == {"Bret Hart", "Lex Luger"}


def test_people_who_never_entered_are_not_counted(book):
    assert not [r for r in rows(book, "Shortest times") if r["Time"] in (0, None)]
