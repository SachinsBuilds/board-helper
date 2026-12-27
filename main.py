"""Board Helper for Rounak Mehta, Class 10 CBSE, Palia Kalan Step 3 tool: reads data.csv (time by 27 Dec 2026) and tells which chapter to revise first tomorow

Run: python3 main.py
"""

import csv
from collections import defaultdict

# --- thresholds --- 
TIME_PER_MARK_SEC = 120
FORMULA_MIN_SEC = 60


def main():
    #1) Open data.csv safely - if file missing, print message, no crash
    try:
        f = open("data.csv",newline="",encoding="utf-8-sig")
    except FileNotFoundError:
        print("data.csv not found, Run this file in same folder as data.csv")
        return

    chapter_data = defaultdict(lambda: {"time":0,"wrong":0,"total":0,"formula":0,"subject":""})
    problems = []
    valid_rows = 0

    with f:
        reader = csv.DictReader(f)
        #Header: Date,Subject,Chapter,Q.No,Marks,time_taken_sec,R/W,Mistake
        for line_no,row in enumerate(reader,start=2):
            try:
                chapter = (row.get("Chapter") or "").strip()
                if not chapter:
                    problems.append(f"Row {line_no}: chapter blank,skipped")
                    continue

                subject = (row.get("Subject") or "").strip()
                time_sec = float((row.get("time_taken_sec") or "").strip())
                result = (row.get("R/W") or "").strip()
                mistake = (row.get("Mistake") or "none").strip().lower()

                valid_rows += 1
                d = chapter_data[(subject,chapter)]
                d["subject"] = subject
                d["time"] += time_sec
                d["total"] += 1

                if result.lower() in ("wrong","partial"):
                    d["wrong"] += 1

                    #formula stuck may be inside longer text like "Formula and Concept not clear"
                    if "formula" in mistake and time_sec >= FORMULA_MIN_SEC:
                        d["formula"] += 1

            except Exception as e:
                #Bad Row (wrong ime,blank,etc.) - note it, do not crash
                problems.append(f"Row {line_no}: bad row skipped ({e}) -> {row}")

    print("=" * 60)
    print("Board Helper for Rounak - Palia Kalan - 27 December 2026 Data")
    print(f"Valid Rows Read: {valid_rows}")
    print("=" * 60)

    if valid_rows == 0:
        print("No Valid Rows. Check data.csv")
        return

    # 2) Score every Chapter: wrong * 10 + minutes spent + formula_stuck * 5
    ranked = []
    for (subject,chapter), d in chapter_data.items():
        score = d["wrong"] * 10 + (d["time"] / 60) + d["formula"] * 5
        ranked.append((score,subject,chapter,d))

    ranked.sort(reverse=True,key=lambda x: x[0])

    print("\nChapter Summary:")
    for score,subject,chapter,d in ranked:
        print(f"{subject} - {chapter}: time={d['time']:0f}s wrong={d['wrong']}/{d['total']}")

    print("\n--- REVISE FIRST TOMORROW ---")
    for i,(score,subject,chapter,d) in enumerate(ranked[:3], start=1):
        print(f"{i},{subject} - {chapter}: {d['wrong']} wrong out of {d['total']}, "f"time{d['time']:0f} sec,fomula_stuck {d['formula']}")

    top = ranked[0]
    print(f"\nStart with: {top[1]} - {top[2]}")
    print("Revise its formulas/concepts first, then do 5 timed questions.")


    if problems:
        print("\nBad Rows skipped (tool did not crash):")
        for p in problems:
            print(" -",p)

    print("\nWhat it gets wrong: ")
    print("- Very Short times (1-4 sec) look like timer misreads,kept as recorded.")
    print("- Only 20 Questions from one science sitting,Maths,not covered.")
    print("- formula_stuck under 60 sec is not counted in formula column.")


if __name__ == "__main__":
    main()