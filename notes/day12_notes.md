# Day 12 Notes - Thursday 10 Dec 2026

Week 2, day 5. I finished the expense API on SQLite (all endpoints, with a README), took the database file out of git, did three cold redos and three new LeetCode problems, and started a LeetCode tracker.

## What I did

| Block | Done |
|---|---|
| Git | `git rm --cached -f` on `expenses.db`, `*.db` in `.gitignore`, pushed |
| LeetCode redos (cold) | #1456, #724, #303 |
| LeetCode new | #1480, #1768, #567 |
| Expense API polish | `ExpenseIn` body model, 201 on POST, empty-item check, `get_conn()` with `row_factory`, `try/finally` around every connection, message typos fixed |
| README | API README written and committed |
| Tracker | LeetCode tracker as a Sheet, built from the problem lists in both repos |

## New things I learned

- **`git add .` stages everything not ignored, and a tracked file stays tracked.** `.gitignore` doesn't help for a file git already has. `git rm --cached <path>` stops tracking and keeps the file on disk. The path starts at the repo root (`day11/expense_api/expenses.db`, not `expense_api/...`). `-f` was needed because I had staged an older copy.
- **`sqlite3.Row` and `dict(row)`:** rows come back with column names, so the API returns JSON objects instead of lists.
- **`try/finally`:** `conn = get_conn()` goes before the `try`, the work inside, and `conn.close()` in `finally`. It runs on `return` and on a raised `HTTPException` too.
- **`status_code=201`** goes in the decorator, and the response is the new object, with `cur.lastrowid` as the id.
- **Pydantic does the amount check.** `Field(gt=0)` returns 422 by itself, so no manual check is needed.
- **Fixed window with counts (#567):** I don't need the window's letters, only a count per letter. Add 1 for the letter entering, subtract 1 for the one leaving, compare the counts.
- **A brute force that sorts every window is too slow.** Keep a running value instead of rebuilding the window each time.
- **Rewrite the same problem a second time:** #724 came back as `sum(nums[:i])` in the loop (O(n^2)) in my cold redo. The running left sum fixed it. The same mistake twice means the pattern isn't automatic yet.
- **Longest vs shortest window:** for the longest, shrink until valid and then record. For the shortest, record while valid and keep shrinking.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 1456 (redo) | Max Vowels in a Substring of Length K | Fixed window: add the entering letter, subtract the leaving one |
| 724 (redo) | Find Pivot Index | Prefix sum with a running left sum. First attempt was O(n^2) |
| 303 (redo) | Range Sum Query - Immutable | Build the prefix list once in `__init__` |
| 1480 | Running Sum of 1d Array | Prefix sum |
| 1768 | Merge Strings Alternately | Two pointers. Mine used a parity counter. Simpler: one index and two `if`s |
| 567 | Permutation in String | Fixed window with 26 letter counts. First version sorted each window |

## Mistakes today

| Mistake | Fix |
|---|---|
| Used `expense_api/expenses.db` for `git rm --cached` | The path starts at the repo root: `day11/expense_api/...` |
| `git rm --cached` refused: staged copy differs | `-f`, which is safe with `--cached` |
| #724 redo: slice sum inside the loop again | Running left sum |
| #567: sorted each window | Letter counts, updated by one in and one out |
| PATCH validation with `or` let `amount=0` through (Day 11) | Separate checks, each raising on its own |

## Remarks

- Redos are for patterns worth memorizing, decided one at a time. Not every problem needs one.
- Working from a checklist was easier than one big block of code. One step, test, next.
- Three new problems and three redos, plus the API and README. A full day.

## Still confusing / to revisit

- Transactions in SQLite: what `commit` and `rollback` do in detail.
- Why each request needs its own connection (threads), in more detail.
- PATCH with a JSON body model instead of query parameters.

## Open items

- `Path(__file__).parent / "expenses.db"` for the database path, if not done yet.
- `sql_practice.py` polish: rename `id` to `expense_id`, `parse_amount` once at the top of `update_expense`, empty-item check in `update`, `except sqlite3.IntegrityError` and `finally: conn.close()`.
- Week 1 README: swap #217 for #26 (the day lists have #26 and no #217), unless #217 was really done.
- Add #1480, #1768 and #567 to the Day 12 `problems_list.md` before committing.
- Transfer `python-week1` to the main account. Ask the placement cell about 3rd-year summer internship drives. Regex lecture on Saturday.

## Tomorrow (Friday 11 Dec)

- Redos, window pattern: #3, #209, #1004 (about 30 minutes, cold).
- 1 or 2 new problems.
- Expense API: tests with pytest and `TestClient` if the Week 2 schedule has them, then deployment. If time is short, they are the first things to cut. Never cut DSA or the commit.
- Update the tracker, notes and commit.
