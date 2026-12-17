"""Build rule_revisions.json (one row per rule set: revisions, last change, history) from dash/rule_revisions_log.json
and a list of rule-set ids (one per line or a JSON list in a file, e.g. the ids in selector_board.json or rule_desc.json).
Usage: python3 rule_revisions_to_json.py <log.json> <ids_json> <out.json>   (ids_json: JSON list of strings, or list of objects with a rule_set field)"""
import json, sys
log = json.load(open(sys.argv[1])); ids = json.load(open(sys.argv[2]))
ids = [i["rule_set"] if isinstance(i, dict) else i for i in ids]
ctl = set(log.get("controls", [])); out = []
for rs in ids:
    since = log.get("created", {}).get(rs, "0000-00-00"); hist = []
    for c in log["changes"]:
        a = c["applies"]
        hit = a == "all" or (a == "all_but_controls" and rs not in ctl) or (isinstance(a, list) and rs in a)
        if hit and c["date"] >= since: hist.append(f'{c["date"][5:]}: {c["what"]}')
    out.append(dict(rule_set=rs, revisions=len(hist), last_change=hist[-1][:5] if hist else "", history=" | ".join(hist)))
json.dump(out, open(sys.argv[3], "w"))
print(len(out), "rule sets;", sum(1 for o in out if o["revisions"]), "with revisions")
