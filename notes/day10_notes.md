# Day 10 Notes - Tuesday 8 Dec 2026

Week 2, day 3. SQL and SQLite day. I built my first program of about 100 lines: a command-line expense tracker on a real database, with helper functions and a command parser. Four LeetCode problems, including my first class-design problem.

## What I did

| Block | Done |
|---|---|
| Git | Yesterday's work was already pushed |
| SQL basics | `sqlite3`: connect, cursor, execute, commit. `CREATE TABLE`, `INSERT`, `SELECT` with `WHERE`, `ORDER BY`, `LIMIT`, `UPDATE`, `DELETE`, `SUM` |
| SQLite CLI | `day10/sql_basics/sql_practice.py` with `add`, `list`, `update`, `delete`, `total` |
| Helpers | `parse_id` and `parse_amount`, used by the commands |
| LeetCode | #20 redo, #844, #724, #303 |

## New things I learned

- **A table is like my CSV file:** rows are records, columns are fields. `expenses.db` replaces `expenses.csv`.
- **`CREATE TABLE IF NOT EXISTS`** does nothing, silently, when the table is already there. Running the script twice is safe.
- **`PRIMARY KEY AUTOINCREMENT`:** the database numbers the rows for me, like my own `next_id`.
- **`conn.commit()`:** changes are pending until I commit. If the script ends without a commit, they are thrown away. Commit once after a group of statements so they are saved together.
- **Placeholders (`?`) instead of f-strings** put values safely into SQL. An f-string with user text opens the door to SQL injection. Placeholders work for values only, not for column names.
- **Always put `WHERE` on `UPDATE` and `DELETE`,** or every row is changed.
- **`CHECK (amount > 0)`** makes the database itself reject bad data. It raises `sqlite3.IntegrityError`.
- **Duplicates are not an SQL problem.** Two identical rows with different ids are valid. The real cause of my duplicates was that the script ran every statement on every run. The fix: one command per run, chosen on the command line.
- **`UPDATE` or `DELETE` on an id that does not exist changes zero rows, with no error.** `cur.rowcount` tells me how many rows changed.
- **Helper functions** (`parse_id`, `parse_amount`) put a check in one place. They either return a clean value or exit with a message.
- **Keyword arguments** (`item=value`) stop a value from landing in the wrong parameter.
- **`==` compares values, `is` compares identity.** Use `==` for strings and numbers.
- **`__init__` problems on LeetCode:** the platform creates the object once, then calls my methods many times. Do the heavy work in `__init__` and keep it with `self`.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 20 | Valid Parentheses (redo) | Stack; check it is not empty before popping, and empty at the end |
| 844 | Backspace String Compare | Build each final string with a stack; `#` pops only if the stack is not empty. Later: O(1) space with two pointers from the back |
| 724 | Find Pivot Index | Prefix sum: `right = total - left - nums[i]`. My first version used `sum(slice)` in the loop and was O(n^2) |
| 303 | Range Sum Query - Immutable | Build the prefix list once in `__init__`; each query is a subtraction. First time with `__init__` on LeetCode |

## Mistakes today

| Mistake | Fix |
|---|---|
| `update 3 150` put the value into the wrong parameter | Name the field on the command line and pass keyword arguments |
| Saved the field names instead of the values in the `UPDATE` | The `?` gets `value1`, not `feild1` |
| `is "item"` instead of `== "item"` | `==` for comparing values |
| `parse_id(...)` result thrown away, and `sys.argv[2]` read before the length check | Check the length first, keep the returned value |
| The `else` with the usage message was on the wrong `if`, so wrong argument counts did nothing | Put the argument count in each condition and use one `else` at the end of the same chain |
| #724: `sum(nums[:i])` inside the loop is O(n^2) | Compute the total once and keep a running left sum |
| #724: my "move the pointer left or right" idea | It only works when the numbers are not negative, so it fails here |
| Pretended to understand a block of code | Say "explain this". It saves time later |

## Pattern that keeps coming back

**Do the heavy work once.** Prefix sums, `__init__`, the total in #724, the helper functions. It is the same idea as "what is the least I need to remember?".

## Remarks

- First 100-line program. It felt harder because bigger code has more places for things to go wrong. What helped: change one thing, run it, commit at working points, keep a TODO list at the top.
- Error handling felt repetitive until the helper functions. Then each command was one short call.
- I asked for line-by-line explanations when I did not follow. Keep doing that.

## Still confusing / to revisit

- Transactions: what `commit` and `rollback` do in more detail.
- `cur.rowcount` and when to check it.
- PATCH with a JSON body model instead of query parameters.
- FastAPI syntax practice: the Todo API exercise (I have not done it yet).

## Open TODO in `sql_practice.py`

- Put the argument count in each command's condition, with one `else: sys.exit(usage)`.
- Fix the `update` branch (length check before `sys.argv[2]`, keep the id that `parse_id` returns).
- Unknown field in `update` gives the usage message.
- "No expense with id X" for `list`, `update` and `delete`.
- Reject an empty item in `add`.
- `except sqlite3.IntegrityError`, `conn.close()`, rename `id` to `expense_id`.

## Tomorrow (Wednesday 9 Dec)

- Finish the SQLite CLI TODO (about 20 minutes).
- Redo #3 cold (longest substring without repeating characters).
- Connect SQLite to the FastAPI expenses API: replace the dictionary with the database, so the data survives a restart.
- DSA: 2 new problems and the redo.
- Notes and a commit.
