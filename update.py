"""Fetch Premier League matches from football-data.org and rebuild data.json."""
import json, os, sys, urllib.request

# Same order as TEAMS in index.html
CLUBS = ["Manchester United", "Arsenal", "Manchester City", "Brighton", "Liverpool", "Leeds",
         "Brentford", "Aston Villa", "Newcastle", "Hull", "Chelsea", "Bournemouth", "Tottenham",
         "Nottingham", "Everton", "Coventry", "Sunderland", "Fulham", "Crystal Palace", "Ipswich"]
URL = "https://api.football-data.org/v4/competitions/PL/matches?season=2026"


def club(name):
    found = [i for i, key in enumerate(CLUBS) if key in name]
    if len(found) != 1:
        sys.exit(f"Unknown club: {name}")
    return found[0]


def build(matches):
    if len(matches) != 380:
        sys.exit(f"Expected 380 matches, got {len(matches)}; data.json left unchanged")
    teams = [[0, 0, 0, 0, 0, 0, ""] for _ in CLUBS]  # W, D, L, goal diff, scored, conceded, last 5
    mu, rest, played, last, points = [], [], [], "", 0
    for m in sorted(matches, key=lambda m: m["utcDate"]):
        h, a = club(m["homeTeam"]["name"]), club(m["awayTeam"]["name"])
        day = m["utcDate"][:10]
        if m["status"] not in ("FINISHED", "AWARDED"):
            rest.append([h, a, day])
            continue
        hg, ag = m["score"]["fullTime"]["home"], m["score"]["fullTime"]["away"]
        played.append([h, a, hg, ag, day, m["matchday"]])
        for team, scored, conceded in ((h, hg, ag), (a, ag, hg)):
            diff = scored - conceded
            result = 0 if diff > 0 else 1 if diff == 0 else 2
            row = teams[team]
            row[result] += 1
            row[3] += diff
            row[4] += scored
            row[5] += conceded
            row[6] = (row[6] + "WDL"[result])[-5:]
            if team == 0:
                points += 3 if diff > 0 else 1 if diff == 0 else 0
                mu.append(points)
        last = max(last, day)
    return {"asOf": last, "teams": teams, "mu": mu, "matches": rest, "played": played}


if __name__ == "__main__":
    token = os.environ.get("FOOTBALL_DATA_TOKEN")
    if not token:
        sys.exit("Secret FOOTBALL_DATA_TOKEN is not set")
    request = urllib.request.Request(URL, headers={"X-Auth-Token": token})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = build(json.load(response)["matches"])
    with open("data.json", "w") as out:
        json.dump(data, out, separators=(",", ":"))
    print("Results up to", data["asOf"], "| United points:", data["mu"][-1])
