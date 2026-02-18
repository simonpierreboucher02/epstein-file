#!/usr/bin/env python3
"""
Fast entity extraction using regex patterns + known persons list.
Much faster than NLTK NER for this specific use case.
"""

import json
import os
import re
from collections import Counter, defaultdict
from itertools import combinations

OCR_DIR = "/Users/simon-pierreboucher/Desktop/epstein-file/ocr-output"
OUTPUT_DIR = "/Users/simon-pierreboucher/Desktop/epstein-file/app/public"

# Comprehensive list of known persons in Epstein documents
KNOWN_PERSONS = [
    # Core figures
    "Jeffrey Epstein", "Ghislaine Maxwell", "Virginia Roberts", "Virginia Giuffre",
    # Legal
    "Alan Dershowitz", "Kenneth Starr", "Alexander Acosta", "Jay Lefkowitz",
    "Robert Mueller", "James Comey", "Darren Indyke", "Richard Kahn",
    # Political
    "Bill Clinton", "Hillary Clinton", "Donald Trump", "Bill Richardson",
    "George Mitchell", "Ehud Barak", "Tony Blair",
    # Royalty
    "Prince Andrew",
    # Business
    "Les Wexner", "Leon Black", "Jes Staley", "Glenn Dubin", "Eva Dubin",
    "Tom Pritzker", "Bill Gates", "Leslie Wexner",
    # Associates/Staff
    "Sarah Kellen", "Nadia Marcinkova", "Adriana Ross", "Lesley Groff",
    "Jean-Luc Brunel", "Emmy Taylor", "Caren Casey", "Igor Zinoviev",
    "Alfredo Rodriguez", "Juan Alessi", "Haley Robson", "Tony Figueroa",
    "Mark Epstein",
    # Victims/Witnesses
    "Maria Farmer", "Annie Farmer", "Courtney Wild", "Michelle Licata",
    "Katie Johnson", "Johanna Sjoberg", "Carolyn Andriano",
    "Jennifer Araoz",
    # Celebrity
    "Kevin Spacey", "Woody Allen", "Naomi Campbell", "David Copperfield",
    "Chris Tucker", "Stephen Hawking", "Marvin Minsky", "Henry Kissinger",
    "Peter Mandelson", "Larry Summers",
    # Lawyers
    "Brad Edwards", "Paul Cassell", "David Boies", "Sigrid McCawley",
    "Jack Scarola", "Mike Cernovich", "Brett Kavanaugh",
    # Judges
    "Robert Sweet", "Loretta Preska", "Kenneth Marra",
    # Investigators/Journalists
    "Julie Brown", "Vicky Ward", "Michael Reiter",
    # Others frequently mentioned
    "Nadia Bjorlin", "Clare Hazell", "Shelley Lewis",
    "Peter Listerman", "Cindy Lopez", "Maximilia Cordero",
]

# Normalize names (map variants to canonical form)
NAME_NORMALIZE = {
    "Virginia Roberts": "Virginia Roberts Giuffre",
    "Virginia Giuffre": "Virginia Roberts Giuffre",
    "Leslie Wexner": "Les Wexner",
    "Jennifer Araoz": "Jennifer Araoz",
    "Carolyn Andriano": "Carolyn Andriano",
}

# Also try to find capitalized name patterns (First Last)
NAME_PATTERN = re.compile(r'\b([A-Z][a-z]{2,15}\s+(?:(?:de|von|van|del|la|le)\s+)?[A-Z][a-z]{2,20})\b')

