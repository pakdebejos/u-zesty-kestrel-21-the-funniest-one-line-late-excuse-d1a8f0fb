"""My Reflection Judged First: one-line entry for make.fun.

The program writes exactly one line - a reflection that got ready first and judged the outfit - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 86 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = "Sorry I'm late; my reflection got ready first and spent ten minutes judging my outfit."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
