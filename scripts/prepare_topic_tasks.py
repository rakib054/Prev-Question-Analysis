import json
from pathlib import Path
import pypdf

ROOT = Path(__file__).resolve().parent.parent
DATA_QUESTIONS = ROOT / "data" / "questions" / "algo.json"
DATA_TOPICS = ROOT / "data" / "topics" / "algo.json"
TASKS_DIR = ROOT / "data" / "tasks" / "algo"
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"

TASKS_DIR.mkdir(parents=True, exist_ok=True)
SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)

PDF_UPLOADS = Path(r"C:\Users\User\.gemini\antigravity\brain\1d7467b2-bb94-47e2-9496-6f7af0ca48b5\.user_uploaded")

PDF_MAP = {
    1: PDF_UPLOADS / "media_1795448662109_e7d8edc2.pdf",
    2: PDF_UPLOADS / "media_1795448662110_7fb959c3.pdf",
    3: PDF_UPLOADS / "media_1795448662110_d4a83af2.pdf",
    4: PDF_UPLOADS / "media_1795448662113_330c425b.pdf",
    5: PDF_UPLOADS / "media_1795448662113_d4e484b6.pdf",
    6: PDF_UPLOADS / "media_1795448662115_40921930.pdf",
    7: PDF_UPLOADS / "media_1795448662117_07a238e0.pdf",
    8: PDF_UPLOADS / "media_1795448662114_7550a1a2.pdf",
    9: PDF_UPLOADS / "media_1795448662118_23f572f3.pdf",
    10: PDF_UPLOADS / "media_1795448662116_d5c20c62.pdf",
    11: PDF_UPLOADS / "media_1795448662116_0f02d3ee.pdf",
}

NIHAL_PDF = PDF_UPLOADS / "media_1795448862013_b71c4569.pdf"

# Page ranges in Nihal Sir notes (1-indexed)
NIHAL_PAGES = {
    12: (1, 6),    # Divide and Conquer
    13: (7, 15),   # Greedy & Huffman
    14: (16, 32),  # Dynamic Programming
    15: (33, 37),  # Backtracking
    16: (38, 42),  # Branch & Bound
    17: (43, 46),  # Graph & SCC / Flow intro
    18: (43, 46),  # Shortest paths / Flow
    19: (43, 47),  # Network Flow & Matching
    20: (48, 62),  # Approximation & Randomized
    21: (1, 62),   # Hashing
}

def extract_pdf_text(pdf_path, page_range=None):
    if not pdf_path.exists():
        return ""
    try:
        reader = pypdf.PdfReader(str(pdf_path))
        num_pages = len(reader.pages)
        if page_range:
            start_p, end_p = page_range
            pages_to_read = range(max(0, start_p - 1), min(num_pages, end_p))
        else:
            pages_to_read = range(num_pages)
        
        extracted = []
        for p in pages_to_read:
            t = reader.pages[p].extract_text()
            if t:
                extracted.append(f"--- Page {p+1} ---\n{t.strip()}")
        return "\n\n".join(extracted)
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""

def main():
    with open(DATA_TOPICS, "r", encoding="utf-8") as f:
        topics_data = json.load(f)
    
    with open(DATA_QUESTIONS, "r", encoding="utf-8") as f:
        questions_data = json.load(f)
    
    questions = questions_data.get("questions", [])
    
    # Flatten topics
    all_topics = []
    idx = 1
    for lec in topics_data.get("lectures", []):
        for top in lec.get("topics", []):
            top["topic_id"] = idx
            top["lecture_id"] = lec["lecture"]
            top["lecture_title"] = lec["title"]
            all_topics.append(top)
            idx += 1
            
    print(f"Total topics: {len(all_topics)}")
    
    for top in all_topics:
        t_id = top["topic_id"]
        kw = top["keyword"]
        t_name = top["name"]
        
        # Filter questions
        t_questions = [q for q in questions if kw in q.get("keywords", [])]
        
        # Extract reference text
        if t_id <= 11:
            ref_pdf = PDF_MAP.get(t_id)
            ref_text = extract_pdf_text(ref_pdf) if ref_pdf else ""
        else:
            pr = NIHAL_PAGES.get(t_id)
            ref_text = extract_pdf_text(NIHAL_PDF, pr)
            
        task_data = {
            "topic_id": t_id,
            "keyword": kw,
            "topic_name": t_name,
            "lecture_id": top["lecture_id"],
            "lecture_title": top["lecture_title"],
            "source_reference": top.get("source_reference", ""),
            "question_count": len(t_questions),
            "questions": t_questions,
            "reference_text_snippet": ref_text[:12000] # First ~12k chars for context
        }
        
        task_file = TASKS_DIR / f"topic_{t_id:02d}.json"
        with open(task_file, "w", encoding="utf-8") as f:
            json.dump(task_data, f, indent=2, ensure_ascii=False)
            
        print(f"Prepared Topic {t_id:02d} ({kw}): {len(t_questions)} questions -> {task_file.name}")

if __name__ == "__main__":
    main()