# Words that look like names but aren't
BLACKLIST = {
    "United States", "New York", "Palm Beach", "Southern District",
    "Virgin Islands", "Little Saint", "Saint James", "St James",
    "Eastern District", "Western District", "Northern District",
    "Supreme Court", "District Court", "Circuit Court",
    "Grand Jury", "Special Master", "General Counsel",
    "Private Island", "Sexual Abuse", "Human Trafficking",
    "Federal Bureau", "Central Intelligence", "Secret Service",
    "Public Health", "Attorney General", "National Security",
    "White House", "Air Force", "First Lady", "Third Party",
    "Good Morning", "Good Evening", "Dear Sir", "Dear Madam",
    "Black Book", "Flight Log", "Court Order", "Case Number",
    "Bail Memo", "Plea Deal", "Plea Agreement",
    "January February", "March April", "June July",
    "August September", "October November",
    "Monday Tuesday", "Wednesday Thursday", "Friday Saturday",
    "Thank You", "Yours Truly", "Dear Judge",
    "Florida Bar", "American Airlines", "Deutsche Bank",
    "La Times", "Le Monde",
    # False positives from OCR/legal docs
    "Jane Doe", "John Doe", "State Attorney", "Pro Hac",
    "West Palm", "Protective Order", "Document Type",
    "Page Total", "Amount Forward", "Work Product",
    "Confidential Page", "Attorney Client", "Avenue Denver",
    "Ross Gow", "Pro Hac Vice", "Hac Vice",
    "Date Amount", "Total Amount", "Check Date",
    "Doe Plaintiff", "Doe Defendant", "Balance Forward",
    "Credit Card", "Wire Transfer", "Real Estate",
    "Tax Return", "Trust Account", "Power Attorney",
    "Managing Director", "Vice President", "Chief Executive",
    "General Partner", "Limited Partner", "Board Directors",
    "Annual Report", "Financial Statement", "Bank Account",
    "Social Security", "Birth Certificate", "Death Certificate",
    "Law Enforcement", "Non Prosecution", "Grand Jury",
    "Sealed Exhibit", "Sealed Document", "Redacted Name",
    "Exhibit List", "Witness List", "Motion Dismiss",
    "Summary Judgment", "Default Judgment", "Final Judgment",
    "South Florida", "North Carolina", "South Carolina",
    "San Francisco", "Los Angeles", "Las Vegas",
    "Little Black", "Blue Water", "Black Water",
}


def extract_persons(text: str, doc_name: str) -> Counter:
    """Extract person mentions from text using multiple methods."""
    counts = Counter()

    # Method 1: Known persons (exact match, case-insensitive)
    text_lower = text.lower()
    for person in KNOWN_PERSONS:
        person_lower = person.lower()
        n = text_lower.count(person_lower)
        if n > 0:
            canonical = NAME_NORMALIZE.get(person, person)
            counts[canonical] += n

    # Method 2: Regex pattern matching for capitalized names
    # Clean text: remove line breaks within "names" caused by OCR
    clean_text = re.sub(r'\n+', ' ', text)
    for match in NAME_PATTERN.finditer(clean_text):
        name = match.group(1).strip()
        if name in BLACKLIST:
            continue
        if len(name) < 5:
            continue
        # Filter legal/document jargon patterns
        junk_words = {'the', 'court', 'filed', 'under', 'civil', 'case',
                      'all', 'documents', 'sealed', 'order', 'motion',
                      'page', 'total', 'amount', 'date', 'check', 'wire',
                      'balance', 'credit', 'real', 'tax', 'trust', 'power',
                      'managing', 'vice', 'chief', 'general', 'limited',
                      'board', 'annual', 'financial', 'bank', 'social',
                      'birth', 'death', 'law', 'non', 'exhibit', 'witness',
                      'summary', 'default', 'final', 'confidential', 'attorney',
                      'work', 'product', 'las', 'olas', 'boies', 'schiller',
                      'new', 'mexico', 'notary', 'public', 'fort', 'lauderdale',
                      'plaintiff', 'defendant', 'miami', 'herald', 'first',
                      'last', 'name', 'port', 'crossing', 'referral', 'reason',
                      'information', 'menninger', 'decl', 'declaration',
                      'street', 'avenue', 'boulevard', 'road', 'drive',
                      'north', 'south', 'east', 'west', 'county', 'state',
                      'federal', 'national', 'international', 'local',
                      'pursuant', 'amended', 'complaint', 'affidavit',
                      'certificate', 'service', 'evidence', 'testimony',
                      'deposition', 'transcript', 'paragraph', 'section',
                      'article', 'chapter', 'title', 'schedule', 'appendix',
                      'miscellaneous', 'info', 'rue', 'notre', 'agren',
                      'document', 'number', 'privilege', 'log', 'passenger',
                      'minor', 'victim', 'dep', 'det', 'detective',
                      'palm', 'beach', 'york', 'city', 'island', 'islands',
                      'undisputed', 'fact', 'fifth', 'amendment', 'victims',
                      'refuse', 'second', 'circuit', 'discovery', 'requests',
                      'southern', 'reporting', 'reporting', 'privilege',
                      'objection', 'response', 'request', 'production',
                      'interrogatory', 'admission', 'stipulation',
                      'memorandum', 'opposition', 'reply', 'brief',
                      'hearing', 'trial', 'proceeding', 'conference',
                      'recusal', 'redacted', 'sealed', 'unsealed',
                      'certain', 'specific', 'material', 'subject',
                      'related', 'relevant', 'additional', 'original',
                      'model', 'aircraft', 'make', 'type', 'registration',
                      'owner', 'operator', 'pilot', 'departure', 'arrival',
                      'flight', 'route', 'cargo', 'crew', 'clearance',
                      'customs', 'immigration', 'inspection', 'entry',
                      'land', 'air', 'sea', 'domestic', 'foreign'}
        name_words = set(w.lower() for w in name.split())
        if name_words & junk_words:
            continue
        # Check it's not already a known person (avoid double counting)
        name_lower = name.lower()
        already_known = any(name_lower in kp.lower() or kp.lower() in name_lower
                          for kp in KNOWN_PERSONS)
        if not already_known:
            counts[name] += 1

    return counts


