# Day 14 Notes - Saturday 12 Dec 2026

Week 2, day 7. The expense API is live on Render. I finished the three redos (#121, #122, #53) and four new problems (#438, #977, #238, #560).

## What I did

| Block | Done |
|---|---|
| Deployment | Expense Tracker API on Render (free tier), live link and `/docs` link added to the README |
| LeetCode redos (cold) | #121, #122, #53 |
| LeetCode new | #438, #977, #238, #560 |
| Tracker | Updated after each problem. Added #238 (redo Tue 15 Dec) and #560 (redo Mon 14 Dec) |
| Skipped | Regex lecture (tired, moved to Sunday) |

## New things I learned

- **Deploying a FastAPI app:** push the repo, create a Render Web Service, set the build command to `pip install -r requirements.txt` and the start command to `uvicorn main:app --host 0.0.0.0 --port $PORT`. `$PORT` is given by the host.
- **Free hosting sleeps.** After about 15 minutes idle the first request is slow, and the SQLite file can reset on a restart. The README says so.
- **Don't compress an anagram check into one number (#438).** Summing letter ids collides: `"bbb"` and `"abc"` give the same total. Compare letter counts instead, one letter in and one letter out per slide.
- **Two pointers from both ends (#977).** In a sorted array with negatives, the biggest square is at one of the ends. Compare both, put the larger one at the back of the result, and move that pointer inward.
- **Prefix and suffix products (#238).** `answer[i]` = (product to the left) x (product to the right), with no division. Build each side in one pass.
- **Prefix sum plus a hashmap (#560).** A subarray sum is the difference of two prefix totals. At each position, count how many earlier totals equal `prefix - k`. The dict stores `total: how many times seen`. Start it as `{0: 1}`.
- **Order matters in #560:** look up first, then record the current prefix. Add `d[lookUp]` to the count, not 1.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 121 (redo) | Best Time to Buy and Sell Stock | One running minimum |
| 122 (redo) | Best Time to Buy and Sell Stock II | Add every upward step |
| 53 (redo) | Maximum Subarray | `current = max(x, x + current)`, start `max` at `nums[0]` |
| 438 | Find All Anagrams in a String | Fixed window with letter counts |
| 977 | Squares of a Sorted Array | Two pointers from both ends, O(n) |
| 238 | Product of Array Except Self | Left product x right product |
| 560 | Subarray Sum Equals K | Prefix sums in a dict, start `{0: 1}` |

## Mistakes today

| Mistake | Fix |
|---|---|
| #438: summed letter ids to compare windows | Compare letter counts |
| #977: first used `sorted` on the squares, O(n log n) | Two pointers from both ends |
| #238: needed the "left x right" idea as a hint | Build left products and right products, then multiply |
| #560: recorded the prefix before the lookup | Lookup first, then record |
| #560: `count += 1` | `count += d[lookUp]`, the number of earlier matches |

## Remarks

- Seven problems and the deployment. The three redos came back cold and correct.
- #560 only clicked after tracing a small example by hand, one row per number.
- A hint works best when it is small. Tracing by hand is what made it stick.

## Still confusing / to revisit

- #560: why the dict has to start as `{0: 1}`, until I can explain it without the trace.
- Transactions in SQLite (`commit`, `rollback`).
- PATCH with a JSON body instead of query parameters.

## Open items

- Regex lecture (moved to Sunday).
- Week 1 README: swap #217 for #26, unless #217 was really done.
- `Path(__file__).parent / "expenses.db"` for the database path.
- `sql_practice.py` polish.
- Transfer `python-week1` to the main account. Ask the placement cell about 3rd-year summer internship drives.

## Redo schedule

- Sun 13 Dec: #347, #219, #205
- Mon 14 Dec: #560
- Tue 15 Dec: #238
- Wed 16 Dec: #3, #567
- Thu 17 Dec: #1456, #724, #303

## Tomorrow (Sunday 13 Dec)

- Redos #347, #219, #205.
- Regex lecture, then notes in my own words.
- 2 or 3 new problems.
- Commit.
