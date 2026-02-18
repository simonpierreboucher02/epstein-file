import { useState, useEffect, useCallback, useMemo, useRef } from 'react';
import Fuse from 'fuse.js';
import type {
  DocumentChunk,
  DocumentGroup,
  PersonEntry,
  NetworkData,
  ViewMode,
} from './types';
import { NetworkGraph } from './NetworkGraph';
import './App.css';

const CATEGORIES = [
  'All', '2024 Unsealed Documents', 'Assets', 'Black Book', 'CBP Records',
  'Court Filings', 'DOJ & Legal', 'Dershowitz Documents', 'FBI Reports',
  'Flight Logs', 'Lawsuits', 'Maxwell Documents', 'Notes', 'Plea Deal',
  'Wexner Documents',
];

function escapeHtml(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function highlightText(text: string, query: string): string {
  const escaped = escapeHtml(text);
  if (!query || query.length < 2) return escaped;
  const pattern = query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const regex = new RegExp(`(${pattern})`, 'gi');
  return escaped.replace(regex, '<mark id="match-highlight">$1</mark>');
}

function formatChars(chars: number): string {
  if (chars > 1_000_000) return `${(chars / 1_000_000).toFixed(1)}M chars`;
  if (chars > 1_000) return `${(chars / 1_000).toFixed(0)}K chars`;
  return `${chars} chars`;
}

function App() {
  const [documents, setDocuments] = useState<DocumentChunk[]>([]);
  const [loading, setLoading] = useState(true);
  const [query, setQuery] = useState('');
  const [activeCategory, setActiveCategory] = useState('All');
  const [selectedDoc, setSelectedDoc] = useState<DocumentGroup | null>(null);
  const [selectedChunkIdx, setSelectedChunkIdx] = useState(0);
  const [searchResults, setSearchResults] = useState<DocumentGroup[]>([]);
  const [isSearching, setIsSearching] = useState(false);
  const [stats, setStats] = useState({ docs: 0, chunks: 0, chars: 0 });
  const [viewMode, setViewMode] = useState<ViewMode>('search');
  const [persons, setPersons] = useState<PersonEntry[]>([]);
  const [networkData, setNetworkData] = useState<NetworkData | null>(null);
  const [selectedPerson, setSelectedPerson] = useState<PersonEntry | null>(null);
  const [matchNavIdx, setMatchNavIdx] = useState(0);
  const [matchPages, setMatchPages] = useState<number[]>([]);
  const searchTimeout = useRef<ReturnType<typeof setTimeout>>();
  const fuseRef = useRef<Fuse<DocumentChunk>>();
  const viewerRef = useRef<HTMLDivElement>(null);

  // Load all data
  useEffect(() => {
    Promise.all([
      fetch('/documents.json').then((r) => r.json()),
      fetch('/persons-ranking.json').then((r) => r.json()).catch(() => []),
      fetch('/network-graph.json').then((r) => r.json()).catch(() => ({ nodes: [], links: [] })),
    ]).then(([docs, personsData, network]) => {
      setDocuments(docs);
      setPersons(personsData);
      setNetworkData(network);

      const uniqueDocs = new Set(docs.map((d: DocumentChunk) => d.filename));
      const totalChars = docs.reduce((sum: number, d: DocumentChunk) => sum + d.content.length, 0);
      setStats({ docs: uniqueDocs.size, chunks: docs.length, chars: totalChars });

      fuseRef.current = new Fuse(docs, {
        keys: ['content', 'title'],
        threshold: 0.3,
        includeMatches: true,
        includeScore: true,
        minMatchCharLength: 3,
        ignoreLocation: true,
      });

      setLoading(false);
    });
  }, []);

  const filteredDocuments = useMemo(() => {
    if (activeCategory === 'All') return documents;
    return documents.filter((d) => d.category === activeCategory);
  }, [documents, activeCategory]);

  // Group results by document
  const groupResults = useCallback(
    (results: Fuse.FuseResult<DocumentChunk>[]): DocumentGroup[] => {
      const groups = new Map<string, DocumentGroup>();

      for (const result of results) {
        const { item } = result;
        if (activeCategory !== 'All' && item.category !== activeCategory) continue;

        if (!groups.has(item.filename)) {
          groups.set(item.filename, {
            title: item.title,
            filename: item.filename,
            category: item.category,
            totalChars: item.totalChars,
            matchCount: 0,
            firstMatchPage: item.page,
            chunks: [],
          });
        }

        const group = groups.get(item.filename)!;
        group.matchCount++;
        group.chunks.push({
          item: result.item,
          score: result.score ?? 1,
          matchPages: [result.item.page],
        });
      }

      return Array.from(groups.values()).sort((a, b) => b.matchCount - a.matchCount);
    },
    [activeCategory]
  );

  // Browse mode
  const allDocsGrouped = useMemo((): DocumentGroup[] => {
    const groups = new Map<string, DocumentGroup>();
    for (const doc of filteredDocuments) {
      if (!groups.has(doc.filename)) {
        groups.set(doc.filename, {
          title: doc.title,
          filename: doc.filename,
          category: doc.category,
          totalChars: doc.totalChars,
          matchCount: 0,
          firstMatchPage: 1,
          chunks: [],
        });
      }
    }
    return Array.from(groups.values()).sort((a, b) => a.title.localeCompare(b.title));
  }, [filteredDocuments]);

  // Scroll to first match when content changes
  useEffect(() => {
    if (query.length >= 2 && viewerRef.current) {
      setTimeout(() => {
        const mark = viewerRef.current?.querySelector('mark');
        if (mark) {
          mark.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }, 100);
    }
  }, [selectedChunkIdx, query]);

  // Search
  const doSearch = useCallback(
    (q: string) => {
      if (!q || q.length < 2 || !fuseRef.current) {
        setSearchResults([]);
        setIsSearching(false);
        return;
      }
      setIsSearching(true);
      const results = fuseRef.current.search(q, { limit: 500 });
      setSearchResults(groupResults(results));
      setIsSearching(false);
    },
    [groupResults]
  );

  const handleSearch = useCallback(
    (value: string) => {
      setQuery(value);
      setSelectedDoc(null);
      setViewMode('search');
      if (searchTimeout.current) clearTimeout(searchTimeout.current);
      searchTimeout.current = setTimeout(() => doSearch(value), 300);
    },
    [doSearch]
  );

  // When clicking a document from search results, jump to first match
  const handleDocClick = useCallback(
    (group: DocumentGroup) => {
      const allChunks = documents
        .filter((d) => d.filename === group.filename)
        .sort((a, b) => a.page - b.page);

      // Find pages with matches
      const matchingPages: number[] = [];
      if (query.length >= 2) {
        const lowerQuery = query.toLowerCase();
        allChunks.forEach((chunk, idx) => {
          if (chunk.content.toLowerCase().includes(lowerQuery)) {
            matchingPages.push(idx);
          }
        });
      }

      setSelectedDoc({
        ...group,
        chunks: allChunks.map((c) => ({
          item: c,
          score: 0,
          matchPages: [],
        })),
      });

      setMatchPages(matchingPages);
      setMatchNavIdx(0);

      // Jump to first match page
      if (matchingPages.length > 0) {
        setSelectedChunkIdx(matchingPages[0]);
      } else {
        setSelectedChunkIdx(0);
      }
    },
    [documents, query]
  );

  // Navigate between matches within a document
  const goToNextMatch = useCallback(() => {
    if (matchPages.length === 0) return;
    const next = (matchNavIdx + 1) % matchPages.length;
    setMatchNavIdx(next);
    setSelectedChunkIdx(matchPages[next]);
  }, [matchNavIdx, matchPages]);

  const goToPrevMatch = useCallback(() => {
    if (matchPages.length === 0) return;
    const prev = (matchNavIdx - 1 + matchPages.length) % matchPages.length;
    setMatchNavIdx(prev);
    setSelectedChunkIdx(matchPages[prev]);
  }, [matchNavIdx, matchPages]);

  // Person click -> search for their name
  const handlePersonClick = useCallback(
    (person: PersonEntry) => {
      setSelectedPerson(person);
      setQuery(person.name);
      setViewMode('search');
      setTimeout(() => doSearch(person.name), 100);
    },
    [doSearch]
  );

  const displayResults = query.length >= 2 ? searchResults : allDocsGrouped;

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner" />
        <h2>Loading Epstein Files Index...</h2>
        <p>Parsing documents, persons, and network data...</p>
      </div>
    );
  }

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="header-top">
          <h1>Epstein Files Search Engine</h1>
          <div className="view-tabs">
            <button
              className={viewMode === 'search' ? 'active' : ''}
              onClick={() => setViewMode('search')}
            >
              Search
            </button>
            <button
              className={viewMode === 'persons' ? 'active' : ''}
              onClick={() => setViewMode('persons')}
            >
              Persons ({persons.length})
            </button>
            <button
              className={viewMode === 'network' ? 'active' : ''}
              onClick={() => setViewMode('network')}
            >
              Network
            </button>
          </div>
        </div>
        <p className="stats">
          {stats.docs} documents | {stats.chunks.toLocaleString()} chunks |{' '}
          {formatChars(stats.chars)} | {persons.length} persons identified
        </p>
      </header>

      {/* Search Bar - always visible */}
      <div className="search-bar">
        <input
          type="text"
          placeholder="Search documents... (names, places, dates, keywords)"
          value={query}
          onChange={(e) => handleSearch(e.target.value)}
          autoFocus
        />
        {query && (
          <button className="clear-btn" onClick={() => handleSearch('')}>
            Clear
          </button>
        )}
      </div>

      {/* VIEW: SEARCH */}
      {viewMode === 'search' && (
        <>
          <div className="categories">
            {CATEGORIES.map((cat) => (
              <button
                key={cat}
                className={`cat-btn ${activeCategory === cat ? 'active' : ''}`}
                onClick={() => {
                  setActiveCategory(cat);
                  setSelectedDoc(null);
                  if (query) doSearch(query);
                }}
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="main">
            <div className="results-panel">
              <div className="results-header">
                {query.length >= 2 ? (
                  <span>
                    {isSearching ? 'Searching...' : `${displayResults.length} documents found`}
                  </span>
                ) : (
                  <span>
                    {displayResults.length} documents
                    {activeCategory !== 'All' ? ` in ${activeCategory}` : ''}
                  </span>
                )}
              </div>

              <div className="results-list">
                {displayResults.map((group) => (
                  <div
                    key={group.filename}
                    className={`result-item ${selectedDoc?.filename === group.filename ? 'selected' : ''}`}
                    onClick={() => handleDocClick(group)}
                  >
                    <div className="result-title">{group.title}</div>
                    <div className="result-meta">
                      <span className="result-category">{group.category}</span>
                      <span className="result-size">{formatChars(group.totalChars)}</span>
                      {group.matchCount > 0 && query.length >= 2 && (
                        <span className="result-matches">{group.matchCount} matches</span>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="viewer-panel">
              {selectedDoc ? (
                <>
                  <div className="viewer-header">
                    <h2>{selectedDoc.title}</h2>
                    <div className="viewer-meta">
                      <span>{selectedDoc.category}</span>
                      <span>{formatChars(selectedDoc.totalChars)}</span>
                      <span>
                        Page {selectedChunkIdx + 1} of {selectedDoc.chunks.length}
                      </span>
                    </div>

                    {/* Match navigation */}
                    {matchPages.length > 0 && query.length >= 2 && (
                      <div className="match-nav">
                        <button onClick={goToPrevMatch}>Prev Match</button>
                        <span className="match-counter">
                          Match {matchNavIdx + 1} / {matchPages.length}
                        </span>
                        <button onClick={goToNextMatch}>Next Match</button>
                      </div>
                    )}

                    <div className="viewer-nav">
                      <button
                        disabled={selectedChunkIdx === 0}
                        onClick={() => setSelectedChunkIdx((i) => i - 1)}
                      >
                        Prev Page
                      </button>
                      <input
                        type="range"
                        min={0}
                        max={selectedDoc.chunks.length - 1}
                        value={selectedChunkIdx}
                        onChange={(e) => setSelectedChunkIdx(Number(e.target.value))}
                      />
                      <button
                        disabled={selectedChunkIdx === selectedDoc.chunks.length - 1}
                        onClick={() => setSelectedChunkIdx((i) => i + 1)}
                      >
                        Next Page
                      </button>
                    </div>
                  </div>
                  <div className="viewer-content" ref={viewerRef}>
                    <pre
                      dangerouslySetInnerHTML={{
                        __html: highlightText(
                          selectedDoc.chunks[selectedChunkIdx]?.item.content ?? '',
                          query
                        ),
                      }}
                    />
                  </div>
                </>
              ) : (
                <div className="viewer-empty">
                  <h3>Select a document to view its content</h3>
                  <p>Search results will jump directly to matching sections with highlights.</p>
                  <div className="quick-searches">
                    <h4>Quick searches:</h4>
                    <div className="quick-btns">
                      {['Clinton', 'Prince Andrew', 'Maxwell', 'flight log', 'island', 'massage', 'Dershowitz', 'Wexner', 'Giuffre', 'Trump'].map(
                        (term) => (
                          <button key={term} onClick={() => handleSearch(term)}>
                            {term}
                          </button>
                        )
                      )}
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </>
      )}

      {/* VIEW: PERSONS RANKING */}
      {viewMode === 'persons' && (
        <div className="main">
          <div className="persons-panel">
            <div className="results-header">
              <span>Persons Ranking - {persons.length} identified</span>
            </div>
            <div className="persons-list">
              {persons.map((person) => (
                <div
                  key={person.name}
                  className={`person-item ${selectedPerson?.name === person.name ? 'selected' : ''}`}
                  onClick={() => setSelectedPerson(person)}
                >
                  <div className="person-rank">#{person.rank}</div>
                  <div className="person-info">
                    <div className="person-name">{person.name}</div>
                    <div className="person-meta">
                      <span className="person-count">{person.count} mentions</span>
                      <span className="person-docs">{person.docCount} docs</span>
                    </div>
                  </div>
                  <div className="person-bar">
                    <div
                      className="person-bar-fill"
                      style={{
                        width: `${Math.min(100, (person.count / (persons[0]?.count || 1)) * 100)}%`,
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="person-detail-panel">
            {selectedPerson ? (
              <>
                <div className="person-detail-header">
                  <h2>
                    #{selectedPerson.rank} {selectedPerson.name}
                  </h2>
                  <div className="person-detail-stats">
                    <div className="stat-box">
                      <div className="stat-value">{selectedPerson.count}</div>
                      <div className="stat-label">Mentions</div>
                    </div>
                    <div className="stat-box">
                      <div className="stat-value">{selectedPerson.docCount}</div>
                      <div className="stat-label">Documents</div>
                    </div>
                    <div className="stat-box">
                      <div className="stat-value">
                        {networkData
                          ? networkData.links.filter(
                              (l) =>
                                l.source === selectedPerson.name ||
                                l.target === selectedPerson.name
                            ).length
                          : 0}
                      </div>
                      <div className="stat-label">Connections</div>
                    </div>
                  </div>
                </div>

                {/* Connected persons */}
                <div className="person-connections">
                  <h3>Connected Persons</h3>
                  <div className="connections-list">
                    {networkData &&
                      networkData.links
                        .filter(
                          (l) =>
                            l.source === selectedPerson.name ||
                            l.target === selectedPerson.name
                        )
                        .sort((a, b) => b.weight - a.weight)
                        .map((link) => {
                          const other =
                            link.source === selectedPerson.name
                              ? link.target
                              : link.source;
                          return (
                            <div
                              key={other}
                              className="connection-item"
                              onClick={() => {
                                const p = persons.find((pp) => pp.name === other);
                                if (p) setSelectedPerson(p);
                              }}
                            >
                              <span className="connection-name">{other}</span>
                              <span className="connection-weight">
                                {link.weight} co-occurrences
                              </span>
                            </div>
                          );
                        })}
                  </div>
                </div>

                {/* Context snippets */}
                {selectedPerson.contexts.length > 0 && (
                  <div className="person-contexts">
                    <h3>Context Excerpts</h3>
                    {selectedPerson.contexts.map((ctx, i) => (
                      <div key={i} className="context-snippet">
                        <div className="context-doc">{ctx.doc}</div>
                        <pre
                          dangerouslySetInnerHTML={{
                            __html: highlightText(ctx.text, selectedPerson.name),
                          }}
                        />
                      </div>
                    ))}
                  </div>
                )}

                <button
                  className="search-person-btn"
                  onClick={() => handlePersonClick(selectedPerson)}
                >
                  Search all documents for "{selectedPerson.name}"
                </button>
              </>
            ) : (
              <div className="viewer-empty">
                <h3>Select a person to see details</h3>
                <p>View connections, document appearances, and context excerpts.</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* VIEW: NETWORK */}
      {viewMode === 'network' && (
        <div className="network-container">
          {networkData && networkData.nodes.length > 0 ? (
            <NetworkGraph
              data={networkData}
              onNodeClick={(name) => {
                const p = persons.find((pp) => pp.name === name);
                if (p) {
                  setSelectedPerson(p);
                  setViewMode('persons');
                }
              }}
            />
          ) : (
            <div className="viewer-empty">
              <h3>Network data is loading...</h3>
              <p>Run the NER extraction script to generate person network data.</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default App;
