# Day 8 Notes - Sunday 6 Dec 2026

First day of Week 2. Set up `python-week2`, finished OOP, wrote my first `requests` scripts against a real API, and did 6 LeetCode problems. A long day with guests and errands, and the plan still got done. Skipped the LeetCode contest on purpose.

## What I did

| Block | Done |
|---|---|
| Repo setup | New repo `python-week2` (account `kukganesh`), cloned, local git identity, `.gitignore`, venv at repo root |
| Lecture 8 | OOP: classes, `__init__`, `__str__`, properties, setters, `@classmethod` |
| Expense class | `Expense(item, amount, date=None)` with a validated `amount` property |
| HTTP | Watched one short video, wrote 5 lines of notes in `day8/http/notes.md` |
| requests | `github_user.py` (one user, with error handling) and `repos.py` (table of top 5 repos) |
| LeetCode | #1 and #49 cold redos, #383, #219, #205, #643 |
| Decisions | Lecture 7 (regex) moved to next Saturday, skipped the contest |

## New things I learned

- **Property + setter:** `self.amount = amount` in `__init__` runs the setter, so validation happens on creation, not only on later changes.
- **Catching an exception with its message:** `except ValueError as e: print(e)`, and several types at once with `except (ValueError, TypeError) as e`.
- **Default arguments are evaluated once** when the function is defined. For a date, use `None` and fill in inside the function.
- **`@classmethod`** creates objects in another way (`Expense.from_row(row)`); normal methods use `self`.
- **requests:** `requests.get(url, timeout=10)`, `response.status_code`, `response.json()`, and `params={...}` for query strings.
- **Always handle:** wrong arguments, `RequestException` (network down), 404, and any other non-200 status.
- **Read a traceback from the bottom.** The last line names the error; the lines above are only the path it took.
- **API shapes differ:** one user is a dict, a repo list is a list of dicts. Fields like `language` can be `None`.
- **Pagination:** list endpoints return a page (GitHub default 30), so `len(list)` is not always the total.
- **Venv:** one `.venv` at the repo root, activated in each terminal. `pip freeze > requirements.txt` saves the dependencies.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 1 | Two Sum (redo) | Key = the number, value = its index. Check before storing |
| 49 | Group Anagrams (redo) | Sorted letters as the dict key |
| 383 | Ransom Note | Count the magazine (the supply), use up letters, return False early |
| 219 | Contains Duplicate II | Key = number, value = last index; overwrite the index after checking |
| 205 | Isomorphic Strings | Two dicts, one per direction (s to t and t to s) |
| 643 | Max Average Subarray I | Sliding window: add the entering number, subtract the leaving one |

Notes only here; I decide separately what code goes in the repo.

## Mistakes today

| Mistake | Fix |
|---|---|
| #219: stored `seen[i] = nums[i]` (index as key) | The thing I ask about is the key: `seen[nums[i]] = i` |
| #205: checked only s to t | A second dict (or a set of used targets) for the other direction |
| `date=date.today()` as a default | Default `None`, set it inside `__init__` |
| Parameter named `date` hid the imported `date` | Import under another name or import the module |
| `TypeError` not caught in `main` | Catch both exceptions in one `except (...) as e` |
| #643 "Wrong Answer" with a correct algorithm | LeetCode's "Python" is Python 2, where `51 / 4` is `12`. Choose **Python3** |
| Named a variable `max` again | Never shadow built-ins: use `max_sum` |
| Counted repos wrong and blamed the code | Check my own count before the code |

## Pattern that keeps coming back

I solve the problem I see, and I miss the **other side**: the second direction (#205), the key-vs-value choice (#219), the other exception type, the other status code. Before submitting, ask: "what is the opposite case?"

## Remarks

- Overthinking is lower today. The sliding window clicked once I asked "what actually changes when the window moves?"
- I still ask "is it correct?" before running my own edge cases. Run first, then ask.
- Handwritten weekly diary: do it tonight or tomorrow, short.

## Still confusing / to revisit

- Pagination beyond one page (loop over `page=1,2,3`).
- When to use a property setter versus checking in `__init__`.
- Lecture 7 (regex) deferred to next Saturday.

## Tomorrow (Monday 7 Dec)

- Check that today is committed and pushed, including `requirements.txt`.
- REST ideas: resources and URLs; send a **POST** with a JSON body using `requests` (JSONPlaceholder is a good test target).
- Start the **FastAPI** setup: `pip install fastapi uvicorn`, the first endpoint, and the `/docs` page.
- DSA: 3 problems on sliding window (#3, #121 redo, one more). Confirm #643 is Accepted on Python3.
- Notes and a commit.
