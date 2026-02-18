#!/usr/bin/env python3
"""Build a JSON search index from OCR text files."""

import json
import os
import re
from urllib.parse import unquote

OCR_DIR = "/Users/simon-pierreboucher/Desktop/epstein-file/ocr-output"
OUTPUT = "/Users/simon-pierreboucher/Desktop/epstein-file/app/public/documents.json"

CHUNK_SIZE = 3000  # chars per "page" chunk

# Map for readable document titles
TITLE_MAP = {
    "1_23Epstein_20DOJ_20Report": "Epstein DOJ Report (2020)",
    "10_23_20Epstein_20Plea_20Deal": "Epstein Plea Deal (2008)",
    "11_23_20Alan_20Dershowits_20assorted_20documents_20-_202015_2001_20-_20Dershowitz_20Rebuttal": "Dershowitz Rebuttal (2015)",
    "11_23_20Alan_20Dershowits_20assorted_20documents_20-_202015_2001_2005_20-_20Dershowitz_20declaration": "Dershowitz Declaration (2015)",
    "11_23_20Alan_20Dershowits_20assorted_20documents_20-_20dersh_20letter_20to_20dectective": "Dershowitz Letter to Detective",
    "12_23_20Epstein_20deposition_27s_20-_2013_23_20U-S-v-Jeffrey-Epstein-Indictment_202019": "U.S. v. Jeffrey Epstein Indictment (2019)",
    "12_23_20Epstein_20deposition_27s_20-_20Edwards_20vs_20Epstein_20_2B_20attachments": "Edwards vs Epstein + Attachments",
    "14_23_20Epstein_20Bail_20memo": "Epstein Bail Memo (2019)",
    "2_23_20Ghislaine_20Indictment_20_26_20Deposition_20-_202015_2009_2021_20-_20ghislaine_20dep": "Ghislaine Maxwell Deposition (2015)",
    "2_23_20Ghislaine_20Indictment_20_26_20Deposition_20-_202019_2007_2003_20-_20416045095-Jeffrey-Epstein-Records-Unsealed": "Jeffrey Epstein Records Unsealed (2019)",
    "2_23_20Ghislaine_20Indictment_20_26_20Deposition_20-_202020_2007_2002_20-_20Ghislaine_20Indictment": "Ghislaine Maxwell Indictment (2020)",
    "2_23_20Ghislaine_20Indictment_20_26_20Deposition_20-_202020_2007_2030_20-_20bill_20clinton_20mentioned": "Bill Clinton Mentioned Document (2020)",
    "4_23_20Les_20Wexner_20assorted_20documents_20-_201991_2006_2006_20-_2000_23_20Les_20Wexner_20Mob_20Ties_20Shapiro_20Murder_20File": "Les Wexner - Mob Ties Shapiro Murder File (1991)",
    "4_23_20Les_20Wexner_20assorted_20documents_20-_202020_2002_2024_20-_20448792139-Wexner-Foundation-Report": "Wexner Foundation Report (2020)",
    "4_23_20Les_20Wexner_20assorted_20documents_20-_202020_2007_2020_20-_20472133212-Wexner-Letter-to-Dershowitz": "Wexner Letter to Dershowitz (2020)",
    "4_23_20Les_20Wexner_20assorted_20documents_20-_202020_2007_2028_20-_20472133211-Wexner-Letter-to-Judge-Preska": "Wexner Letter to Judge Preska (2020)",
    "6_23_20Epstein_20FBI_20report": "Epstein FBI Report (2017)",
    "7_23_20Epstein_20Flight_20Logs": "Epstein Flight Logs",
    "8_23_20Epstein_20assets": "Epstein Assets (2019)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_201_23_20Jane_20Doe_20vs_20Epstein_202008": "Jane Doe vs Epstein (2008)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_2010_23_20Giuffre-v.-Dershowitz_202019": "Giuffre v. Dershowitz (2019)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_2011_23_20Doe_201_20_26_202vs._20USA_202019": "Doe 1 & 2 vs. USA (2019)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_2012_23_20Miami-Herald_20vs_20Epstein_202018": "Miami Herald vs Epstein (2018)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_2015_23_20Affidavit-of-Maria-Farmer_202019": "Affidavit of Maria Farmer (2019)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_2016_23_20Virginia_20Roberts_20Guiffre_202019": "Virginia Roberts Giuffre Documents (2019)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_202_23_20Jane_20Doe_201_20_26_202_20vs_20US_202014": "Jane Doe 1 & 2 vs US (2014)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_203_23_20Edwards_20vs_20Epstein_20_26_20Rothstein_202015": "Edwards vs Epstein & Rothstein (2015)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_204_23_20Jane_20Doe_20vs_20Trump_20_26_20Epstein_202016": "Jane Doe vs Trump & Epstein (2016)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_205_23_20Katie_20Johnson_20vs_20Trump_202016": "Katie Johnson vs Trump (2016)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_206_23_20Cernovich-Lawsuit-Epstein_202017": "Cernovich Lawsuit - Epstein (2017)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_207_23_20Jane_20Doe_20vs_20Epstein_202018": "Jane Doe vs Epstein (2018)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_208_23_20giuffre-v-maxwell_202018": "Giuffre v. Maxwell (2018)",
    "9_23_20Epstein_20and_20related_20persons_20lawsuits_28Trump_20included_20-_209_23_20Araoz_20vs_20Epstein_202019": "Araoz vs Epstein (2019)",
    "Epstein-Docs": "Epstein Court Documents Collection",
    "Jeffrey_Epstein39s_Little_Black_Book_unredacted": "Jeffrey Epstein's Little Black Book (Unredacted)",
    "epstein-cbp-records-02": "Epstein CBP Records",
    "epstein-documents-1324-943pages": "Epstein Unsealed Documents - 943 Pages (Jan 2024)",
    "flight-logs-maxwell-case": "Flight Logs - Maxwell Case (DOJ)",
    "m3_23Epstein_20Notes_20-_20416214831-Jeff-Epstein-Notes-pdf": "Jeff Epstein Notes",
}

