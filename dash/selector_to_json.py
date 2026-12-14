"""Page data for the "Strategy selector" section of the Forward Trade Ledger dashboard (read-only; changes no trade and no rule set).

It runs the selector (dash/selector.py, same folder) on the paper trader's real results and writes three small JSON files for the page:
  selector_headline.json  one row: the headline averages (all rule sets, the selector's walk-forward picks, the random control), the self-grade verdict, retirement count, dates
  selector_board.json     one row per scored rule set (twins grouped): tier, days, trades, average day, score, vs the random control, status (chosen / retired / scored)
  selector_track.json     one row per graded day: what the selector would have chosen from earlier days only, and how that did against the average rule set
Usage: python3 selector_to_json.py <paper_dir (paper-data:paper)> <out_dir> [as_of YYYY-MM-DD]
All numbers are the average result per trade, in % of the option premium paid, on the paper trader's real Schwab bid / ask results.
"""
import json
import os
import sys
import tempfile

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selector as S  # noqa: E402


def num(v):
    return None if v is None or (isinstance(v, float) and v != v) else float(v)


def build(paper_dir, out_dir, as_of=None):
    os.makedirs(out_dir, exist_ok=True)
    tmp = tempfile.mkdtemp()                                   # selector writes its own files here; the real retired.json in paper_dir is only read
    if os.path.exists(os.path.join(paper_dir, "retired.json")):
        open(os.path.join(tmp, "retired.json"), "w").write(open(os.path.join(paper_dir, "retired.json")).read())
    sel = S.run(paper_dir, tmp, as_of)
    t = S.load(paper_dir)
    if as_of:
        t = t[t.day <= as_of]
    board = pd.read_csv(os.path.join(tmp, "selector_board.csv")) if os.path.getsize(os.path.join(tmp, "selector_board.csv")) > 5 else pd.DataFrame()
    track = pd.read_csv(os.path.join(tmp, "selector_track.csv")) if os.path.getsize(os.path.join(tmp, "selector_track.csv")) > 5 else pd.DataFrame(columns=["day", "chosen", "chosen_avg", "field_avg", "diff"])
    controls = t[t.rs == "RC"]
    others = t[~t.rs.isin(S.CONTROLS)]
    g = sel["self_grade"]
    chosen = sel["chosen"]
    in_sample = None
    if chosen:
        D, N = S.tables(t)
        in_sample = float(np.nanmean([D[c].mean() for c in chosen if c in D.columns]))
    head = dict(
        as_of=sel["as_of"], valid_for=sel["valid_for"], version=sel["version"], days_of_data=sel["days_of_data"], strategies_scored=sel["strategies_scored"],
        all_trades=int(len(others)), all_avg_trade=num(round(others.ret_pct.mean(), 3)) if len(others) else None,
        all_win_pct=num(round((others.ret_pct > 0).mean() * 100, 1)) if len(others) else None,
        control_trades=int(len(controls)), control_days=int(controls.day.nunique()), control_avg_trade=num(round(controls.ret_pct.mean(), 3)) if len(controls) else None,
        graded_days=int(g["graded_days"]), graded_needed=S.GRADE_MIN_DAYS,
        selector_graded_avg=num(round(track.chosen_avg.mean(), 3)) if len(track) else None, field_graded_avg=num(round(track.field_avg.mean(), 3)) if len(track) else None,
        selector_diff=g["mean_diff"], selector_t=g["t"], verdict=g["verdict"],
        chosen=", ".join(chosen), proven=", ".join(sel["proven"]), provisional=", ".join(sel["provisional"]), chosen_in_sample_avg=num(round(in_sample, 3)) if in_sample is not None else None,
        retired_count=len(sel["retired"]), retired=", ".join(sorted(sel["retired"])), note=sel["note"],
    )
    rows = []
    ret = sel["retired"]
    for r in board.itertuples():
        status = "chosen" if r.rule_set in chosen else "retired" if r.rule_set in ret else "scored"
        rows.append(dict(rule_set=r.rule_set, twins=", ".join(m for m in str(r.members).split(",") if m != r.rule_set), status=status, tier=r.tier if r.tier != "NONE" else "",
                         days=int(r.days), trades=int(r.trades), avg_day_ret=num(r.avg_day_ret), score=num(r.score), diff_vs_control=num(r.diff_vs_control), control_days=int(r.control_days),
                         retire_flag=bool(r.retire), why=r.why))
    rows.sort(key=lambda x: (x["status"] != "chosen", -(x["score"] if x["score"] is not None else -1e9), x["rule_set"]))
    json.dump([head], open(os.path.join(out_dir, "selector_headline.json"), "w"), indent=1)
    json.dump(rows, open(os.path.join(out_dir, "selector_board.json"), "w"), indent=1)
    json.dump([dict(day=r.day, chosen=r.chosen, chosen_avg=num(r.chosen_avg), field_avg=num(r.field_avg), diff=num(r.diff)) for r in track.itertuples()],
              open(os.path.join(out_dir, "selector_track.json"), "w"), indent=1)
    return head, rows, track


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    h, rows, tr = build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print(f"selector page data: {len(rows)} rule sets scored, {len(tr)} graded days | chosen for {h['valid_for']}: {h['chosen'] or 'none'} | all rule sets {h['all_avg_trade']}%/trade ({h['all_trades']} trades)"
          f" | random control {h['control_avg_trade']}%/trade ({h['control_trades']} trades) | {h['verdict']}")
