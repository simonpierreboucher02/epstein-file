export interface DocumentChunk {
  id: string;
  title: string;
  filename: string;
  category: string;
  page: number;
  totalChars: number;
  content: string;
}

export interface SearchResult {
  item: DocumentChunk;
  score: number;
  matchPages: number[];  // pages that contain matches
}

export interface DocumentGroup {
  title: string;
  filename: string;
  category: string;
  totalChars: number;
  matchCount: number;
  firstMatchPage: number;
  chunks: SearchResult[];
}

export interface PersonEntry {
  rank: number;
  name: string;
  count: number;
  docCount: number;
  documents: string[];
  contexts: Array<{ doc: string; text: string }>;
}

export interface NetworkNode {
  id: string;
  name: string;
  count: number;
  docCount: number;
}

export interface NetworkLink {
  source: string;
  target: string;
  weight: number;
}

export interface NetworkData {
  nodes: NetworkNode[];
  links: NetworkLink[];
}

export type ViewMode = 'search' | 'persons' | 'network';
