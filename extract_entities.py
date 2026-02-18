#!/usr/bin/env python3
"""
Extract named entities (persons) from OCR text files using NLTK NER.
Build a network of co-occurring persons and rank by frequency.
"""

import json
import os
import re
from collections import Counter, defaultdict
from itertools import combinations

import nltk
from nltk import ne_chunk, pos_tag, word_tokenize
from nltk.tree import Tree

OCR_DIR = "/Users/simon-pierreboucher/Desktop/epstein-file/ocr-output"
OUTPUT_DIR = "/Users/simon-pierreboucher/Desktop/epstein-file/app/public"

# Known persons to boost detection (common in Epstein docs)
KNOWN_PERSONS = {
    "Jeffrey Epstein", "Ghislaine Maxwell", "Virginia Roberts", "Virginia Giuffre",
    "Alan Dershowitz", "Bill Clinton", "Hillary Clinton", "Donald Trump",
    "Prince Andrew", "Duke of York", "Les Wexner", "Jean-Luc Brunel",
    "Sarah Kellen", "Nadia Marcinkova", "Adriana Ross", "Lesley Groff",
    "Maria Farmer", "Annie Farmer", "Courtney Wild", "Michelle Licata",
    "Katie Johnson", "Johanna Sjoberg", "Haley Robson", "Tony Figueroa",
    "Kevin Spacey", "Bill Richardson", "George Mitchell", "Stephen Hawking",
    "Ehud Barak", "Larry Summers", "Glenn Dubin", "Eva Dubin",
    "Marvin Minsky", "Henry Kissinger", "Woody Allen", "Naomi Campbell",
    "Bill Gates", "Leon Black", "Jes Staley", "Peter Mandelson",
    "Alexander Acosta", "Robert Mueller", "James Comey",
    "David Copperfield", "Chris Tucker", "Tom Pritzker",
    "Emmy Taylor", "Caren Casey", "Igor Zinoviev",
    "Mark Epstein", "Darren Indyke", "Richard Kahn",
    "Brett Kavanaugh", "Kenneth Starr", "Jay Lefkowitz",
    "Alfredo Rodriguez", "Juan Alessi",
}

# Name normalization map
NAME_NORMALIZE = {
    "Virginia Roberts": "Virginia Roberts Giuffre",
    "Virginia Giuffre": "Virginia Roberts Giuffre",
    "Roberts Giuffre": "Virginia Roberts Giuffre",
    "Virginia Roberts Giuffre": "Virginia Roberts Giuffre",
    "Prince Andrew": "Prince Andrew (Duke of York)",
    "Duke of York": "Prince Andrew (Duke of York)",
    "Andrew Albert": "Prince Andrew (Duke of York)",
    "Jeffrey Epstein": "Jeffrey Epstein",
    "Epstein": "Jeffrey Epstein",
    "Ghislaine Maxwell": "Ghislaine Maxwell",
    "Maxwell": "Ghislaine Maxwell",
    "Clinton": "Bill Clinton",
    "Bill Clinton": "Bill Clinton",
    "Hillary Clinton": "Hillary Clinton",
    "Donald Trump": "Donald Trump",
    "Trump": "Donald Trump",
    "Dershowitz": "Alan Dershowitz",
    "Alan Dershowitz": "Alan Dershowitz",
    "Les Wexner": "Les Wexner",
    "Wexner": "Les Wexner",
}

# Words that are NOT persons
BLACKLIST = {
    "United States", "New York", "Palm Beach", "Southern District",
    "Virgin Islands", "Little St", "James Island", "St James",
    "Jeffrey", "Case", "Court", "Judge", "Mr", "Ms", "Mrs",
    "Plaintiff", "Defendant", "FBI", "DOJ", "USA", "State",
    "Department", "Justice", "Attorney", "General", "District",
    "Document", "Exhibit", "Page", "Section", "Article",
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    "Saturday", "Sunday", "Doe", "Jane Doe", "John Doe",
}


def extract_persons_nltk(text: str) -> list[str]:
    """Extract person names using NLTK NER."""
    persons = []
    try:
        sentences = nltk.sent_tokenize(text[:50000])  # Limit for speed
        for sent in sentences:
            tokens = word_tokenize(sent)
            tagged = pos_tag(tokens)
            chunks = ne_chunk(tagged)
            for chunk in chunks:
                if isinstance(chunk, Tree) and chunk.label() == 'PERSON':
                    name = ' '.join(c[0] for c in chunk)
                    if len(name) > 2 and name not in BLACKLIST:
                        persons.append(name)
    except Exception:
        pass
    return persons


def extract_known_persons(text: str) -> list[str]:
    """Extract known persons using pattern matching."""
    found = []
    text_upper = text.upper()
    for person in KNOWN_PERSONS:
        if person.upper() in text_upper:
            # Count occurrences
            count = text_upper.count(person.upper())
            for _ in range(count):
                found.append(person)
    return found


