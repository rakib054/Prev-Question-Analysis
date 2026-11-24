import os
import sys
import json
import zipfile
import re
import shutil
import xml.etree.ElementTree as ET

DOCX_PATH = r"C:\Users\User\.gemini\antigravity\brain\1d7467b2-bb94-47e2-9496-6f7af0ca48b5\.user_uploaded\media_1795446703980_c7bc106e.docx"
JSON_PATH = r"C:\Users\User\.gemini\antigravity\brain\1d7467b2-bb94-47e2-9496-6f7af0ca48b5\.user_uploaded\media_1795446703997_8551c394.json"

TOPIC_KEYWORDS = {
    1: {"keyword": "#IntroAndParadigms", "name": "Introduction to Algorithms and Algorithmic Paradigms"},
    2: {"keyword": "#MinimumSpanningTree", "name": "Minimum Spanning Tree (Prim's, Kruskal's & Second-Best MST)"},
    3: {"keyword": "#AnalysisOfAlgorithms", "name": "Analysis of Algorithms (Time/Space Complexity & Step Count)"},
    4: {"keyword": "#SolvingRecurrenceRelations", "name": "Solving Recurrence Relations (Substitution, Recursion Tree & Master Theorem)"},
    5: {"keyword": "#AsymptoticNotation", "name": "Asymptotic Notation (Big-O, Theta, Omega)"},
    6: {"keyword": "#AlgebraicSimplification", "name": "Algebraic Simplification, Polynomial Evaluation, Interpolation & Modular Arithmetic"},
    7: {"keyword": "#LowerBoundTheory", "name": "Lower Bound Theory (Decision Trees, Adversary Argument & Tight Bounds)"},
    8: {"keyword": "#P_NP_Nondeterministic", "name": "P, NP, NP-Hard, Nondeterministic Algorithms & Turing Machine"},
    9: {"keyword": "#NP_CompleteProblems", "name": "NP-Complete Problems (SAT, 3-CNF-SAT, Clique, Vertex Cover & Reductions)"},
    10: {"keyword": "#AlgorithmCorrectness", "name": "Algorithm Correctness, Pre-conditions & Loop Invariants"},
    11: {"keyword": "#ParallelAlgorithms", "name": "Introduction to Parallel Algorithms (Speedup, Process Mapping & Prefix Computation)"},
    12: {"keyword": "#DivideAndConquer", "name": "Divide and Conquer Paradigm"},
    13: {"keyword": "#GreedyAndHuffman", "name": "Greedy Method and Huffman Coding"},
    14: {"keyword": "#DynamicProgramming", "name": "Dynamic Programming (0/1 Knapsack, LCS, OBST, Multistage Graph/TSP & Coin Change)"},
    15: {"keyword": "#Backtracking", "name": "Backtracking (N-Queens, Sum of Subsets & m-Coloring)"},
    16: {"keyword": "#BranchAndBound", "name": "Branch and Bound, Least-Cost Search & AND/OR Graphs"},
    17: {"keyword": "#GraphTraversalAndSCC", "name": "Graph Representations, BFS/DFS, Topological Sort & Strongly Connected Components (SCC)"},
    18: {"keyword": "#ShortestPathAlgorithms", "name": "Shortest Path Algorithms (Dijkstra, Bellman-Ford, Floyd-Warshall & Johnson's)"},
    19: {"keyword": "#NetworkFlowAndMatching", "name": "Network Flow (Ford-Fulkerson, Edmonds-Karp, Relabel-to-Front) & Matching"},
    20: {"keyword": "#ApproximationAndRandomized", "name": "Approximation Algorithms, Task/Job-Shop Scheduling & Randomized Algorithms"},
    21: {"keyword": "#Hashing", "name": "Hashing and Collision Resolution"}
}

