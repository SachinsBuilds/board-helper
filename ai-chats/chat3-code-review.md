# Chat 3 - Code and README Review with ChatGPT

Date: 27 December 2026
Tool: ChatGPT
Purpose: Review my main.py and README.md before committing Step 3

## My prompt to ChatGPT
Act like a strict panel reviewer for Step 3 Build part only. Do NOT rewrite my code or README. Only review, score, and give me a small fix-list.

Act like a strict panel reviewer for my 1-Day Take-Home Assignment (SDE-1), Step 3 Build part only. Do NOT rewrite my code or README. Only review, score, and give me a small fix-list that I will do myself.

Assignment rules for Step 3:
- Working code that reads my own data.csv and gives ONE useful output for my real person.
- README must have: place, person, date, how to run it, real output, and what it gets wrong.
- On 10-min call panel will: open one data row and ask where I was, feed tool a bad row, and change one threshold value live in code.
- Simple code is best. Heavy code / ML / API is NOT needed. Data must be real, not downloaded/generated.

My real project:
- Place: My home in Palia Kalan
- Person: Rounak Mehta, my sister, Class 10 CBSE
- Fieldwork: 27 Dec 2026, I sat with her 20-30 minutes, timed 20 Science questions with phone stopwatch, notebook rows converted to data.csv, 2 timestamped photos taken with permission.
- Problem: She gets stuck 5-10 minutes remembering formula in Science Electricity, only checks total marks, revises randomly, does not measure time per question.

My data.csv header is exactly:
Date,Subject,Chapter,Q.no,Marks,time_taken_sec,R/W,Mistake

My tool output on my PC was:
Physics - Electricity: time=591s wrong=4/6 formula_stuck=2
Physics - Human Eye: time=270s wrong=1/2 formula_stuck=0
Biology - Life Process: time=240s wrong=1/1 formula_stuck=0
--- REVISE FIRST TOMORROW ---
1. Physics - Electricity: 4 wrong out of 6, time 591 sec, formula_stuck 2
Start with: Physics - Electricity

My code has at top:
TIME_PER_MARK_SEC = 120
FORMULA_MIN_SEC = 60
Score formula in code: wrong*10 + time_in_minutes + formula_stuck*5
Code uses try/except so a bad row (blank chapter, time = abc) is skipped and listed at end, tool does not crash.

I tested myself:
1. Changed FORMULA_MIN_SEC 60 -> 30: Electricity formula_stuck went 2 -> 3 because Q30 (50 sec) also counted. Rank 1 stayed Electricity.
2. Changed 60 -> 200: Electricity formula_stuck became 1. Rank 1 stayed Electricity.
3. Added bad row with time abc: tool did not crash, skipped row and printed it in bad rows list.

Now review ONLY the 3 things I paste below: main.py, README.md, and my terminal output.

Check point-by-point:
1. CODE CORRECTNESS: Does my code actually read MY header (Date,Subject,Chapter,Q.no,Marks,time_taken_sec,R/W,Mistake) correctly? Any KeyError / wrong column name risk? Does it handle encoding/BOM in CSV?
2. THRESHOLD BEHAVIOUR: Is my claim correct that changing FORMULA_MIN_SEC changes formula_stuck count but Rank 1 may stay same because wrong count + total time dominate? What will panel see if they change 60 to 10 or 300 live? Explain in simple words.
3. BAD ROW BEHAVIOUR: If panel feeds blank row, abc time, missing chapter, or wrong result like "Wong" - will my code crash or skip correctly? Which exact bad row could still crash or silently miscount my code? Be specific about my try/except.
4. OUTPUT USEFUL? Is "Start with Physics Electricity" justified from my 20 rows? Does it match Rounak's words that she wastes time thinking/calculating/remembering formulas and cannot decide next-day revision?
5. README COMPLETE? Does my README have all compulsory points: place Palia Kalan, person Rounak Mehta Class 10 CBSE, date 27 Dec 2026, how to run (python3 main.py), real output, what it gets wrong, bad row behaviour, files list? Missing anything panel will red-flag?
6. WHAT IT GETS WRONG: Is my section honest and enough? Very short times 1-4 sec kept as recorded, only Science 20 questions no Maths Surface Areas, formula_stuck under 60 sec not counted. Should I add/remove any line?
7. CALL PREP: Give me exact honest answers I should give if panel asks: (a) open Q36 Electricity 269 sec Wrong row - where was I, (b) open Q32 1 sec row - why so short, (c) change FORMULA_MIN_SEC live, (d) feed bad row now. Keep answers in simple English I can actually speak.

