<div align="center">

# EPSTEIN FILES SEARCH ENGINE

### Full-Text Search, NER Person Ranking & Interactive Network Analysis
### Built on Publicly Released U.S. Court Documents

<br/>

[![React](https://img.shields.io/badge/React-19-61dafb?style=for-the-badge&logo=react&logoColor=white)](https://react.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.7-3178c6?style=for-the-badge&logo=typescript&logoColor=white)](https://typescriptlang.org)
[![Vite](https://img.shields.io/badge/Vite-7.3-646cff?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev)
[![Python](https://img.shields.io/badge/Python-3.14-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br/>

![Documents](https://img.shields.io/badge/PDF_Documents-45-0077b6?style=flat-square)
![Data Size](https://img.shields.io/badge/Raw_Data-1.2_GB-0096c7?style=flat-square)
![Unique Docs](https://img.shields.io/badge/Unique_Documents-37-00b4d8?style=flat-square)
![Indexed Chunks](https://img.shields.io/badge/Indexed_Chunks-2%2C907-48cae4?style=flat-square)
![OCR Text](https://img.shields.io/badge/OCR_Text-16_MB-90e0ef?style=flat-square)
![JSON Index](https://img.shields.io/badge/Search_Index-10.8_MB-ade8f4?style=flat-square)

![Persons](https://img.shields.io/badge/Persons_Identified-2%2C181-e76f51?style=flat-square)
![Top Persons](https://img.shields.io/badge/Top_Ranked-200-f4a261?style=flat-square)
![Network Nodes](https://img.shields.io/badge/Network_Nodes-100-e9c46a?style=flat-square)
![Network Edges](https://img.shields.io/badge/Network_Edges-858-2a9d8f?style=flat-square)
![Categories](https://img.shields.io/badge/Categories-13-264653?style=flat-square)

![Tesseract](https://img.shields.io/badge/OCR-Tesseract_5.5-red?style=flat-square&logo=google&logoColor=white)
![Poppler](https://img.shields.io/badge/PDF-Poppler_26.02-dc143c?style=flat-square)
![Fuse.js](https://img.shields.io/badge/Search-Fuse.js-ff6b6b?style=flat-square)
![D3](https://img.shields.io/badge/Graph-D3_Force-f9844a?style=flat-square&logo=d3dotjs&logoColor=white)
![NLP](https://img.shields.io/badge/NER-Pattern_Matching_%2B_NLP-f9c74f?style=flat-square)

<br/>

---

</div>

## Overview

A comprehensive investigative research tool that downloads, OCRs, indexes, and provides full-text search across **45 publicly released PDFs** (1.2 GB) related to the Jeffrey Epstein case. The app features **fuzzy search with direct match navigation**, **NLP-based person entity extraction** with ranking, and an **interactive force-directed network graph** showing relationships between identified persons.

> **All data sourced exclusively from official U.S. government releases** (DOJ, federal courts, CBP, FBI).

---

## Key Metrics

<table>
<tr>
<td align="center"><strong>45</strong><br/><sub>PDF Documents</sub></td>
<td align="center"><strong>1.2 GB</strong><br/><sub>Raw Data</sub></td>
<td align="center"><strong>2,907</strong><br/><sub>Indexed Chunks</sub></td>
<td align="center"><strong>16 MB</strong><br/><sub>OCR Text</sub></td>
<td align="center"><strong>2,181</strong><br/><sub>Persons Found</sub></td>
<td align="center"><strong>858</strong><br/><sub>Network Edges</sub></td>
<td align="center"><strong>13</strong><br/><sub>Categories</sub></td>
</tr>
</table>

---

## Features

### Search Engine
![Search](https://img.shields.io/badge/Feature-Full_Text_Search-0077b6?style=flat-square)
![Fuzzy](https://img.shields.io/badge/Fuzzy-Fuse.js-00b4d8?style=flat-square)
![Highlight](https://img.shields.io/badge/Highlight-Match_Navigation-48cae4?style=flat-square)

- **2,907 indexed text chunks** from 37 unique documents (duplicates auto-deduplicated)
- Fuzzy search powered by [Fuse.js](https://www.fusejs.io/) with configurable threshold
- **Direct jump to matching page** when clicking search results
- **Match-by-match navigation** with Prev/Next Match buttons
- Auto-scroll to first highlighted match
- Filter across **13 document categories**
- Quick search buttons for common terms

### Person Ranking (NER)
![NER](https://img.shields.io/badge/Feature-Named_Entity_Recognition-e76f51?style=flat-square)
![Ranking](https://img.shields.io/badge/Ranked-Top_200-f4a261?style=flat-square)
![Contexts](https://img.shields.io/badge/Contexts-Excerpts_Per_Person-e9c46a?style=flat-square)

- **2,181 persons identified** using hybrid NLP: regex pattern matching + curated 80+ person knowledge base
- Ranked by total mention frequency across all documents
- Per-person detail view: mentions, document count, connections count
- **Context excerpts** showing surrounding text for each person
- Click-through to search all documents for any person
- Visual frequency bar chart

### Network Graph
![Graph](https://img.shields.io/badge/Feature-Network_Visualization-2a9d8f?style=flat-square)
![Nodes](https://img.shields.io/badge/Nodes-100-264653?style=flat-square)
![Edges](https://img.shields.io/badge/Edges-858-287271?style=flat-square)

- Interactive **force-directed graph** (D3 physics simulation)
- **100 person nodes** sized by mention frequency
- **858 co-occurrence edges** based on document co-appearance
- Hover to highlight a person's entire connection neighborhood
- Click any node to view full person details
- Smooth zoom, pan, and drag interactions

---

## Top 20 Most Mentioned Persons

| | Name | Mentions | Docs | Category |
|---|------|:--------:|:----:|----------|
| ![#1](https://img.shields.io/badge/1-gold?style=flat-square) | **Jeffrey Epstein** | 1,353 | 24 | Core |
| ![#2](https://img.shields.io/badge/2-silver?style=flat-square) | **Ghislaine Maxwell** | 975 | 12 | Core |
| ![#3](https://img.shields.io/badge/3-cd7f32?style=flat-square) | **Virginia Roberts Giuffre** | 744 | 9 | Victim/Witness |
| ![#4](https://img.shields.io/badge/4-grey?style=flat-square) | Sigrid McCawley | 313 | 6 | Legal |
| ![#5](https://img.shields.io/badge/5-grey?style=flat-square) | Prince Andrew | 226 | 8 | Royalty |
| ![#6](https://img.shields.io/badge/6-grey?style=flat-square) | Sarah Kellen | 150 | 7 | Associate |
| ![#7](https://img.shields.io/badge/7-grey?style=flat-square) | Alan Dershowitz | 141 | 12 | Legal |
| ![#8](https://img.shields.io/badge/8-grey?style=flat-square) | Sharon Churcher | 110 | 4 | Journalist |
| ![#9](https://img.shields.io/badge/9-grey?style=flat-square) | Bill Clinton | 102 | 8 | Political |
| ![#10](https://img.shields.io/badge/10-grey?style=flat-square) | David Boies | 93 | 5 | Legal |
| ![#11](https://img.shields.io/badge/11-grey?style=flat-square) | Emmy Taylor | 70 | 5 | Associate |
| ![#12](https://img.shields.io/badge/12-grey?style=flat-square) | Nadia Marcinkova | 68 | 6 | Associate |
| ![#13](https://img.shields.io/badge/13-grey?style=flat-square) | Juan Alessi | 67 | 5 | Staff |
| ![#14](https://img.shields.io/badge/14-grey?style=flat-square) | Philip Barden | 64 | 4 | Legal |
| ![#15](https://img.shields.io/badge/15-grey?style=flat-square) | Alfredo Rodriguez | 57 | 6 | Staff |
| ![#16](https://img.shields.io/badge/16-grey?style=flat-square) | Brad Edwards | 55 | 8 | Legal |
| ![#17](https://img.shields.io/badge/17-grey?style=flat-square) | Paul Cassell | 55 | 9 | Legal |
| ![#18](https://img.shields.io/badge/18-grey?style=flat-square) | Donald Trump | 54 | 5 | Political |
| ![#19](https://img.shields.io/badge/19-grey?style=flat-square) | Tony Figueroa | 54 | 4 | Associate |
| ![#20](https://img.shields.io/badge/20-grey?style=flat-square) | Les Wexner | 50 | 5 | Business |

---

## Document Categories

| Category | Badge | Description |
|----------|-------|-------------|
| 2024 Unsealed Documents | ![Badge](https://img.shields.io/badge/-943_pages-0077b6?style=flat-square) | January 2024 court-ordered document release |
| Assets | ![Badge](https://img.shields.io/badge/-Financial-0096c7?style=flat-square) | Epstein financial assets documentation |
| Black Book | ![Badge](https://img.shields.io/badge/-Contacts-00b4d8?style=flat-square) | Jeffrey Epstein's Little Black Book (unredacted) |
| CBP Records | ![Badge](https://img.shields.io/badge/-Border-48cae4?style=flat-square) | Customs and Border Protection travel records |
| Court Filings | ![Badge](https://img.shields.io/badge/-Legal-90e0ef?style=flat-square) | General court document collections |
| DOJ & Legal | ![Badge](https://img.shields.io/badge/-Government-e76f51?style=flat-square) | DOJ reports, indictments, bail memos |
| Dershowitz Documents | ![Badge](https://img.shields.io/badge/-Filings-f4a261?style=flat-square) | Alan Dershowitz related legal filings |
| FBI Reports | ![Badge](https://img.shields.io/badge/-Investigation-e9c46a?style=flat-square) | FBI investigation reports |
| Flight Logs | ![Badge](https://img.shields.io/badge/-Travel-2a9d8f?style=flat-square) | Private aircraft flight logs (Lolita Express) |
| Lawsuits | ![Badge](https://img.shields.io/badge/-Civil-264653?style=flat-square) | Civil lawsuits (Giuffre, Doe, Araoz, etc.) |
| Maxwell Documents | ![Badge](https://img.shields.io/badge/-Depositions-6a4c93?style=flat-square) | Ghislaine Maxwell depositions & indictment |
| Notes | ![Badge](https://img.shields.io/badge/-Personal-8ac926?style=flat-square) | Jeff Epstein personal notes |
| Wexner Documents | ![Badge](https://img.shields.io/badge/-Business-ff595e?style=flat-square) | Les Wexner related documents |

---

## Data Pipeline

```
┌─────────────────┐     ┌──────────────┐     ┌────────────────┐     ┌──────────────┐
│   45 PDFs       │────>│  OCR Engine  │────>│  Text Index    │────>│  React App   │
│   (1.2 GB)      │     │  Tesseract   │     │  build_index   │     │  Fuse.js     │
│                 │     │  + Poppler   │     │  .py           │     │  Search      │
└─────────────────┘     └──────────────┘     └────────────────┘     └──────────────┘
                              │                      │
                              v                      v
                        ┌──────────┐          ┌──────────────┐
                        │ 16 MB    │          │ 10.8 MB JSON │
                        │ Raw Text │          │ Search Index │
                        └──────────┘          └──────────────┘
                              │
                              v
                        ┌──────────────┐     ┌──────────────┐
                        │  NER Engine  │────>│  Network      │
                        │  Pattern +   │     │  Graph Data   │
                        │  NLP Match   │     │  100 nodes    │
                        └──────────────┘     │  858 edges    │
                              │               └──────────────┘
                              v
                        ┌──────────────┐
                        │  2,181       │
                        │  Persons     │
                        │  Ranked      │
                        └──────────────┘
```

---

## Data Sources

All documents are from publicly available government and court releases:

| Source | Type | Documents | Badge |
|--------|------|-----------|-------|
| [Archive.org - Epstein Case Documents](https://archive.org/details/epsteindocs) | Court Records | 39 PDFs | ![Source](https://img.shields.io/badge/Archive.org-Official-blue?style=flat-square&logo=internetarchive) |
| [U.S. DOJ Epstein Library](https://www.justice.gov/epstein) | Government | DOJ Releases | ![Source](https://img.shields.io/badge/DOJ-Official-darkblue?style=flat-square) |
| [DocumentCloud](https://www.documentcloud.org/documents/6250471-Epstein-Docs/) | Court Records | Collections | ![Source](https://img.shields.io/badge/DocumentCloud-Public-0077b6?style=flat-square) |
| [DOJ Flight Logs](https://www.justice.gov/ag/media/1391276/dl) | Government | Maxwell Case | ![Source](https://img.shields.io/badge/DOJ-Flight_Logs-003566?style=flat-square) |
| [CBP Records](https://www.cbp.gov/sites/default/files/assets/documents/2023-Mar/Jeffrey%20Epstein%20records%2002.pdf) | Government | Border Records | ![Source](https://img.shields.io/badge/CBP-Records-001d3d?style=flat-square) |
| [Newsweek Documents](https://d.newsweek.com/en/file/468909/jeffrey-epstein-documents-full.pdf) | Media | Court Filings | ![Source](https://img.shields.io/badge/Newsweek-Public-red?style=flat-square) |
| [The Guardian](https://uploads.guim.co.uk/2024/01/04/Final_Epstein_documents.pdf) | Media | 2024 Release | ![Source](https://img.shields.io/badge/Guardian-Public-darkred?style=flat-square) |

---

## Tech Stack

<table>
<tr>
<td align="center"><img src="https://img.shields.io/badge/React-19-61dafb?style=for-the-badge&logo=react&logoColor=white" /><br/><sub>Frontend UI</sub></td>
<td align="center"><img src="https://img.shields.io/badge/TypeScript-5.7-3178c6?style=for-the-badge&logo=typescript&logoColor=white" /><br/><sub>Type Safety</sub></td>
<td align="center"><img src="https://img.shields.io/badge/Vite-7.3-646cff?style=for-the-badge&logo=vite&logoColor=white" /><br/><sub>Build Tool</sub></td>
<td align="center"><img src="https://img.shields.io/badge/Python-3.14-3776ab?style=for-the-badge&logo=python&logoColor=white" /><br/><sub>Data Pipeline</sub></td>
</tr>
<tr>
<td align="center"><img src="https://img.shields.io/badge/Fuse.js-Fuzzy_Search-ff6b6b?style=for-the-badge" /><br/><sub>Search Engine</sub></td>
<td align="center"><img src="https://img.shields.io/badge/D3.js-Force_Graph-f9844a?style=for-the-badge&logo=d3dotjs&logoColor=white" /><br/><sub>Network Viz</sub></td>
<td align="center"><img src="https://img.shields.io/badge/Tesseract-5.5_OCR-red?style=for-the-badge" /><br/><sub>OCR Engine</sub></td>
<td align="center"><img src="https://img.shields.io/badge/Poppler-26.02-dc143c?style=for-the-badge" /><br/><sub>PDF Processing</sub></td>
</tr>
</table>

---

## Getting Started

### Prerequisites

```bash
# macOS
brew install tesseract poppler ocrmypdf

# Node.js 18+
node --version
```

### Install & Run

```bash
# Clone the repository
git clone https://github.com/simonpierreboucher02/epstein-file.git
cd epstein-file

# Install dependencies
cd app && npm install

# Start dev server
npm run dev
```

Open [http://localhost:5173](http://localhost:5173)

### Rebuild Data (optional)

```bash
# 1. Download PDFs (see sources above)
# 2. Run OCR on all PDFs
bash ocr_all.sh

# 3. Build search index from OCR text
python3 build_index.py

# 4. Extract persons & build network graph
python3 extract_entities_fast.py
```

---

## Project Structure

```
epstein-file/
├── app/                             # React/TypeScript application
│   ├── src/
│   │   ├── App.tsx                  # Main app: search, persons, network views
│   │   ├── App.css                  # Dark theme UI styling
│   │   ├── NetworkGraph.tsx         # Force-directed network graph component
│   │   └── types.ts                # TypeScript interfaces
│   └── public/
│       ├── documents.json           # Full-text search index (10.8 MB)
│       ├── persons-ranking.json     # NER person ranking (200 persons)
│       └── network-graph.json       # Network graph (100 nodes, 858 edges)
├── documents/                       # Downloaded PDFs (1.2 GB) [not in git]
│   ├── archive-org/                 # 39 PDFs from Archive.org
│   ├── court-filings/               # Court filing PDFs
│   ├── flight-logs/                 # Flight log PDFs
│   └── other/                       # CBP and other records
├── ocr-output/                      # OCR extracted text (16 MB) [not in git]
├── build_index.py                   # Search index builder (Python)
├── extract_entities_fast.py         # NER + network extraction (Python)
├── ocr_all.sh                       # OCR pipeline (Bash)
└── README.md
```

---

## Authors

<table>
<tr>
<td align="center">
<strong>Simon-Pierre Boucher</strong><br/>
<sub>Lead Author</sub><br/><br/>
<a href="mailto:spbou4@protonmail.com"><img src="https://img.shields.io/badge/Email-spbou4%40protonmail.com-8b5cf6?style=flat-square&logo=protonmail&logoColor=white" /></a><br/>
<a href="https://www.spboucher.ai"><img src="https://img.shields.io/badge/Web-spboucher.ai-0077b6?style=flat-square&logo=safari&logoColor=white" /></a><br/>
<a href="https://github.com/simonpierreboucher02"><img src="https://img.shields.io/badge/GitHub-simonpierreboucher02-181717?style=flat-square&logo=github&logoColor=white" /></a>
</td>
<td align="center">
<strong>Claude (Anthropic)</strong><br/>
<sub>Co-Author</sub><br/><br/>
<img src="https://img.shields.io/badge/Model-Claude_Opus_4.6-cc785c?style=flat-square&logo=anthropic&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Context-1M_tokens-f4a261?style=flat-square" /><br/>
<img src="https://img.shields.io/badge/Role-Architecture_%2B_Dev-2a9d8f?style=flat-square" />
</td>
</tr>
</table>

---

## License

This project uses publicly available court documents released by the U.S. Department of Justice and other government agencies. The source code is provided as-is for research and educational purposes.

---

## Disclaimer

> This tool is built for **research and journalistic purposes** using publicly released government documents. It does not make any claims or accusations. All documents are sourced from official public releases by the U.S. Department of Justice, federal courts, and other government agencies. Names appearing in these documents do not imply guilt or wrongdoing.

---

<div align="center">

**Built with public data for public accountability.**

![Made with](https://img.shields.io/badge/Made_with-React_%2B_Python-61dafb?style=for-the-badge)
![Powered by](https://img.shields.io/badge/Powered_by-Claude_AI-cc785c?style=for-the-badge&logo=anthropic&logoColor=white)
![Data from](https://img.shields.io/badge/Data_from-U.S._DOJ-003566?style=for-the-badge)

</div>