def normalize_name(name: str) -> str | None:
    """Normalize a person name."""
    name = name.strip()

    # Check normalization map
    if name in NAME_NORMALIZE:
        return NAME_NORMALIZE[name]

    # Check if it's blacklisted
    if name in BLACKLIST:
        return None

    # Filter out single words, very short names, or all caps abbreviations
    if len(name) < 4:
        return None
    if ' ' not in name:
        return None  # Require at least first+last name
    if name.isupper() and len(name) < 10:
        return None

    # Check partial matches in normalize map
    for key, val in NAME_NORMALIZE.items():
        if key in name or name in key:
            return val

    return name


def main():
    person_counts = Counter()
    person_docs = defaultdict(set)  # person -> set of doc filenames
    co_occurrences = Counter()  # (person1, person2) -> count
    person_contexts = defaultdict(list)  # person -> list of context snippets

    seen_hashes = set()
    doc_count = 0

    txt_files = sorted(f for f in os.listdir(OCR_DIR) if f.endswith('.txt'))
    total = len(txt_files)

    for i, txt_file in enumerate(txt_files):
        filepath = os.path.join(OCR_DIR, txt_file)
        filename = txt_file[:-4]

        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()

        # Skip duplicates
        content_hash = hash(content[:5000] + content[-5000:])
        if content_hash in seen_hashes:
            continue
        seen_hashes.add(content_hash)
        doc_count += 1

        print(f"[{doc_count}/{total}] Processing: {filename[:60]}...")

        # Extract persons via both methods
        nltk_persons = extract_persons_nltk(content)
        known_persons = extract_known_persons(content)

        # Combine and normalize
        all_persons_raw = nltk_persons + known_persons
        doc_persons = set()

        for name in all_persons_raw:
            normalized = normalize_name(name)
            if normalized:
                person_counts[normalized] += 1
                person_docs[normalized].add(filename)
                doc_persons.add(normalized)

        # Build co-occurrence network (persons appearing in the same document)
        sorted_persons = sorted(doc_persons)
        for p1, p2 in combinations(sorted_persons, 2):
            if p1 != p2:
                key = tuple(sorted([p1, p2]))
                co_occurrences[key] += 1

        # Extract context snippets for top persons
        for person in doc_persons:
            # Find a context snippet
            idx = content.lower().find(person.lower().split()[0].lower())
            if idx >= 0:
                start = max(0, idx - 100)
                end = min(len(content), idx + 200)
                snippet = content[start:end].replace('\n', ' ').strip()
                if len(person_contexts[person]) < 3:
                    person_contexts[person].append({
                        "doc": filename,
                        "text": snippet,
                    })

    # Build output data
    print("\n=== Building output ===")

    # Top persons ranking
    top_persons = person_counts.most_common(200)
    persons_ranking = []
    for rank, (name, count) in enumerate(top_persons, 1):
        docs = sorted(person_docs[name])
        persons_ranking.append({
            "rank": rank,
            "name": name,
            "count": count,
            "docCount": len(docs),
            "documents": docs[:10],
            "contexts": person_contexts.get(name, [])[:3],
        })

    # Network graph data
    # Nodes = top 100 persons
    top_100_names = {name for name, _ in top_persons[:100]}
    nodes = []
    for name, count in top_persons[:100]:
        nodes.append({
            "id": name,
            "name": name,
            "count": count,
            "docCount": len(person_docs[name]),
        })

    # Edges = co-occurrences between top 100
    edges = []
    for (p1, p2), weight in co_occurrences.most_common(1000):
        if p1 in top_100_names and p2 in top_100_names:
            edges.append({
                "source": p1,
                "target": p2,
                "weight": weight,
            })

    network_data = {
        "nodes": nodes,
        "links": edges,
    }

    # Save files
    ranking_path = os.path.join(OUTPUT_DIR, "persons-ranking.json")
    network_path = os.path.join(OUTPUT_DIR, "network-graph.json")

    with open(ranking_path, 'w', encoding='utf-8') as f:
        json.dump(persons_ranking, f, ensure_ascii=False, indent=2)

    with open(network_path, 'w', encoding='utf-8') as f:
        json.dump(network_data, f, ensure_ascii=False, indent=2)

    print(f"\nPersons found: {len(person_counts)}")
    print(f"Top 10:")
    for name, count in top_persons[:10]:
        print(f"  {count:5d}x  {name} ({len(person_docs[name])} docs)")
    print(f"\nNetwork: {len(nodes)} nodes, {len(edges)} edges")
    print(f"Saved: {ranking_path}")
    print(f"Saved: {network_path}")


if __name__ == "__main__":
    main()
