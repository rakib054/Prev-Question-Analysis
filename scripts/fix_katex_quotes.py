import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"

def fix_solutions():
    # 1. topic_08
    t8_path = SOLUTIONS_DIR / "topic_08.json"
    if t8_path.exists():
        with open(t8_path, "r", encoding="utf-8") as f:
            t8 = json.load(f)
        
        if "algo-2019-q8b" in t8["solutions"]:
            s = t8["solutions"]["algo-2019-q8b"]
            s = re.sub(
                r'\$\$\\text\{\\"The Halting Problem is an NP-hard problem that is not in NP\.\\"\}\$\$',
                r'> **“The Halting Problem is an NP-hard problem that is not in NP.”**',
                s
            )
            s = re.sub(
                r'\\text\{\\"The Halting Problem is an NP-hard problem that is not in NP\.\\"\}',
                r'> **“The Halting Problem is an NP-hard problem that is not in NP.”**',
                s
            )
            t8["solutions"]["algo-2019-q8b"] = s
            print("Fixed algo-2019-q8b in topic_08.json")
            
        if "algo-2017-q7b" in t8["solutions"]:
            s = t8["solutions"]["algo-2017-q7b"]
            for target in [
                r'$$\text{\"All P problems are always NP\"} \quad \iff \quad \mathbf{P \subseteq NP}$$',
                r'$$\text{"All P problems are always NP"} \quad \iff \quad \mathbf{P \subseteq NP}$$',
                r'\text{\"All P problems are always NP\"}'
            ]:
                if target in s:
                    s = s.replace(target, '> **“All P problems are always NP”** $\\iff \\mathbf{P \\subseteq NP}$')
            t8["solutions"]["algo-2017-q7b"] = s
            print("Fixed algo-2017-q7b in topic_08.json")
            
        if "algo-2024-q2a" in t8["solutions"]:
            s = t8["solutions"]["algo-2024-q2a"]
            s = s.replace(
                r"$$\text{The Boolean Satisfiability Problem (SAT) is NP-Complete.}$$",
                r"> **The Boolean Satisfiability Problem (SAT) is NP-Complete.**"
            )
            t8["solutions"]["algo-2024-q2a"] = s
            print("Fixed algo-2024-q2a in topic_08.json")
            
        with open(t8_path, "w", encoding="utf-8") as f:
            json.dump(t8, f, indent=2, ensure_ascii=False)
            
    # 2. topic_04
    t4_path = SOLUTIONS_DIR / "topic_04.json"
    if t4_path.exists():
        with open(t4_path, "r", encoding="utf-8") as f:
            t4 = json.load(f)
        if "algo-2018-q2a" in t4["solutions"]:
            s = t4["solutions"]["algo-2018-q2a"]
            s = s.replace(
                r'$$\text{"It tells us: The algorithm will take at least this much time — best-case guaranteed growth."}$$',
                r'> *“It tells us: The algorithm will take at least this much time — best-case guaranteed growth.”*'
            )
            t4["solutions"]["algo-2018-q2a"] = s
            print("Fixed algo-2018-q2a in topic_04.json")
            with open(t4_path, "w", encoding="utf-8") as f:
                json.dump(t4, f, indent=2, ensure_ascii=False)
                
    # 3. topic_07
    t7_path = SOLUTIONS_DIR / "topic_07.json"
    if t7_path.exists():
        with open(t7_path, "r", encoding="utf-8") as f:
            t7 = json.load(f)
        if "algo-2024-q4d" in t7["solutions"]:
            s = t7["solutions"]["algo-2024-q4d"]
            s = s.replace(
                r'$$\text{"Is } x_i < x_j \text{?"} \quad \text{or} \quad \text{"Is } x_i > x_j \text{?"}$$',
                r'$$\text{Is } x_i < x_j \text{?} \quad \text{or} \quad \text{Is } x_i > x_j \text{?}$$'
            )
            t7["solutions"]["algo-2024-q4d"] = s
            print("Fixed algo-2024-q4d in topic_07.json")
            with open(t7_path, "w", encoding="utf-8") as f:
                json.dump(t7, f, indent=2, ensure_ascii=False)
                
    # 4. topic_20
    t20_path = SOLUTIONS_DIR / "topic_20.json"
    if t20_path.exists():
        with open(t20_path, "r", encoding="utf-8") as f:
            t20 = json.load(f)
        if "algo-2021-q7c" in t20["solutions"]:
            s = t20["solutions"]["algo-2021-q7c"]
            s = s.replace(
                r'$$\text{"First-fit finds a 2-OPT solution."}$$',
                r'> **“First-fit finds a 2-OPT solution.”**'
            )
            t20["solutions"]["algo-2021-q7c"] = s
            print("Fixed algo-2021-q7c in topic_20.json")
            with open(t20_path, "w", encoding="utf-8") as f:
                json.dump(t20, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    fix_solutions()
