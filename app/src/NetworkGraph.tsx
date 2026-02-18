import { useRef, useEffect, useCallback, useState } from 'react';
import ForceGraph2D from 'react-force-graph-2d';
import type { NetworkData } from './types';

interface Props {
  data: NetworkData;
  onNodeClick: (name: string) => void;
}

export function NetworkGraph({ data, onNodeClick }: Props) {
  const containerRef = useRef<HTMLDivElement>(null);
  const graphRef = useRef<any>(null);
  const [dimensions, setDimensions] = useState({ width: 800, height: 600 });
  const [highlightNodes, setHighlightNodes] = useState<Set<string>>(new Set());
  const [highlightLinks, setHighlightLinks] = useState<Set<string>>(new Set());
  const [hoverNode, setHoverNode] = useState<string | null>(null);

  useEffect(() => {
    const updateSize = () => {
      if (containerRef.current) {
        setDimensions({
          width: containerRef.current.clientWidth,
          height: containerRef.current.clientHeight,
        });
      }
    };
    updateSize();
    window.addEventListener('resize', updateSize);
    return () => window.removeEventListener('resize', updateSize);
  }, []);

  // Prepare graph data with sizes
  const maxCount = Math.max(...data.nodes.map((n) => n.count), 1);

  const graphData = {
    nodes: data.nodes.map((n) => ({
      id: n.id,
      name: n.name,
      count: n.count,
      docCount: n.docCount,
      val: 2 + (n.count / maxCount) * 20,
    })),
    links: data.links.map((l) => ({
      source: l.source,
      target: l.target,
      weight: l.weight,
    })),
  };

  const handleNodeHover = useCallback(
    (node: any) => {
      const newHighlightNodes = new Set<string>();
      const newHighlightLinks = new Set<string>();

      if (node) {
        newHighlightNodes.add(node.id);
        data.links.forEach((link) => {
          if (link.source === node.id || link.target === node.id) {
            newHighlightNodes.add(link.source);
            newHighlightNodes.add(link.target);
            newHighlightLinks.add(`${link.source}-${link.target}`);
          }
        });
        setHoverNode(node.id);
      } else {
        setHoverNode(null);
      }

      setHighlightNodes(newHighlightNodes);
      setHighlightLinks(newHighlightLinks);
    },
    [data.links]
  );

  const nodeColor = useCallback(
    (node: any) => {
      if (hoverNode === node.id) return '#ffd700';
      if (highlightNodes.has(node.id)) return '#4a90d9';
      return '#6868a0';
    },
    [highlightNodes, hoverNode]
  );

  const linkColor = useCallback(
    (link: any) => {
      const key = `${typeof link.source === 'object' ? link.source.id : link.source}-${typeof link.target === 'object' ? link.target.id : link.target}`;
      if (highlightLinks.has(key)) return '#4a90d9';
      return 'rgba(100, 100, 160, 0.15)';
    },
    [highlightLinks]
  );

  const linkWidth = useCallback(
    (link: any) => {
      const key = `${typeof link.source === 'object' ? link.source.id : link.source}-${typeof link.target === 'object' ? link.target.id : link.target}`;
      if (highlightLinks.has(key)) return Math.min(link.weight * 0.5, 4);
      return 0.5;
    },
    [highlightLinks]
  );

  const nodeCanvasObject = useCallback(
    (node: any, ctx: CanvasRenderingContext2D, globalScale: number) => {
      const label = node.name;
      const fontSize = Math.max(10 / globalScale, 2);
      const size = node.val || 5;
      const isHighlighted = highlightNodes.has(node.id);
      const isHover = hoverNode === node.id;

      // Draw node
      ctx.beginPath();
      ctx.arc(node.x, node.y, size, 0, 2 * Math.PI);
      ctx.fillStyle = isHover
        ? '#ffd700'
        : isHighlighted
          ? '#4a90d9'
          : `rgba(74, 144, 217, ${0.3 + (node.count / maxCount) * 0.7})`;
      ctx.fill();

      if (isHighlighted || isHover) {
        ctx.strokeStyle = isHover ? '#ffd700' : '#4a90d9';
        ctx.lineWidth = 1.5 / globalScale;
        ctx.stroke();
      }

      // Draw label
      if (globalScale > 0.6 || isHighlighted || size > 8) {
        ctx.font = `${isHighlighted || isHover ? 'bold ' : ''}${fontSize}px monospace`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillStyle = isHover
          ? '#ffd700'
          : isHighlighted
            ? '#e8e8f0'
            : 'rgba(232, 232, 240, 0.7)';
        ctx.fillText(label, node.x, node.y + size + 2);
      }
    },
    [highlightNodes, hoverNode, maxCount]
  );

  return (
    <div ref={containerRef} className="network-graph">
      <div className="network-legend">
        <span>Node size = mention frequency</span>
        <span>Links = document co-occurrence</span>
        <span>Hover to highlight connections</span>
        <span>Click a node for details</span>
      </div>
      <ForceGraph2D
        ref={graphRef}
        graphData={graphData}
        width={dimensions.width}
        height={dimensions.height - 40}
        backgroundColor="#0a0a0f"
        nodeCanvasObject={nodeCanvasObject}
        nodePointerAreaPaint={(node: any, color: string, ctx: CanvasRenderingContext2D) => {
          ctx.beginPath();
          ctx.arc(node.x, node.y, (node.val || 5) + 2, 0, 2 * Math.PI);
          ctx.fillStyle = color;
          ctx.fill();
        }}
        linkColor={linkColor}
        linkWidth={linkWidth}
        onNodeClick={(node: any) => onNodeClick(node.id)}
        onNodeHover={handleNodeHover}
        d3AlphaDecay={0.02}
        d3VelocityDecay={0.3}
        cooldownTicks={200}
        enableNodeDrag
      />
    </div>
  );
}
