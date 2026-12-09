# Day 11 Notes - Wednesday 9 Dec 2026

Week 2, day 4. I finished the SQLite CLI, connected the FastAPI expense API to a real database (the data now survives a restart), and started a LeetCode tracker. Four LeetCode problems, all variable-window or two-pointer.

## What I did

| Block | Done |
|---|---|
| SQLite CLI | `list`, `update` and `delete` now say when an id doesn't exist; empty-item check in `add`; unknown field in `update` shows the usage |
| FastAPI + SQLite | New folder `expense_api/`. GET all, GET one, POST, PATCH, DELETE, all on SQLite. Tested: add, restart server, GET all, data still there |
| LeetCode | #3 redo (cold), #209, #392, #1004 |
| Tracker | `leetcode_tracker.md` with status and next redo date for every problem, Week 1 and Week 2 |
| Git | Pushed. The `.db` file went in by mistake (see Open items) |

## New things I learned

- **Variable window template:** `for right`: grow, `while` invalid: shrink from the left, then record. I wrote #3 cold and #1004 from this template.
- **Longest vs shortest window:** for the longest, shrink until valid and record after the `while`. For the shortest (#209), the window is valid right after growing, so record inside the `while` and keep shrinking.
- **Window condition can be a count:** in #1004 I don't need the elements, only the number of zeros in the window (`zeros > k` means invalid).
- **A greedy idea can look right on one example and still be wrong.** "Flip next to the longest run" failed on a longer test. Test with several cases, not one.
- **A helper function is for logic that repeats.** #1004 needed none.
- **SQLite in FastAPI:** open a connection per request, not one global connection, because requests run in different threads. The table is created once at startup.
- **`cur.lastrowid`** gives the id SQLite just assigned, so the old "id after increment" bug is gone.
- **Importing a script runs it.** I can't just import `sql_practice.py` into the API. I copy the SQL and the table definition instead. Later: `if __name__ == "__main__":`.
- **`A or B` passes when only one part is true.** `item is not None or (amount > 0)` let `item=tea&amount=0` through. Validate each field with its own check and raise separately.
- **`item.strip()` on `None` crashes.** Check `is not None` first.
- **Use the right HTTP method.** A partial update is PATCH, not POST, and the verb doesn't belong in the URL (`POST /expenses`, not `/expenses/add`).
- **`git add .` stages everything that isn't ignored.** Check `.gitignore` in the repo before the first commit.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 3 | Longest Substring Without Repeating (redo) | Variable window with a set. Wrote it cold with the template |
| 209 | Minimum Size Subarray Sum | Variable window, shortest. Subtract `nums[left]` when moving `left`. My first version restarted the sum for every `left` and recorded only `== target` |
| 392 | Is Subsequence | Two pointers: move the pointer on `s` only when the characters match |
| 1004 | Max Consecutive Ones III | Longest window with at most `k` zeros. My first idea (flip next to the longest run) was wrong |

## Mistakes today

| Mistake | Fix |
|---|---|
| #209: recorded only when `sum == target` | The problem says `>=` |
| #209: restarted the sum from 0 for every `left` | Subtract the number that leaves |
| #1004: greedy flipping, plus the last run never counted | Window with a zero counter |
| PATCH used `@app.post` | `@app.patch` |
| PATCH: no 404 for a missing id | Check the SELECT result before updating |
| PATCH: the `or` condition let `amount=0` through | Separate validation checks |
| `item.strip()` crashed when no item was sent | Strip only inside `if item is not None` |
| Pushed `expenses.db` to git | `git rm --cached` and add `*.db` to `.gitignore` |

## Remarks

- I was overwhelmed by the size of the API code. What helped: a checklist with one step at a time, test after each, commit at a working point.
- Asking "do I need a helper?" and "can I reuse the file?" saved time. Ask before building.
- Four problems today and the API. A long day, so the polish list moves to tomorrow.

## Still confusing / to revisit

- Transactions: what `commit` and `rollback` do in more detail.
- Why each request needs its own connection (threads), in more detail.
- PATCH with a JSON body model instead of query parameters.

## Open items

- **`expenses.db` is in git.** Fix: `git rm --cached expense_api/expenses.db`, add `*.db` to `.gitignore`, commit and push. Check `git rev-parse --show-toplevel` to be sure which repo this is.
- **API polish:** `ExpenseIn` body model with `Field(gt=0)`; `status_code=201` on POST; empty-item check on POST; store the stripped item; `"id :"` key typo in the POST response; `get_conn()` helper with `row_factory`; close connections with `try/finally`; `Path(__file__).parent / "expenses.db"`; delete unused `usage` and `sys`; rename `id` to `expense_id` in GET one.
- **`sql_practice.py` polish:** rename `id` to `expense_id`; fix `feild` and message typos; `parse_amount` once at the top of `update_expense`; empty-item check in `update`; `except sqlite3.IntegrityError` and `finally: conn.close()`.
- Transfer `python-week1` to the main account at some point. Ask the placement cell about 3rd-year summer internship drives. Regex lecture on Saturday.

## Tomorrow (Thursday 10 Dec)

- Fix the `.db` file in git.
- API polish list (about 40 minutes).
- LeetCode redos due: #1456, #724, #303 (cold). Then 1 or 2 new problems.
- Update the tracker.
- Then the README for the expense API. If time allows, look at the next item on the Week 2 schedule (tests, then deployment).
- Notes and a commit.
