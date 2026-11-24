import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "questions"
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"
ALGO_JSON = DATA_DIR / "algo.json"

def get_solution_files():
    return sorted(SOLUTIONS_DIR.glob("topic_*.json"))

def check_progress():
    total_solutions = 0
    topic_status = {}
    for f in get_solution_files():
        try:
            with open(f, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            sols = data.get("solutions", {})
            total_solutions += len(sols)
            topic_status[f.stem] = len(sols)
        except Exception as e:
            topic_status[f.stem] = f"Error: {e}"
    return total_solutions, topic_status

def apply_all_solutions():
    if not ALGO_JSON.exists():
        print(f"Error: {ALGO_JSON} does not exist.")
        return 0
    
    with open(ALGO_JSON, "r", encoding="utf-8") as f:
        master_data = json.load(f)
        
    master_questions = {q["id"]: q for q in master_data.get("questions", [])}
    
    applied = 0
    for f in get_solution_files():
        try:
            with open(f, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            sols = data.get("solutions", {})
            for qid, sol_text in sols.items():
                if qid in master_questions and sol_text.strip():
                    master_questions[qid]["solution"] = sol_text.strip()
                    applied += 1
        except Exception as e:
            print(f"Error reading {f.name}: {e}")
            
    # Save back to algo.json
    with open(ALGO_JSON, "w", encoding="utf-8", newline="\n") as f:
        json.dump(master_data, f, indent=2, ensure_ascii=False)
        f.write("\n")
        
    # Also update per-year files algo-2015.json to algo-2024.json
    for year in range(2015, 2025):
        year_file = DATA_DIR / f"algo-{year}.json"
        if year_file.exists():
            with open(year_file, "r", encoding="utf-8") as f:
                y_data = json.load(f)
            for q in y_data.get("questions", []):
                qid = q.get("id")
                if qid in master_questions and master_questions[qid].get("solution"):
                    q["solution"] = master_questions[qid]["solution"]
            with open(year_file, "w", encoding="utf-8", newline="\n") as f:
                json.dump(y_data, f, indent=2, ensure_ascii=False)
                f.write("\n")
                
    print(f"Applied {applied} solutions to algo.json and yearly files.")
    return applied

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "apply":
        apply_all_solutions()
    else:
        tot, stat = check_progress()
        print(f"Total solutions recorded: {tot}/260")
        for k, v in stat.items():
            print(f"  {k}: {v}")
