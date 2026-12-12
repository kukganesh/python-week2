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

- _Write 3 or 4 points in your own words. For example: what a status code tells the client, why each request gets its own connection, what you got wrong and fixed._

## What went wrong

- _Pick one or two real mistakes from this week, such as the `or` check that let `amount=0` through, or the tracked `.db` file._

## Next week

- _Fill in from the roadmap._

## Folders

```
python-week2/
    day8 ... day12/   # code and LeetCode lists per day
    notes/            # daily notes
    README.md
```