Scoring - be strict, do not inflate:
- Build and call readiness: ___/25
Separate estimate: Code correctness /10, README /10, Call readiness /5

Output format:
1. Verdict in 2 lines: COMMIT as-is / COMMIT after small fixes / DO NOT COMMIT
2. Table: Check | Pass/Weak/Fail | Evidence from my code/README line
3. Only 5 exact small fixes I should do myself. Do NOT rewrite code, do NOT rewrite README, do NOT make data perfect.
4. Call-prep Q&A in 4 short bullets

Do NOT invent new output. My simple Python code is intentional - do not suggest ML, API, library, or heavy code.

Uploaded My main.py and my Terminal Output

============================================================
Board Helper for Rounak - Palia Kalan - 27 December 2026 Data
Valid Rows Read: 19
============================================================

Chapter Summary:
Physics - Electricity: time=591.000000s wrong=4/6
Physics - Human Eye: time=270.000000s wrong=1/2
Biology - Life Process: time=240.000000s wrong=1/1
Physics - Magnetic Field: time=233.000000s wrong=1/2
Chemistry - Chemical reactions and Equations: time=2.000000s wrong=1/1
Physics - Light: time=146.000000s wrong=0/1
Biology - How do Organism Produce: time=103.000000s wrong=0/1
Biology - Our Environment: time=68.000000s wrong=0/2
Chemistry - Acid and Base: time=42.000000s wrong=0/1
Biology - Control and Coordination: time=6.000000s wrong=0/1
Chemistry - Metal and Not Metals: time=3.000000s wrong=0/1

--- REVISE FIRST TOMORROW ---
1,Physics - Electricity: 4 wrong out of 6, time591.000000 sec,fomula_stuck 1
2,Physics - Human Eye: 1 wrong out of 2, time270.000000 sec,fomula_stuck 0
3,Biology - Life Process: 1 wrong out of 1, time240.000000 sec,fomula_stuck 0

Start with: Physics - Electricity
Revise its formulas/concepts first, then do 5 timed questions.

Bad Rows skipped (tool did not crash):
 - Row 3: bad row skipped (could not convert string to float: 'abc') -> {'Date': '2026-12-27', 'Subject': 'Chemistry', 'Chapter': 'Acid and Base', 'Q.no': '20', 'Marks': '1', 'time_taken_sec': 'abc', 'R/W': 'Correct', 'Mistake': 'none'}

What it gets wrong: 
- Very Short times (1-4 sec) look like timer misreads,kept as recorded.
- Only 20 Questions from one science sitting,Maths,not covered.
- formula_stuck under 60 sec is not counted in formula column.
PS D:\Fire AI Assessment>

## What I asked ChatGPT to check
1. Does code read my header Date,Subject,Chapter,Q.no,Marks,time_taken_sec,R/W,Mistake correctly?
2. What happens if panel changes FORMULA_MIN_SEC 60 to 30 or 200 live on call?
3. What happens if panel feeds bad row (blank chapter, time abc)?
4. Is README complete with place, person, date, how to run, real output, what it gets wrong?
5. Score for Build /25

## My testing on PC after review
- Ran python3 main.py - Electricity rank 1, 4 wrong out of 6, 591 sec
- Changed FORMULA_MIN_SEC 60 to 30 - formula_stuck 2 to 3, rank stayed Electricity
- Added bad row with abc time - tool did not crash, skipped row and listed it

Note: I wrote and understood the Python code myself. ChatGPT was only used for verification before commit.
