import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "questions"
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"
ALGO_JSON = DATA_DIR / "algo.json"

def validate_katex(text):
    errors = []
    # Check for unclosed $ inline math
    # Ignore escaped \$
    cleaned = re.sub(r'\\\$', '', text)
    # Check $$ blocks
    double_dollar_count = cleaned.count('$$')
    if double_dollar_count % 2 != 0:
        errors.append("Unclosed $$ math block")
    
    # Remove $$ blocks to check single $
    cleaned_no_double = re.sub(r'\$\$.*?\$\$', '', cleaned, flags=re.DOTALL)
    single_dollar_count = cleaned_no_double.count('$')
    if single_dollar_count % 2 != 0:
        errors.append(f"Odd number of single $ delimiters ({single_dollar_count})")
        
    return errors

def validate_all():
    solution_files = sorted(SOLUTIONS_DIR.glob("topic_*.json"))
    total_q = 0
    total_errors = 0
    
    for f in solution_files:
        try:
            with open(f, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            sols = data.get("solutions", {})
            for qid, text in sols.items():
                total_q += 1
                if not text.strip():
                    print(f"[-] {f.name} {qid}: Empty solution")
                    total_errors += 1
                    continue
                errs = validate_katex(text)
                if errs:
                    print(f"[!] {f.name} {qid}: KaTeX issues: {errs}")
                    total_errors += len(errs)
        except Exception as e:
            print(f"[Error reading {f.name}]: {e}")
            total_errors += 1
            
    print(f"\nValidation complete: {total_q} solutions validated with {total_errors} errors/warnings.")
    return total_errors

if __name__ == "__main__":
    validate_all()
