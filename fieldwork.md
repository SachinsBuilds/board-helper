# Step 2 - Fieldwork

## Where and when
- Place: My Home in Palia Kalan, at Rounak's Study Environment
- Person: Rounak Mehta, my sister, class 10 CBSE
- Date and time I sat there: 27 December 2026, for about 20-30 minutes while she solved a science sample-paper. I timed 20 Questions (Q1-Q39(a) in my notebook).
- Photos: photo1.jpg and start Time, photo2.jpg about 15-20 minutes later - timestamped by phone, taken with her permission.

## Conversation with my person

Name and Role: Rounak mehta, my sister, class 10 CBSE Student preparing for boards at home.

Question I asked (in English) and what she said (meaning written in simple English):

Q1. Where do you waste the most time when you get stuck on a question?
She Said: in thinking and calculations and remembering the formulas and concepts.

Q.2 In Science Electricity and Maths Surface Areas and Volumes, is your main problem remembering the formual,or understanding the concept?
She said yes — both. (Her exact short answer was "Yes". In the paper I saw this as formula_stuck in Electricity and also concept_not_clear in other chapters, so I recorded both types separately in data.csv instead of guessing.)

Q3. After solving a sample paper, how do you decide which chapter to revise the next day?
She said: I cannot decide it because I do not measure my answers and progress.

Q4. Do you write down your mistakes anywhere? If not, why?
She said she does not write mistakes anywhere, not in notebook and not anywhere, because after solving the paper she totals the whole marks once, she does not calculate how much marks she got in each question.

### 3 things she said
1. She wastes most time in thinking, calculations, and remembering formulas and concepts when she gets stuck.
2. She cannot decide which chapter to revise next day because she does not measure her answers and progress per question.
3. She does not write mistakes anywhere because she only totals full marks after the paper, not marks per question.


### 1 thing that surprised me
She solves the whole paper but she does not measure how much time she takes in each question. She only puts a timer of three hours, which is easy for her, but it does not tell her whether the invigilator in her exam hall will take within three hours or more than three hours. Second surprising point she told me: she tries to solve those questions also where her concepts or formulae are not clear, but either her full answers or calculations are wrong, or a few steps are wrong, and she does not check in which steps her answers are lagging to reach full marks.


### What she said that changed my plan
Before talking to her I thought my tool should only track formula_stuck in Electricity. After she said she does not measure time per question at all (only a 3-hour total timer) and does not check step-wise where marks are lost, I changed the tool plan: it will track BOTH time per question AND mistake tterype per chap, so she can see total time wasted and wrong ansswers chapter-wise. Thi is also what she asked for in Q3 — a way to decide next-day revision from measured progress.


## How I collected data.csv

I sat beside Rounak at home while she solved a Science paper on 27 December 2026. I used my phone stopwatch and noted time for each question immediately in my notebook (S.No, Subject, Chapter, Q.No, Marks, Time, R/W, Mistake). After the sitting I checked correct/wrong with her and wrote the mistake type from what she said (for example formula_stuck when she said she took time to remember formula/concept). Then I typed the same 20 rows into data.csv the same day, converting times like 2min26sec to 146 seconds and 1:43s to 103 seconds. No downloaded or generated data was used.

Honest notes on data quality:
- Some very short times were recorded as written (for example Q32 in 1.14s,Q16 Metal and non metals in 3.42s, Q17 in 2.16s). These look like I notes the timer  value quickly / possibly misread for very fast questions. I have kept them as recorded converted to seconds (1,3,2) instead of guessing bigger numbers. My tool handles these and reports them in its "What it gets wrong" section.

-No rows were deleted because answer was wrong or time was long. Long formula_stuck questions in Electricity (Q36: 269 sec Wrong,Q37: 121 sec Wrong,Q34: 4sec Wrong formula_stuck) are kept as recorded.

-Chapter names are as in her paper:Biology,Chemistry,Physics Chapters.Electricity is under Physics in her paper set,recorded as such.