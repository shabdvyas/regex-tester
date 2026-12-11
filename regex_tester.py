#!/usr/bin/env python3
"""Regex Tester - test regular expressions against sample text.

Modes: findall (default), match, search, sub, split.
Usage:
    python3 regex_tester.py --pattern "\\d+" --text "abc 123 def 45"
    python3 regex_tester.py --pattern "[A-Z][a-z]+" --text "Hello World" --mode sub --replace "X"
Run with no arguments for a built-in demo.
"""

import argparse
import re
import sys


def run_regex(pattern, text, mode="findall", replace="", flags=0):
    """Run a regex operation and return a human-readable result string."""
    try:
        compiled = re.compile(pattern, flags)
    except re.error as exc:
        return f"Invalid pattern: {exc}"
    if mode == "findall":
        matches = compiled.findall(text)
        return f"Matches ({len(matches)}): {matches}"
    if mode == "match":
        m = compiled.match(text)
        return f"Match: {m.group(0)!r} at {m.span()}" if m else "No match at start of text."
    if mode == "search":
        m = compiled.search(text)
        return f"Found: {m.group(0)!r} at {m.span()}" if m else "No match found."
    if mode == "sub":
        result = compiled.sub(replace, text)
        count = len(compiled.findall(text))
        return f"Replaced {count} occurrence(s): {result!r}"
    if mode == "split":
        return f"Split result: {compiled.split(text)}"
    return f"Unknown mode: {mode}"


def demo():
    print("Regex Tester - Demo")
    print("=" * 40)
    cases = [
        (r"\d+", "Order 123 has 45 items", "findall", ""),
        (r"[A-Z][a-z]+", "Hello World from Python", "findall", ""),
        (r"\b\w+@\w+\.\w+\b", "Contact me at shabd@example.com today", "search", ""),
        (r"\s+", "too   much   space", "sub", " "),
        (r"[,;]", "apple,banana;cherry", "split", ""),
    ]
    for pattern, text, mode, replace in cases:
        print(f"\nPattern: {pattern!r}  Mode: {mode}")
        print(f"Text:    {text!r}")
        print(f"Result:  {run_regex(pattern, text, mode, replace)}")


def main():
    parser = argparse.ArgumentParser(description="Test regular expressions against text.")
    parser.add_argument("--pattern", "-p", help="Regular expression pattern")
    parser.add_argument("--text", "-t", default="", help="Text to test against")
    parser.add_argument("--mode", "-m", default="findall",
                        choices=["findall", "match", "search", "sub", "split"],
                        help="Operation mode (default: findall)")
    parser.add_argument("--replace", "-r", default="", help="Replacement text for sub mode")
    parser.add_argument("--ignore-case", "-i", action="store_true", help="Case-insensitive matching")
    args = parser.parse_args()

    if not args.pattern:
        demo()
        return
    flags = re.IGNORECASE if args.ignore_case else 0
    print(run_regex(args.pattern, args.text, args.mode, args.replace, flags))


if __name__ == "__main__":
    main()