def main():
    person_total = Counter()
    person_docs = defaultdict(set)
    co_occurrences = Counter()
    person_contexts = defaultdict(list)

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
        h = hash(content[:5000] + content[-5000:])
        if h in seen_hashes:
            continue
        seen_hashes.add(h)
        doc_count += 1

        print(f"[{doc_count}/{total}] {filename[:70]}...", flush=True)

        # Extract
        doc_counts = extract_persons(content, filename)

        # Aggregate
        doc_persons = set()
        for name, count in doc_counts.items():
            person_total[name] += count
            person_docs[name].add(filename)
            doc_persons.add(name)

            # Context snippet
            if len(person_contexts[name]) < 3:
                # Find occurrence in text
                idx = content.lower().find(name.lower())
                if idx >= 0:
                    start = max(0, idx - 120)
                    end = min(len(content), idx + len(name) + 200)
                    snippet = content[start:end].replace('\n', ' ').strip()
                    person_contexts[name].append({
                        "doc": filename[:80],
                        "text": snippet[:400],
                    })

        # Co-occurrences (within same document)
        for p1, p2 in combinations(sorted(doc_persons), 2):
            co_occurrences[tuple(sorted([p1, p2]))] += 1

    # Filter: require at least 2 mentions or appear in 2+ docs
    filtered = {name: count for name, count in person_total.items()
                if count >= 2 or len(person_docs[name]) >= 2}

    # Build ranking
    top_persons = sorted(filtered.items(), key=lambda x: -x[1])[:200]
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

    # Network
    top_100_names = {name for name, _ in top_persons[:100]}
    nodes = []
    for name, count in top_persons[:100]:
        nodes.append({
            "id": name,
            "name": name,
            "count": count,
            "docCount": len(person_docs[name]),
        })

    edges = []
    for (p1, p2), weight in co_occurrences.most_common(2000):
        if p1 in top_100_names and p2 in top_100_names and weight >= 1:
            edges.append({
                "source": p1,
                "target": p2,
                "weight": weight,
            })

    network_data = {"nodes": nodes, "links": edges}

    # Save
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(os.path.join(OUTPUT_DIR, "persons-ranking.json"), 'w') as f:
        json.dump(persons_ranking, f, ensure_ascii=False, indent=2)

    with open(os.path.join(OUTPUT_DIR, "network-graph.json"), 'w') as f:
        json.dump(network_data, f, ensure_ascii=False, indent=2)

    print(f"\n{'='*50}")
    print(f"Persons found: {len(filtered)}")
    print(f"Top 20:")
    for name, count in top_persons[:20]:
        print(f"  {count:6d}x  {name} ({len(person_docs[name])} docs)")
    print(f"\nNetwork: {len(nodes)} nodes, {len(edges)} edges")
    print(f"Saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
