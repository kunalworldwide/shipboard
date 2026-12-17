# Shipboard

A tiny release dashboard used as the demo project for a Remote Workspaces
walkthrough video: plan a fix locally, run it in a remote workspace, come
back to a reviewable diff and a green test suite.

Standard library Python only, no dependencies to install. One data file,
one logic module with two seeded defects, one server, one dark UI.

## Run it

```
python3 app.py            # http://127.0.0.1:8000
```

What you should see, and why it is wrong on purpose:

- The Done chip claims 4 and the Blocked chip claims 0, while two cards
  below are clearly Blocked. `summarize()` in `shipboard/dashboard.py`
  counts blocked items as done.
- The Done / In progress / Blocked chips change the URL but never the
  cards. `filter_items()` ignores its argument.

## Tests (the definition of done)

```
python3 -m unittest discover -s tests -v
```

As of this commit: Ran 8 tests, 5 failures, 3 passed. The suite is the
spec; `tests/test_dashboard.py` must not be edited during the fix. Fix
`shipboard/dashboard.py` until all 8 pass. See TASK.md for the task
prompt and the verification steps, including a hash gate on the test
file.
