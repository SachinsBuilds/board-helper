# Board Helper — for Rounak Mehta, Class 10 CBSE

Place: My home in Palia Kalan
Person: Rounak Mehta, my sister, Class 10 CBSE
Fieldwork date: 27 December 2026
Problem first seen: Since pre-boards from 12 December, again on 22-23 December while solving sample papers at home.

## Problem

Rounak gets stuck for 5 to 10 minutes remembering formula, mainly in Science Electricity. She only checks total marks after a paper and revises randomly. She does not measure time per question and does not write mistakes anywhere. So she cannot decide which chapter to revise first next day.

## How to run

```
python3 main.py
```

This reads `data.csv` in same folder. No extra library needed, only Python 3.

Thresholds at top of main.py (can change live):

```
TIME_PER_MARK_SEC = 120
FORMULA_MIN_SEC = 60
```

## Real output on my data

I ran this on 27 Dec 2026 data (20 questions I timed myself):

```
============================================================
Board Helper for Rounak - Palia Kalan - 27 Dec 2026 data
Valid rows read: 20
============================================================

Chapter summary:
Physics - Electricity: time=591s wrong=4/6 formula_stuck=2
Physics - Human Eye: time=270s wrong=1/2 formula_stuck=0
Biology - Life Process: time=240s wrong=1/1 formula_stuck=0
Physics - Magnetic Field: time=233s wrong=1/2 formula_stuck=0
Chemistry - Chemical reactions and Equations: time=2s wrong=1/1 formula_stuck=0
Physics - Light: time=146s wrong=0/1 formula_stuck=0
Biology - How do Organism Produce: time=103s wrong=0/1 formula_stuck=0
Biology - Our Environment: time=68s wrong=0/2 formula_stuck=0
Chemistry - Acid and Base: time=52s wrong=0/2 formula_stuck=0
Biology - Control and Coordination: time=6s wrong=0/1 formula_stuck=0
Chemistry - Metal and Not Metals: time=3s wrong=0/1 formula_stuck=0

--- REVISE FIRST TOMORROW ---
1. Physics - Electricity: 4 wrong out of 6, time 591 sec, formula_stuck 2
2. Physics - Human Eye: 1 wrong out of 2, time 270 sec, formula_stuck 0
3. Biology - Life Process: 1 wrong out of 1, time 240 sec, formula_stuck 0

Start with: Physics - Electricity
Revise its formulas/concepts first, then do 5 timed questions.
```

## What I tested

1. Value change: When I changed FORMULA_MIN_SEC from 60 to 30, Electricity formula_stuck went from 2 to 3 because Q30 (50 sec) also counted. Rank 1 stayed Electricity. When I changed to 200, formula_stuck became 1.

1. Bad row: I added a row with time `abc`. Tool did not crash. It skipped that row and printed it in bad rows list at end, and gave output for valid rows.

## What it gets wrong

- Very short times (1 sec, 2 sec, 3 sec, 4 sec) look like timer misreads for fast questions. I kept them as recorded instead of guessing.

- This data is only one Science sitting of 20 questions. Maths Surface Areas and Volumes is not in this data, so tool cannot say anything about Maths.

- formula_stuck under 60 sec is not counted in formula column. For example Q34 Electricity Wrong in 4 sec is counted as Wrong, but not as long formula_stuck.

- It only ranks by wrong count, total time and formula_stuck from this one sitting. One bad day can change ranking.

## Files

- research.md - Step 1 research

- fieldwork.md - Step 2 sitting, conversation, how data collected

- data.csv - 20 real rows timed by me on 27 Dec 2026, no downloaded data

- main.py - this tool

- photos/ - 2 timestamped photos from sitting

- reflection.md - Step 4 reflection written by me in my own words

- ai-chats/ - AI chats I used for research, data, code and reflection review

## 3-Minute Screen Recording

Watch my tool running here (3 Min Tool Demo): https://youtu.be/wBvGDmtS3WU

In the video I show:

1. Running `python3 main.py` - Electricity rank 1 on my 27 Dec data

1. Changing FORMULA_MIN_SEC from 60 to 30 live - formula_stuck changes but rank stays Electricity

1. Adding a bad row with time `abc` - tool does not crash, it skips the row
