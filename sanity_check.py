#!/usr/bin/env python3
"""
Digital Linguistics – Research Readiness Check
Version: 0.1 (Peer-reviewed by nobody)
"""

import sys
import time
import random
from datetime import datetime

def slow_print(text, delay=0.03):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()

def banner():
    print("=" * 68)
    print(" DIGITAL LINGUISTICS – PHD RESEARCH INITIALISATION SCRIPT ")
    print("=" * 68)
    print()

def environment_check():
    slow_print("🔍 Checking research environment...")
    time.sleep(0.5)

    py = sys.version.split()[0]
    slow_print(f"✔ Python detected: {py}")

    if sys.platform.startswith("linux"):
        slow_print("✔ Platform: Linux (good life choices detected)")
    elif sys.platform.startswith("win"):
        slow_print("✔ Platform: Windows (WSL repentance recommended)")
    elif sys.platform.startswith("darwin"):
        slow_print("✔ Platform: macOS (acceptable, slightly smug)")
    else:
        slow_print("✔ Platform: Unknown (interesting, concerning)")

    time.sleep(0.5)

def buzzword_generator():
    buzzwords = [
        "pipeline",
        "infrastructure",
        "annotation",
        "metadata hygiene",
        "reproducibility",
        "interpretability",
        "scalability",
        "benchmark",
        "ground truth",
        "ethical scraping",
        "low-resource language",
        "LLM alignment",
        "token-level analysis"
    ]
    return random.sample(buzzwords, k=5)

def research_diagnostics():
    slow_print("\n📊 Running academic diagnostics...\n")
    time.sleep(0.5)

    slow_print("• Generating theoretical framework...")
    time.sleep(0.6)
    slow_print("  → Framework is sufficiently vague ✔")

    slow_print("• Checking data cleanliness...")
    time.sleep(0.6)
    slow_print("  → Data is messy but defensible ✔")

    slow_print("• Evaluating methodology...")
    time.sleep(0.6)
    slow_print("  → Methodology described as 'exploratory' ✔")

    slow_print("• Validating corpus balance...")
    time.sleep(0.6)
    slow_print("  → Balance questionable, justification pending ✔")

def buzzword_report():
    slow_print("\n📦 Injecting mandatory buzzwords:\n")
    for bw in buzzword_generator():
        slow_print(f"   - {bw}")
        time.sleep(0.2)

def phd_readiness_test():
    slow_print("\n🧪 PhD Readiness Test\n")
    questions = [
        "Have you backed up your data?",
        "Do you know where your data came from?",
        "Can you explain your method without slides?",
        "Is your folder called 'final_final_v3'?",
        "Have you considered that the tool might be wrong?"
    ]

    score = 0
    for q in questions:
        answer = random.choice(["yes", "no", "maybe", "it depends"])
        slow_print(f"• {q} → {answer}")
        if answer in ("yes", "it depends"):
            score += 1
        time.sleep(0.3)

    return score, len(questions)

def final_verdict(score, total):
    slow_print("\n📜 Final Verdict\n")
    time.sleep(0.5)

    if score == total:
        slow_print("✔ You are dangerously confident. This will pass.")
    elif score >= total // 2:
        slow_print("✔ You are appropriately uncertain. Welcome to research.")
    else:
        slow_print("✔ You are confused. Also welcome to research.")

    slow_print("\nRemember:")
    slow_print("• Tools are opinions.")
    slow_print("• Data is political.")
    slow_print("• Reproducibility is kindness.")
    slow_print("• A clean README is a moral document.\n")

def main():
    banner()
    environment_check()
    research_diagnostics()
    buzzword_report()

    score, total = phd_readiness_test()
    final_verdict(score, total)

    slow_print(f"🕰 Timestamp: {datetime.now().isoformat()}")
    slow_print("\nInitialisation complete. You may now pretend to understand your project.\n")

if __name__ == "__main__":
    main()
