# Epstein Files Search Engine

A full-text search engine and network analysis tool built on publicly released Jeffrey Epstein court documents, flight logs, depositions, and related files.

![Documents](https://img.shields.io/badge/Documents-45_PDFs-blue)
![Indexed](https://img.shields.io/badge/Indexed_Chunks-2%2C907-green)
![Persons](https://img.shields.io/badge/Persons_Identified-2%2C181-orange)
![Network](https://img.shields.io/badge/Network-100_nodes_%7C_858_edges-purple)
![OCR](https://img.shields.io/badge/OCR-Tesseract_%2B_Poppler-red)
![Stack](https://img.shields.io/badge/Stack-React_%2B_TypeScript_%2B_Vite-61dafb)
![Data](https://img.shields.io/badge/Data_Size-1.2_GB_PDFs-yellow)
![Categories](https://img.shields.io/badge/Categories-13-lightgrey)

---

## Features

### Full-Text Search
- **2,907 indexed text chunks** from 37 unique documents (duplicates deduplicated)
- Fuzzy search powered by [Fuse.js](https://www.fusejs.io/)
- **Direct navigation to matches** with keyword highlighting
- Match-by-match navigation within documents (Prev/Next Match)
- Filter by 13 document categories

### Person Ranking (NER)
- **2,181 persons identified** using NLP pattern matching + curated knowledge base
- Ranked by mention frequency across all documents
- Per-person stats: mention count, document count, context excerpts
- Click any person to search all their mentions

### Network Graph
- Interactive force-directed graph of **100 top persons** and **858 co-occurrence links**
- Node size proportional to mention frequency
- Hover to highlight connections
- Click nodes to view person details
- Built with [react-force-graph-2d](https://github.com/vasturiano/react-force-graph)

---

## Top 10 Most Mentioned Persons

| Rank | Name | Mentions | Documents |
|------|------|----------|-----------|
| 1 | Jeffrey Epstein | 1,353 | 24 |
| 2 | Ghislaine Maxwell | 975 | 12 |
| 3 | Virginia Roberts Giuffre | 744 | 9 |
| 4 | Sigrid McCawley | 313 | 6 |
| 5 | Prince Andrew | 226 | 8 |
| 6 | Sarah Kellen | 150 | 7 |
| 7 | Alan Dershowitz | 141 | 12 |
| 8 | Sharon Churcher | 110 | 4 |
| 9 | Bill Clinton | 102 | 8 |
| 10 | David Boies | 93 | 5 |

---

## Document Categories

- **2024 Unsealed Documents** - 943-page Jan 2024 court release
- **Assets** - Epstein financial assets documentation
- **Black Book** - Jeffrey Epstein's Little Black Book (unredacted)
- **CBP Records** - Customs and Border Protection records
- **Court Filings** - General court document collections
- **DOJ & Legal** - DOJ reports, indictments, bail memos
- **Dershowitz Documents** - Alan Dershowitz related filings
- **FBI Reports** - FBI investigation reports
- **Flight Logs** - Private aircraft flight logs (Lolita Express)
- **Lawsuits** - Civil lawsuits (Giuffre, Doe, Araoz, etc.)
- **Maxwell Documents** - Ghislaine Maxwell depositions and indictment
- **Notes** - Jeff Epstein personal notes
- **Wexner Documents** - Les Wexner related documents

---

## Data Sources

All documents are from publicly available government and court releases:

| Source | Description |
|--------|-------------|
| [Archive.org - Epstein Case Documents](https://archive.org/details/epsteindocs) | 39 PDFs including DOJ report, depositions, flight logs, lawsuits |
| [DOJ Epstein Library](https://www.justice.gov/epstein) | Official Department of Justice releases |
| [DocumentCloud](https://www.documentcloud.org/documents/6250471-Epstein-Docs/) | Court documents collection |
| [DOJ Flight Logs](https://www.justice.gov/ag/media/1391276/dl) | Flight logs from U.S. v. Maxwell |
| [CBP Records](https://www.cbp.gov/sites/default/files/assets/documents/2023-Mar/Jeffrey%20Epstein%20records%2002.pdf) | Customs and Border Protection records |

---

## Tech Stack

- **Frontend**: React 19 + TypeScript + Vite
- **Search**: Fuse.js (fuzzy full-text search)
- **Network Visualization**: react-force-graph-2d (D3 force simulation)
- **OCR Pipeline**: Tesseract + Poppler (pdftotext) + ocrmypdf
- **NER**: Python regex pattern matching + curated entity database
- **Data**: 45 PDFs (1.2 GB) -> 16 MB OCR text -> 10.8 MB JSON index

---

## Getting Started

### Prerequisites

```bash
brew install tesseract poppler ocrmypdf
```

### Install & Run

```bash
# Install dependencies
cd app && npm install

# Start dev server
npm run dev
```

Open [http://localhost:5173](http://localhost:5173)

### Rebuild Data (optional)

```bash
# Re-run OCR on all PDFs
bash ocr_all.sh

# Rebuild search index
python3 build_index.py

# Re-extract persons & network
python3 extract_entities_fast.py
```

---

## Project Structure

```
epstein-file/
├── app/                          # React/TypeScript application
│   ├── src/
│   │   ├── App.tsx               # Main app with search, persons, network views
│   │   ├── App.css               # Dark theme styling
│   │   ├── NetworkGraph.tsx      # Force-directed network graph component
│   │   └── types.ts              # TypeScript type definitions
│   └── public/
│       ├── documents.json        # Full-text search index (10.8 MB)
│       ├── persons-ranking.json  # Person NER ranking data
│       └── network-graph.json    # Network graph nodes & edges
├── documents/                    # Downloaded PDF documents (1.2 GB)
│   ├── archive-org/              # Archive.org collection
│   ├── court-filings/            # Court filing PDFs
│   ├── flight-logs/              # Flight log PDFs
│   └── other/                    # CBP and other records
├── ocr-output/                   # Extracted text from OCR (16 MB)
├── build_index.py                # JSON search index builder
├── extract_entities_fast.py      # NER person extraction script
├── ocr_all.sh                    # OCR pipeline script
└── README.md
```

---

## Authors

**Simon-Pierre Boucher**
- Email: spbou4@protonmail.com
- Web: [www.spboucher.ai](https://www.spboucher.ai)

**Claude (Anthropic)**
- Co-Author: Claude Opus 4.6 (1M context)
- Role: Architecture, development, OCR pipeline, NER extraction, network analysis

---

## License

This project uses publicly available court documents released by the U.S. Department of Justice and other government agencies. The source code is provided as-is for research and educational purposes.

---

## Disclaimer

This tool is built for research and journalistic purposes using publicly released government documents. It does not make any claims or accusations. All documents are sourced from official public releases by the U.S. Department of Justice, federal courts, and other government agencies.