def get_title(filename):
    """Get readable title for a filename."""
    # Try exact match first
    if filename in TITLE_MAP:
        return TITLE_MAP[filename]
    # Try partial match
    for key, val in TITLE_MAP.items():
        if key in filename or filename in key:
            return val
    # Fallback: clean up the filename
    title = unquote(filename.replace('_', ' ').replace('%23', '#').replace('%20', ' '))
    title = re.sub(r'\s+', ' ', title).strip()
    return title

def categorize(filename):
    """Determine document category from filename."""
    fl = filename.lower()
    if 'fbi' in fl:
        return 'FBI Reports'
    if 'flight' in fl:
        return 'Flight Logs'
    if 'ghislaine' in fl or 'maxwell' in fl:
        return 'Maxwell Documents'
    if 'dershowit' in fl or 'dershowitz' in fl:
        return 'Dershowitz Documents'
    if 'wexner' in fl:
        return 'Wexner Documents'
    if any(x in fl for x in ['lawsuit', 'doe', 'giuffre', 'araoz', 'edwards', 'cernovich', 'miami', 'katie']):
        return 'Lawsuits'
    if any(x in fl for x in ['doj', 'indictment', 'bail']):
        return 'DOJ & Legal'
    if 'plea' in fl:
        return 'Plea Deal'
    if 'asset' in fl:
        return 'Assets'
    if 'black' in fl and 'book' in fl:
        return 'Black Book'
    if 'deposition' in fl:
        return 'Depositions'
    if 'note' in fl:
        return 'Notes'
    if 'cbp' in fl:
        return 'CBP Records'
    if 'guardian' in fl or '943' in fl or '1324' in fl:
        return '2024 Unsealed Documents'
    if 'epstein-doc' in fl or 'epstein_doc' in fl:
        return 'Court Filings'
    return 'Other'

documents = []
seen_content_hashes = set()
doc_list = []

for txt_file in sorted(os.listdir(OCR_DIR)):
    if not txt_file.endswith('.txt'):
        continue

    filepath = os.path.join(OCR_DIR, txt_file)
    filename = txt_file[:-4]

    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()

    # Skip near-duplicates
    content_hash = hash(content[:5000] + content[-5000:])
    if content_hash in seen_content_hashes:
        print(f"  Skipping duplicate: {filename}")
        continue
    seen_content_hashes.add(content_hash)

    title = get_title(filename)
    category = categorize(filename)
    total_chars = len(content)

    doc_list.append({
        "title": title,
        "category": category,
        "chars": total_chars,
    })

    # Split into chunks
    page_num = 0
    pos = 0
    while pos < len(content):
        page_num += 1
        chunk = content[pos:pos + CHUNK_SIZE]
        pos += CHUNK_SIZE

        if not chunk.strip():
            continue

        documents.append({
            "id": f"{filename}_p{page_num}",
            "title": title,
            "filename": filename,
            "category": category,
            "page": page_num,
            "totalChars": total_chars,
            "content": chunk,
        })

    print(f"  [{category}] {title} ({page_num} pages, {total_chars:,} chars)")

# Write output
os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
with open(OUTPUT, 'w', encoding='utf-8') as f:
    json.dump(documents, f, ensure_ascii=False)

# Also write a document list (metadata only, no content)
doc_list_path = os.path.join(os.path.dirname(OUTPUT), "doc-list.json")
with open(doc_list_path, 'w', encoding='utf-8') as f:
    json.dump(doc_list, f, ensure_ascii=False, indent=2)

print(f"\n=== Index Built ===")
print(f"Total entries (chunks): {len(documents)}")
print(f"Unique documents: {len(seen_content_hashes)}")
print(f"Categories: {sorted(set(d['category'] for d in doc_list))}")
print(f"Output: {OUTPUT} ({os.path.getsize(OUTPUT) / 1024 / 1024:.1f} MB)")
