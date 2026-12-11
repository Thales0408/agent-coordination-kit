#!/usr/bin/env python3
"""Agent Coordination Kit (lite): check before an AI agent acts.

Usage:
    python3 check.py AGENT TYPE BUSINESS TARGET [--dir FOLDER]

Reads two CSV files in FOLDER (default: current folder):
    owners.csv  business,activity,owner
    claims.csv  ts_utc,agent,type,business,target,action,note

Exit codes an agent can obey:
    0  act: you own this activity and nobody else has claimed the target
    1  conflict: another agent already claimed this target
    2  not the owner: hand your work to the owner instead of acting

This lite version only checks. It never writes, sends or publishes anything.
Claims here never expire. The full Agent Claims Board adds expiring
reservations, renewals, safe concurrent writes and tests.
"""
import argparse
import csv
import re
import sys
from pathlib import Path


def norm_target(target: str) -> str:
    """The same target written different ways must collide."""
    t = target.strip().lower()
    t = re.sub(r"^[a-z][a-z0-9+.-]*://", "", t)
    t = re.sub(r"^www\.", "", t)
    t = t.split("#", 1)[0].split("?", 1)[0]
    t = t.rstrip("/")
    return re.sub(r"\s+", " ", t)


def norm(value: str) -> str:
    return value.strip().lower()


def read_rows(path: Path):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Check before an AI agent acts.")
    p.add_argument("agent")
    p.add_argument("type", help="activity, e.g. contact, publish, product")
    p.add_argument("business")
    p.add_argument("target", help="URL, e-mail or name of what you will act on")
    p.add_argument("--dir", default=".", help="folder with owners.csv and claims.csv")
    a = p.parse_args(argv)
    folder = Path(a.dir)
    agent, ctype, business = norm(a.agent), norm(a.type), norm(a.business)
    target = norm_target(a.target)

    owner = None
    for row in read_rows(folder / "owners.csv"):
        if norm(row.get("business", "")) == business and norm(row.get("activity", "")) == ctype:
            owner = norm(row.get("owner", ""))
    if owner and owner != agent:
        print(f"NOT OWNER: {ctype} for {business} belongs to {owner}. Hand your work to them.")
        return 2

    for row in read_rows(folder / "claims.csv"):
        same = (norm(row.get("type", "")) == ctype
                and norm(row.get("business", "")) == business
                and norm_target(row.get("target", "")) == target)
        if same and norm(row.get("agent", "")) != agent:
            print(f"CONFLICT: {row.get('agent')} claimed {target} on {row.get('ts_utc')}.")
            return 1

    print(f"ACT: {agent} may do {ctype} on {target} for {business}. "
          "Append your claim to claims.csv before you act.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
