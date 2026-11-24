import os
import sys
import json
import zipfile
import re
import xml.etree.ElementTree as ET

DOCX_PATH = r"C:\Users\User\.gemini\antigravity\brain\1d7467b2-bb94-47e2-9496-6f7af0ca48b5\.user_uploaded\media_1795446703980_c7bc106e.docx"
JSON_PATH = r"C:\Users\User\.gemini\antigravity\brain\1d7467b2-bb94-47e2-9496-6f7af0ca48b5\.user_uploaded\media_1795446703997_8551c394.json"

def main():
    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        doc_xml = z.read("word/document.xml")
        rels_xml = z.read("word/_rels/document.xml.rels")

    rels_tree = ET.fromstring(rels_xml)
    rel_map = {rel.attrib.get("Id"): rel.attrib.get("Target") for rel in rels_tree if "Target" in rel.attrib}

    tree = ET.fromstring(doc_xml)
    body = tree.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body")

    cur_year = None
    cur_sec = None
    cur_set = None
    cur_qno = None

    image_mappings = []

    # Iterate over child elements of body
    for elem in body:
        text = "".join(elem.itertext()).strip()

        # Check for year heading e.g. exactly '2024', '2023', etc.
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

        # Check for images in this element
        blips = elem.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/main}blip")
        if blips:
            for b in blips:
                rId = b.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
                target = rel_map.get(rId)
                image_mappings.append({
                    "year": cur_year,
                    "section": cur_sec,
                    "set": cur_set,
                    "qpart": cur_qno,
                    "image": target,
                    "preceding_text": text[:80]
                })

    print(f"Total image occurrences found: {len(image_mappings)}")
    by_year = {}
    for im in image_mappings:
        by_year.setdefault(im["year"], []).append(im)

    for y in sorted(by_year.keys(), reverse=True):
        print(f"Year {y}: {len(by_year[y])} images")
        for im in by_year[y]:
            print(f"   Sec {im['section']} Set {im['set']} ({im['qpart']}) -> {im['image']}")

if __name__ == "__main__":
    main()
