# -*- coding: utf-8 -*-
"""
Build complete, verified solutions for Topic 08 (#P_NP_Nondeterministic).
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

# Import parts
import topic_08_sol_part1 as p1
import topic_08_sol_part2 as p2
import topic_08_sol_part3 as p3
import topic_08_sol_part4 as p4
TASKS_FILE = ROOT / "data" / "tasks" / "algo" / "topic_08.json"
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"
OUTPUT_FILE = SOLUTIONS_DIR / "topic_08.json"

def validate_katex(text):
    errors = []
    cleaned = re.sub(r'\\\$', '', text)
    double_dollar_count = cleaned.count('$$')
    if double_dollar_count % 2 != 0:
        errors.append("Unclosed $$ math block")
    cleaned_no_double = re.sub(r'\$\$.*?\$\$', '', cleaned, flags=re.DOTALL)
    single_dollar_count = cleaned_no_double.count('$')
    if single_dollar_count % 2 != 0:
        errors.append(f"Odd number of single $ delimiters ({single_dollar_count})")
    return errors

def main():
    solutions = {
        "algo-2024-q2a": p1.sol_2024_q2a,
        "algo-2023-q1c": p1.sol_2023_q1c,
        "algo-2023-q2d": p1.sol_2023_q2d,
        "algo-2022-q7b": p2.sol_2022_q7b,
        "algo-2021-q6a": p2.sol_2021_q6a,
        "algo-2021-q6b": p2.sol_2021_q6b,
        "algo-2021-q8c": p3.sol_2021_q8c,
        "algo-2019-q8a": p3.sol_2019_q8a,
        "algo-2019-q8b": p3.sol_2019_q8b,
        "algo-2017-q7a": p4.sol_2017_q7a,
        "algo-2017-q7b": p4.sol_2017_q7b,
        "algo-2016-q5d": p4.sol_2016_q5d,
    }
    
    # Read task file to verify question ids
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        task_data = json.load(f)
        
    expected_ids = [q["id"] for q in task_data["questions"]]
    print(f"Total expected questions: {len(expected_ids)}")
    
    missing_ids = [qid for qid in expected_ids if qid not in solutions]
    if missing_ids:
        raise ValueError(f"Missing solutions for: {missing_ids}")
        
    extra_ids = [qid for qid in solutions if qid not in expected_ids]
    if extra_ids:
        raise ValueError(f"Extra solutions for: {extra_ids}")
        
    print("[+] All 12 question IDs match task file exactly.")
    
    # Validate KaTeX
    katex_errors = 0
    for qid, sol_text in solutions.items():
        errs = validate_katex(sol_text)
        if errs:
            print(f"[!] {qid} has KaTeX errors: {errs}")
            katex_errors += len(errs)
            
    if katex_errors > 0:
        raise ValueError(f"Total KaTeX errors found: {katex_errors}")
    print("[+] All solutions passed KaTeX validation with 0 errors.")
    
    # Construct output payload
    output_data = {
        "topic_id": 8,
        "keyword": "#P_NP_Nondeterministic",
        "solutions": solutions
    }
    
    # Write to OUTPUT_FILE
    SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
        
    print(f"[+] Successfully wrote {OUTPUT_FILE} ({len(solutions)} solutions).")

if __name__ == "__main__":
    main()
