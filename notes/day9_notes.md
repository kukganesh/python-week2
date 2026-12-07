# Day 9 Notes - Monday 7 Dec 2026

Week 2, day 2. Went from calling other people's APIs to building my own. First FastAPI endpoints, Pydantic validation, and a full in-memory CRUD API for expenses. Also 4 LeetCode problems, including my first variable-size sliding window.

## What I did

| Block | Done |
|---|---|
| requests | `post_demo.py`: GET and POST against JSONPlaceholder, status codes, timeouts |
| FastAPI setup | `pip install fastapi uvicorn`, `uvicorn main:app --reload`, `/docs` |
| First endpoints | `/`, `/hello/{name}` (path param), `/add?a=&b=` (query params, 422 on bad input) |
| Pydantic | `ExpenseIn` model with `Field(gt=0)`, `POST /expenses` returning 201 |
| FastAPI video | freeCodeCamp crash course at 2x, skipped what I had already practised |
| In-memory CRUD | `GET /expenses`, `GET /expenses/{id}`, `POST`, `DELETE`, `PATCH` with a dict keyed by id |
| LeetCode | #121 cold redo, #1343, #3, #1456 |

## New things I learned

- **A successful POST returns 201 (Created), not 200.** Treat any 2xx as success (`response.ok`), and give every request a `timeout`.
- **FastAPI uses type hints for validation.** `a: int` rejects `abc` with a 422 that names the field, with no code from me.
- **Path vs query parameters:** the value in the URL path (`/hello/{name}`) versus after the `?` (`/add?a=2&b=3`).
- **Pydantic `BaseModel`** describes the request body. `Field(gt=0)` rejects zero and negatives. A bad body gives a 422 with the reason.
- **`HTTPException(status_code=404, detail=...)`** is how an endpoint reports "not found".
- **`global`** is needed when a function assigns to a module-level variable (`next_id += 1`), not when it only changes a dict's contents.
- **A dict keyed by id** gives O(1) lookup and no search loop. `dict.pop(key)` removes and returns the item.
- **Ids are identities, not positions.** They must be unique, not consecutive. Deleting id 2 leaves 1 and 3, and the next new one gets 4.
- **PUT replaces the whole thing; PATCH changes only the fields sent.**
- **Return structured data, not formatted strings,** and use fixed key names. An empty list is a normal answer (200), not a 404.
- **In VS Code,** choose the `.venv` interpreter (`Ctrl+Shift+P`, Python: Select Interpreter) so imports resolve.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 121 | Best Time to Buy and Sell Stock (redo) | Forgot it; re-derived with hints. Carry the lowest price so far. Redo Friday |
| 1343 | Subarrays of size k with average >= threshold | Fixed window; compare sums with `threshold * k`. Optional: slide then check, no guard |
| 3 | Longest Substring Without Repeating Characters | Variable window: move right, while the letter is in the set, shrink from the left. Redo Wednesday |
| 1456 | Max vowels in a substring of length k | Fixed window; the letter entering is `s[i]`, the one leaving is `s[i - k]`; keep a count, not a list |

## Mistakes today

| Mistake | Fix |
|---|---|
| Checked POST success as `== 200` and printed the wrong variable in an error | Any 2xx is success; avoid copy-paste, put repeated checks in a function |
| `timeout` on the POST but not on the GET | Every request gets a timeout |
| Put the data inside a message string | Return fields the client can read |
| Renumbered ids after a delete and lowered `next_id` | Ids are stable labels; `pop(id)` and never touch `next_id` |
| `if amount <= 0` crashed when `amount` was `None` | `amount is not None and amount <= 0` |
| `if amount and ...` let `0` through | `None` and `0` are different things |
| POST returned `next_id` after incrementing it | Save the new id first, then increment |
| `raise HTTPException(status_code=200)` for an empty list | Return normally; an empty list is a valid answer |
| #3: `max_l = right - left + 1` overwrote the best | Keep the best with `max(...)`, separate from the current window |
| #1456: `range(left, left + k)` never moved past the first window; `pop(0)` on a list is slow | Slide by index (`s[i]` in, `s[i-k]` out); no list needed |

## Pattern I keep repeating

I model the **physical thing**: `bought` flags, a window list, ids that stay in order. The better question is: **"what is the least I need to remember?"** Usually it is one or two numbers (lowest so far, a count, the next unused id).

## Remarks

- The seniors' company list: about half the listings have CGPA cutoffs above my 7.2 (7.5 to 8.5). The other half are open (Walmart, ModMed, Plum, Scaler, IDFC, Merkle, Swiggy). My own drive is a year away, so I have time. To ask the placement cell: do 3rd-year students get summer internship drives, and when?
- Goal is about 3 problems a day, new or redo. Aim for 2 new plus 1 redo, and one problem on busy days.
- It is fine to get stuck on a medium. Brute force, find what it repeats, match a pattern, redo later.

## Still confusing / to revisit

- `PATCH` with a JSON body model (`ExpenseUpdate` with optional fields) instead of query parameters.
- When to use PUT versus PATCH in practice.
- Data is lost when the server restarts. Tomorrow: a real database.

## Tomorrow (Tuesday 8 Dec)

- Push today's code and notes, and update `requirements.txt` if I installed anything.
- SQL basics in SQLite: `CREATE TABLE`, `INSERT`, `SELECT`, `WHERE`, `UPDATE`, `DELETE`. Then `sqlite3` from Python.
- 20 minutes: move the PATCH to a body model, if I have the energy.
- DSA: 3 problems (stack or prefix sums). Redo #3 on Wednesday, #121 on Friday.
- Notes and a commit.