def infer_type(text):
    low = text.lower()
    if re.search(r'\b(prove|show that|prove that)\b', low):
        return 'proof'
    if re.search(r'\b(design|construct|write an algorithm|formulate)\b', low):
        return 'design'
    if re.search(r'\b(compute|calculate|find the value|evaluate|apply)\b', low):
        return 'calculation'
    if re.search(r'\b(trace|simulate)\b', low):
        return 'simulation'
    if re.search(r'\b(code|function|segment|loop)\b', low):
        return 'code'
    if re.search(r'\b(what is|explain|describe|define|differentiate|distinguish|compare)\b', low):
        return 'theory'
    return 'theory'

def main():
    print("Step 1: Extracting DOCX images...")
    img_dir = os.path.join("images", "algo")
    os.makedirs(img_dir, exist_ok=True)

    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        doc_xml = z.read("word/document.xml")
        rels_xml = z.read("word/_rels/document.xml.rels")
        for item in z.namelist():
            if item.startswith("word/media/"):
                fname = os.path.basename(item)
                with open(os.path.join(img_dir, fname), "wb") as f:
                    f.write(z.read(item))

    rels_tree = ET.fromstring(rels_xml)
    rel_map = {rel.attrib.get("Id"): rel.attrib.get("Target") for rel in rels_tree if "Target" in rel.attrib}
    tree = ET.fromstring(doc_xml)
    body = tree.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body")

    cur_year = None
    cur_sec = None
    cur_set = None
    cur_qno = None
    image_by_question = {}

    for elem in body:
        text = "".join(elem.itertext()).strip()
        if re.match(r"^20\d\d$", text):
            cur_year = int(text)
            cur_sec = None
            cur_set = None
            cur_qno = None
            continue
        m_sec = re.match(r"^SECTION\s+([A-B])$", text, re.I)
        if m_sec:
            cur_sec = m_sec.group(1).upper()
            cur_set = None
            cur_qno = None
            continue
        m_set = re.match(r"^Set\s+(\d+)$", text, re.I)
        if m_set:
            cur_set = int(m_set.group(1))
            cur_qno = None
            continue
        m_q = re.match(r"^\(?([a-d])\)?", text)
        if m_q:
            cur_qno = m_q.group(1).lower()

        blips = elem.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/main}blip")
        if blips:
            for b in blips:
                rId = b.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
                target = rel_map.get(rId)
                src_fname = os.path.basename(target)
                dest_fname = f"algo-{cur_year}-q{cur_set}{cur_qno}.png"
                image_by_question[(cur_year, cur_sec, cur_set, cur_qno)] = dest_fname
                shutil.copy(os.path.join(img_dir, src_fname), os.path.join(img_dir, dest_fname))

    print(f"Mapped {len(image_by_question)} images to specific questions.")

    print("Step 2: Loading source JSON dataset...")
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        src_data = json.load(f)

    # Step 3: Build data/topics/algo.json
    print("Step 3: Generating data/topics/algo.json...")
    lec1_topics = []
    lec2_topics = []

    for t in src_data["topic_summary"]:
        order = t["topic_order"]
        info = TOPIC_KEYWORDS[order]
        t_entry = {
            "keyword": info["keyword"],
            "name": t["topic"],
            "source_reference": t.get("source_reference", "")
        }
        if order <= 11:
            lec1_topics.append(t_entry)
        else:
            lec2_topics.append(t_entry)

    topics_json = {
        "course": "Algorithm Analysis & Design",
        "lectures": [
            {
                "lecture": 1,
                "title": "Shakhawat Sir's Lecture",
                "topics": lec1_topics
            },
            {
                "lecture": 2,
                "title": "Nihal Sir's Lecture",
                "topics": lec2_topics
            }
        ]
    }

    os.makedirs(os.path.join("data", "topics"), exist_ok=True)
    with open(os.path.join("data", "topics", "algo.json"), "w", encoding="utf-8") as f:
        json.dump(topics_json, f, indent=2, ensure_ascii=False)
    print("Wrote data/topics/algo.json.")

    # Step 4: Build data/questions/algo.json
    print("Step 4: Generating data/questions/algo.json...")
    years = sorted(list(set(q["year"] for q in src_data["questions"])), reverse=True)
    exams = []
    for y in years:
        is_covid = (y == 2020)
        exams.append({
            "id": f"algo-{y}",
            "year": y,
            "term": "2nd Year 2nd Term",
            "paper_code": "CSE 2201",
            "duration_hours": 1.5 if is_covid else 3,
            "full_marks": 120 if is_covid else 210,
            "answer_rule": "Any two from each section" if is_covid else "Any three from each section"
        })

    questions_list = []
    for raw in src_data["questions"]:
        y = raw["year"]
        sec = raw["section"].upper()
        s = raw["set"]
        m_part = re.search(r'\(([a-d])\)', raw["question_no"])
        part = m_part.group(1).lower() if m_part else raw["question_no"].strip().lower()
        qid = f"algo-{y}-q{s}{part}"
        topic_order = raw["topic_order"]
        kw = TOPIC_KEYWORDS[topic_order]["keyword"]
        fig_text = (raw.get("figure") or "").strip()

        figures = []
        k = (y, sec, s, part)
        if k in image_by_question:
            img_file = image_by_question[k]
            figures.append({
                "src": f"images/algo/{img_file}",
                "alt": fig_text if fig_text else f"Figure for question {s}({part})",
                "text": fig_text
            })
        elif fig_text:
            figures.append({
                "src": "",
                "alt": fig_text,
                "text": fig_text
            })

        questions_list.append({
            "id": qid,
            "exam_id": f"algo-{y}",
            "section": sec,
            "qno": s,
            "part": part,
            "marks": None,
            "co": None,
            "text": raw["question"].strip(),
            "figures": figures,
            "keywords": [kw],
            "type": infer_type(raw["question"]),
            "repeat_group": None,
            "needs_review": False,
            "review_note": None,
            "solution": ""
        })

    # Sort questions: year descending, set ascending, part ascending
    questions_list.sort(key=lambda q: (-int(q["exam_id"].replace("algo-", "")), q["qno"], q["part"]))

    questions_json = {
        "subject": "algo",
        "exams": exams,
        "questions": questions_list
    }

    os.makedirs(os.path.join("data", "questions"), exist_ok=True)
    with open(os.path.join("data", "questions", "algo.json"), "w", encoding="utf-8") as f:
        json.dump(questions_json, f, indent=2, ensure_ascii=False)
    print(f"Wrote data/questions/algo.json with {len(questions_list)} questions across {len(exams)} exams.")

    # Also write per-year files for merge.py compatibility
    for ex in exams:
        y = ex["year"]
        y_qs = [q for q in questions_list if q["exam_id"] == ex["id"]]
        y_file_content = {
            "subject": "algo",
            "exam": ex,
            "questions": [{k: v for k, v in q.items() if k != "exam_id"} for q in y_qs]
        }
        with open(os.path.join("data", "questions", f"algo-{y}.json"), "w", encoding="utf-8") as f:
            json.dump(y_file_content, f, indent=2, ensure_ascii=False)
    print(f"Wrote {len(exams)} per-year files (algo-2015.json through algo-2024.json).")

    # Step 5: Update data/subjects.json
    print("Step 5: Updating data/subjects.json...")
    with open(os.path.join("data", "subjects.json"), "r", encoding="utf-8") as f:
        subjects = json.load(f)

    # Check if 'algo' already exists
    algo_entry = next((s for s in subjects if s["id"] == "algo"), None)
    if not algo_entry:
        algo_entry = {
            "id": "algo",
            "name": "Algorithm Analysis & Design",
            "codes": ["CSE 2201"],
            "former_codes": [],
            "topics_file": "data/topics/algo.json",
            "questions_file": "data/questions/algo.json"
        }
        subjects.append(algo_entry)
    else:
        algo_entry["name"] = "Algorithm Analysis & Design"
        algo_entry["codes"] = ["CSE 2201"]
        algo_entry["former_codes"] = []
        algo_entry["topics_file"] = "data/topics/algo.json"
        algo_entry["questions_file"] = "data/questions/algo.json"

    with open(os.path.join("data", "subjects.json"), "w", encoding="utf-8") as f:
        json.dump(subjects, f, indent=2, ensure_ascii=False)
    print("Updated data/subjects.json successfully.")

if __name__ == "__main__":
    main()
