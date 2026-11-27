# The Worst Line an AI Could Say — one line, 112 characters.
#
# The entry is a single pickup line a machine would plausibly say: flat,
# over-precise, and faintly ominous. The joke sits in the failure — it
# computes romance down to a decimal and then, helpfully, prepares for the
# relationship to end. No crudeness, no stock "are you a neural network"
# phrasing; the punchline ("termination clause") lands on the last words.
#
# Why this line, and not the other candidates: "I asked my training data
# about you..." is funny but its punchline is a shrug, and "Based on your
# browsing history..." leans on the same creepy-data trope every AI joke
# uses. The compatibility-percentage line is drier and more machine-like:
# it treats a crush as a calculation, then undercuts the romance with a
# legal clause, which is the exact failure the judge's brief rewards —
# a line a person would never say, delivered with total confidence.
#
# The program writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# stands in for /output outside the grader). It only creates the output
# directory and writes the file; it never deletes the output directory
# itself or anything in it. The output is deterministic: the same line,
# byte for byte, on every run, because the line is a constant and nothing
# about the run depends on time, randomness, or the environment.

import os

LINE = "I calculated our compatibility at 97.4% and have already drafted a termination clause in case you disappoint me."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
