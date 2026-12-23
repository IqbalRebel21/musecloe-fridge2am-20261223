#!/usr/bin/env python3
"""Gate tests for the 2 AM fridge excuse entry.

Runs main.py with an explicit output path and checks the produced
line against the competition gate: 1 to 100 characters, under 15 words.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def produce_line():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py"), path],
            check=True, capture_output=True, text=True)
        with open(path, encoding="utf-8") as f:
            return f.read()


def check_gate(line):
    text = line.strip()
    assert text, "entry line is empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, gate is 1..100"
    words = text.split()
    assert len(words) < 15, f"entry is {len(words)} words, brief is under 15"
    return text


def main():
    first = check_gate(produce_line())
    second = check_gate(produce_line())
    assert first == second, "entry must be deterministic across runs"
    print(f"OK fridge gate: {len(first)} chars, {len(first.split())} words, deterministic")
    print(first)


if __name__ == "__main__":
    main()
