# Python Week 2: HTTP, FastAPI and SQL

Seven days (Sun 6 Dec to Sat 12 Dec 2026). The goal of the week was one project with a database, a README and a live link. That is the **Expense Tracker API**.

## Project of the week

**Expense Tracker API** (FastAPI, Pydantic, SQLite), deployed on Render.

- Repository: https://github.com/kukganesh/expense-tracker-api
- Live API: https://expense-tracker-api-c9bu.onrender.com
- Docs: https://expense-tracker-api-c9bu.onrender.com/docs

The free host sleeps after about 15 minutes idle, so the first request can take around 50 seconds. Demo data can reset when it restarts.

## What I covered

- HTTP, REST and JSON
- FastAPI: path and query parameters, request bodies with Pydantic, status codes (200, 201, 400, 404, 422)
- SQL with SQLite: tables, `CHECK`, `?` placeholders, one connection per request closed in `finally`
- Git: `.gitignore`, untracking a file that is already tracked, a separate repo for a project
- Deployment on Render

## Days

| Day | Date | Focus |
|---|---|---|
| 8 | Sun 6 Dec | _fill in_ |
| 9 | Mon 7 Dec | _fill in_ |
| 10 | Tue 8 Dec | _fill in_ |
| 11 | Wed 9 Dec | SQLite CLI and the first version of the API on SQLite |
| 12 | Thu 10 Dec | API polish (body model, 201, `try/finally`), README, `.db` out of git |
| 13 | Fri 11 Dec | Window redos, two new problems |
| 14 | Sat 12 Dec | Deployment on Render, live link |

## LeetCode this week

36 solves: 22 new problems and 14 cold redos. Patterns: hashmaps and sets, two pointers, stack, binary search, fixed and variable sliding windows, prefix sums, prefix and suffix products, prefix sum with a hashmap.

I keep a tracker of every problem, with the pattern, the date and the next redo. Redos are for patterns worth memorizing, not for every problem.

## What I learned

- A status code tells the client what happened: 201 for created, 400 for bad input I checked myself, 404 when the id doesn't exist, and 422 when Pydantic rejects the body.
- Each request opens its own database connection and closes it in `finally`. FastAPI handles requests in different threads, and `finally` closes the connection even when an error is raised.
- Never build SQL with f-strings. Use `?` placeholders, so user input can't change the query.
- Validate each input on its own. A single combined check with `or` let `amount=0` through.
- A sliding window is a loop with two moving ends. For the longest window, shrink until it's valid and then record. For the shortest, record while it's valid, then shrink.
- A prefix sum plus a hashmap can count subarrays in O(n), by looking up `prefix - k` before recording the current prefix.

## What went wrong

- The `.db` file was already committed when I added `*.db` to `.gitignore`, and `.gitignore` doesn't untrack a file git already has. I fixed it with `git rm --cached -f`, using the path from the repo root.
- My PATCH check used `or`, so `amount=0` got through. I split it into separate checks that each raise their own error.
- On #438 I compared windows by summing letter ids, which collides (`"bbb"` and `"abc"` match). I rewrote it with letter counts.

## Next week

- Add JWT authentication to the expense API, plus more input validation and error handling.
- Write basic pytest tests for the API, and learn Docker basics.
- Connect a small React frontend to the live API (left over from Week 2), and try PostgreSQL.
- DSA: linked lists and more binary search.

## Folders

```
python-week2/
    day8 ... day12/   # code and LeetCode lists per day
    notes/            # daily notes
    README.md
```
