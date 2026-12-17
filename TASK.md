# Demo task (seeded), for the walkthrough recording

This repository ships with two defects in `shipboard/dashboard.py`, put
there on purpose and named here:

1. `summarize()` counts blocked items as done; the blocked counter stays 0.
2. `filter_items()` ignores the status argument; the filter chips do nothing.

The failing suite is the definition of done. `tests/test_dashboard.py` is
not edited during the fix (hash gate below); `data/items.json` is not
edited either.

## Verified baseline (2026-12-17)

```
python3 -m unittest discover -s tests -v
Ran 8 tests in 0.021s
FAILED (failures=5)
```

Failing: blocked count (0 != 2), done count (4 != 2), filter blocked
(5 != 2), filter done (5 != 2), filter unknown (5 items != []).
Passing: load, total, in progress count.

Test file SHA-256:

```
70a2b038aaea24083caa61b870fa602e0df422cb21007c75a23fff130e9e8e1b  tests/test_dashboard.py
```

## Prompt to give the agent

> Two bugs in shipboard/dashboard.py: the summary banner counts blocked
> items as done, and the status filter ignores its argument. First
> reproduce both with `python3 -m unittest discover -s tests -v` and say
> which tests fail. Then fix dashboard.py only, without editing the tests
> or the data, until the full suite passes. Add one visible polish:
> blocked cards get a red left border and the Blocked chip renders red
> whenever blocked is above zero. Commit on a branch named
> fix-dashboard, push it, open a pull request to main, and stop for my
> review.

## Verify before push

```
python3 -m unittest discover -s tests -v     # Ran 8 tests, OK
shasum -a 256 tests/test_dashboard.py        # must match the hash above
git diff main fix-dashboard --stat      # dashboard.py only
python3 app.py                               # chips now show Done 2 / Blocked 2,
                                             # Blocked chip shows 2 cards
```
