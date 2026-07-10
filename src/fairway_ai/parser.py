"""
HTML parsers for Golf4Watch.
"""

from __future__ import annotations

import json
import re
from datetime import datetime

from bs4 import BeautifulSoup

from fairway_ai.models import RoundSummary, Shot


def parse_rounds(html: str) -> list[RoundSummary]:
    soup = BeautifulSoup(html, "html.parser")

    rounds = []

    for row in soup.select("table tbody tr"):

        cols = row.find_all("td")

        if len(cols) != 4:
            continue

        played = datetime.strptime(
            cols[0].get_text(strip=True),
            "%Y-%m-%d %H:%M:%S",
        )

        course = cols[1].get_text(strip=True)
        score = int(cols[2].get_text(strip=True))

        href = row.find("a")["href"]
        round_id = int(href.rstrip("/").split("/")[-1])

        rounds.append(
            RoundSummary(
                id=round_id,
                played_at=played,
                course=course,
                score=score,
            )
        )

    return rounds


def parse_shots(html: str) -> list[Shot]:
    """
    Parse the embedded JavaScript 'shots' array.
    """

    match = re.search(
        r"var\s+shots\s*=\s*(\[[\s\S]*?\]);",
        html,
    )

    if match is None:
        raise RuntimeError("Could not locate shots array.")

    shots_json = match.group(1)

    raw_shots = json.loads(shots_json)

    shots = []

    for shot in raw_shots:

        shots.append(
            Shot(
                id=int(shot["id"]),
                hole=int(shot["holeNum"]),
                club=shot["club"],
                distance=int(shot["distance"]),
                good=shot["good"] == "1",
                lat_start=float(shot["lat_start"]),
                lon_start=float(shot["lon_start"]),
                lat_end=float(shot["lat_end"]),
                lon_end=float(shot["lon_end"]),
            )
        )

    return shots