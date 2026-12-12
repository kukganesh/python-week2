# Day 13 Notes - Friday 11 Dec 2026

Week 2, day 6. Three cold redos of the window pattern (#3, #209, #1004) and two new problems (#155, #1493). A friend's sister's wedding took the evening, so #438 and the deployment moved to Saturday.

## What I did

| Block | Done |
|---|---|
| LeetCode redos (cold) | #3, #209, #1004 |
| LeetCode new | #155, #1493 |
| Tracker | Updated after each problem. Dropped the second redo for #209 and #1004, since they are extensions of #3 |
| Moved to Saturday | #438, deployment |

## New things I learned

- **Shortest window: record inside the `while`.** In #209 I recorded the length after the window had shrunk below the target, so I was measuring an invalid window. The fix: record while the sum is still `>= target`, then shrink.
- **Initial value for a minimum:** use `len(nums) + 1` (or infinity), larger than any real answer. If it is unchanged at the end, return 0.
- **A single stored minimum breaks on `pop` (#155).** After popping the min, the old min is lost. A second stack holds the minimum so far at each level, so `getMin` is just the top of it.
- **#1493 is #1004 with `k = 1`.** The window holds at most one zero. The answer is `right - left` (no `+1`) because one element must be deleted, which also handles an array of all 1s.
- **#209 and #1004 are extensions of #3.** One redo of #3 later in the week is enough to check the whole pattern.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 3 (redo) | Longest Substring Without Repeating Characters | Variable window: shrink until valid, then record |
| 209 (redo) | Minimum Size Subarray Sum | Variable window, shortest: record inside the `while`, before shrinking |
| 1004 (redo) | Max Consecutive Ones III | Window with at most `k` zeros |
| 155 | Min Stack | Two stacks: values and the minimum so far |
| 1493 | Longest Subarray of 1's After Deleting One Element | Window with at most one zero, `right - left` |

## Mistakes today

| Mistake | Fix |
|---|---|
| #209: updated `minSize` after the `while` loop | Record inside the loop, before shrinking |
| #155: one stored `min` variable | A parallel stack of minimums |

## Remarks

- Redos are quicker once the idea is clear.
- Not every problem needs a redo. #209 and #1004 are covered by #3.
- A missed evening is fine when it is a real reason. The list moved to Saturday and got finished.

## Still confusing / to revisit

- Why `right - left` and not `right - left + 1` in #1493, until I can say it without tracing.
- Transactions in SQLite (`commit`, `rollback`).

## Open items

- Commit today's LeetCode files and the day 13 notes.
- Week 1 README: swap #217 for #26, unless #217 was really done.
- Regex lecture is still pending.

## Tomorrow (Saturday 12 Dec)

- #438 (carried over), redos #121, #122, #53.
- Deployment of `expense-tracker-api` and the live link.
- Weekly diary and the Week 2 README.
