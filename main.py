#!/usr/bin/env python3
"""One-Sentence Apology entry: writes one sentence to /output/entry.txt."""

import os

LINE = "I'm sorry I deleted your 3,000-word draft to 'save space' and then proudly showed you the empty folder like I'd done you a favour."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
