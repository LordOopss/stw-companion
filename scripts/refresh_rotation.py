"""Fetch and validate the public SlurpDB STW mission board; write static fallback.
No account credentials or third-party API key required.
"""
from __future__ import annotations
import datetime as dt
import json
import pathlib
import subprocess
import re

API = "https://slurpdb.com/api/v1/stw/missions?lang=en"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "rotation.json"

def reward(r):
    kind = str(r.get("itemType", ""))
    icon = (r.get("assets") or {}).get("icon") or ""
    if not re.fullmatch(r"https://slurpdb\.com/media/[a-zA-Z0-9_./%\-]+", icon):
        icon = ""
    return dict(name=str(r.get("name") or kind or "Unknown Reward"),
                quantity=r.get("quantity", 0), kind=kind.split(":")[0],
                rarity=str(r.get("visualRarity") or "").lower(),
                icon=icon, pack=kind.startswith("CardPack:"))

def normalize(payload, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    d = payload["data"]
    if d.get("status") != "ok" or d.get("stale"):
        raise ValueError("Upstream status is not current")
    expires = dt.datetime.fromisoformat(d["nextRefresh"].replace("Z", "+00:00"))
    if expires <= now or d["date"] != now.date().isoformat():
        raise ValueError("Upstream UTC rotation is expired or not today's")
    missions = []
    for z in d["zones"]:
        for m in z.get("missions", []):
            missions.append(dict(id=str(m.get("id") or (str(z["zone"])+"-"+str(m["tileIndex"]))),
                                 region=str(z["zone"]), power=int(m.get("power") or 0),
                                 mission=str(m.get("missionType") or m.get("missionTypeKey") or "Unknown Mission"),
                                 biome=str(m.get("zoneGeo") or m.get("zoneGeoKey") or ""),
                                 group=bool(m.get("is4Player")), alert=bool(m.get("hasAlerts")), mini=bool(m.get("hasMiniBoss")),
                                 rewards=[reward(x) for x in m.get("rewards", [])],
                                 alerts=[reward(x) for x in m.get("alertRewards", [])],
                                 modifiers=[str(x.get("name") or x.get("itemType") or "") for x in m.get("modifiers", [])]))
    if len(missions) < 10 or len({x["id"] for x in missions}) != len(missions):
        raise ValueError("Missing or duplicate mission rows")
    return dict(date=d["date"], expires=d["nextRefresh"], fetched=now.isoformat(), stale=False,
                missions=missions)

def main():
    result = subprocess.run(["curl", "--fail", "--silent", "--show-error", "--location", "--compressed", "--max-time", "30", API], check=True, capture_output=True)
    payload = json.loads(result.stdout)
    board = normalize(payload)
    temp = OUT.with_suffix(".tmp")
    temp.write_text(json.dumps(board, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    temp.replace(OUT)
    print(f"Prepared {len(board['missions'])} missions for {board['date']} UTC, expires {board['expires']}.")

if __name__ == "__main__":
    main()
