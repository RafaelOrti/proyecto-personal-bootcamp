import { useRef, useState } from 'react';
import type { Board, CampNode } from '../api';

interface MapCanvasProps {
  board: Board;
  selectedId: string | null;
  onSelect: (id: string) => void;
  onMove: (id: string, x: number, y: number) => void;
  onAddLink: (fromId: string, toId: string) => void;
  onRemoveLink: (aId: string, bId: string) => void;
  onCreateNode: (x: number, y: number) => void;
  onDeleteNode: (node: CampNode) => void;
}

interface DragRef {
  id: string;
  pointerId: number;
  startClientX: number;
  startClientY: number;
  startX: number;
  startY: number;
  moved: boolean;
}
interface LinkDragRef {
  sourceId: string;
  pointerId: number;
}
interface PanRef {
  pointerId: number;
  startClientX: number;
  startClientY: number;
  startPanX: number;
  startPanY: number;
  moved: boolean;
}

const clampX = (v: number) => Math.max(3, Math.min(97, v));
const clampY = (v: number) => Math.max(4, Math.min(96, v));
const clampZoom = (z: number) => Math.max(0.4, Math.min(2.6, z));

export default function MapCanvas({
  board,
  selectedId,
  onSelect,
  onMove,
  onAddLink,
  onRemoveLink,
  onCreateNode,
  onDeleteNode,
}: MapCanvasProps) {
  const canvasRef = useRef<HTMLDivElement>(null);
  const viewportRef = useRef<HTMLDivElement>(null);
  const dragRef = useRef<DragRef | null>(null);
  const linkRef = useRef<LinkDragRef | null>(null);
  const panRef = useRef<PanRef | null>(null);

  const [live, setLive] = useState<{ id: string; x: number; y: number } | null>(null);
  const [linking, setLinking] = useState<{ sourceId: string; x: number; y: number } | null>(null);
  const [selectedLink, setSelectedLink] = useState<string | null>(null);
  const [zoom, setZoom] = useState(1);
  const [pan, setPan] = useState({ x: 0, y: 0 });

  const posOf = (n: CampNode): { x: number; y: number } => {
    if (live && live.id === n.id) return { x: live.x, y: live.y };
    return { x: n.x, y: n.y };
  };

  // Cliente -> coords 0-100 del viewport SIN transformar (teniendo en cuenta zoom y pan).
  const toPct = (clientX: number, clientY: number) => {
    const rect = canvasRef.current?.getBoundingClientRect();
    if (!rect) return { x: 50, y: 50 };
    return {
      x: ((clientX - rect.left - pan.x) / zoom / rect.width) * 100,
      y: ((clientY - rect.top - pan.y) / zoom / rect.height) * 100,
    };
  };

  // ---- Mover nodo ----
  const handlePointerDown = (e: React.PointerEvent, n: CampNode) => {
    if (e.button !== 0) return;
    try {
      (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    dragRef.current = {
      id: n.id,
      pointerId: e.pointerId,
      startClientX: e.clientX,
      startClientY: e.clientY,
      startX: n.x,
      startY: n.y,
      moved: false,
    };
  };
  const handlePointerMove = (e: React.PointerEvent) => {
    const d = dragRef.current;
    if (!d || d.pointerId !== e.pointerId) return;
    const rect = canvasRef.current?.getBoundingClientRect();
    if (!rect) return;
    const dx = e.clientX - d.startClientX;
    const dy = e.clientY - d.startClientY;
    if (!d.moved && (Math.abs(dx) > 3 || Math.abs(dy) > 3)) d.moved = true;
    if (!d.moved) return;
    const nx = clampX(d.startX + (dx / (rect.width * zoom)) * 100);
    const ny = clampY(d.startY + (dy / (rect.height * zoom)) * 100);
    setLive({ id: d.id, x: nx, y: ny });
  };
  const finishDrag = (e: React.PointerEvent) => {
    const d = dragRef.current;
    if (!d || d.pointerId !== e.pointerId) return;
    dragRef.current = null;
    try {
      (e.currentTarget as HTMLElement).releasePointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    if (d.moved && live && live.id === d.id) {
      const { x, y } = live;
      setLive(null);
      onMove(d.id, x, y);
    } else {
      setLive(null);
      onSelect(d.id);
    }
  };

  // ---- Crear enlace (arrastre desde el puerto) ----
  const handlePortDown = (e: React.PointerEvent, n: CampNode) => {
    if (e.button !== 0) return;
    e.stopPropagation();
    try {
      (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    linkRef.current = { sourceId: n.id, pointerId: e.pointerId };
    const p = posOf(n);
    setLinking({ sourceId: n.id, x: p.x, y: p.y });
  };
  const handlePortMove = (e: React.PointerEvent) => {
    const l = linkRef.current;
    if (!l || l.pointerId !== e.pointerId) return;
    const { x, y } = toPct(e.clientX, e.clientY);
    setLinking({ sourceId: l.sourceId, x, y });
  };
  const handlePortUp = (e: React.PointerEvent) => {
    const l = linkRef.current;
    if (!l || l.pointerId !== e.pointerId) return;
    linkRef.current = null;
    try {
      (e.currentTarget as HTMLElement).releasePointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    const el = document.elementFromPoint(e.clientX, e.clientY);
    const target = el?.closest('[data-id]') as HTMLElement | null;
    const targetId = target?.getAttribute('data-id') ?? null;
    if (targetId && targetId !== l.sourceId) onAddLink(l.sourceId, targetId);
    setLinking(null);
  };

  // ---- Pan (arrastrar el fondo) ----
  const isBackground = (t: EventTarget | null) =>
    t === canvasRef.current || t === viewportRef.current;
  const handleCanvasDown = (e: React.PointerEvent) => {
    if (e.button !== 0 || !isBackground(e.target)) return;
    try {
      (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    panRef.current = {
      pointerId: e.pointerId,
      startClientX: e.clientX,
      startClientY: e.clientY,
      startPanX: pan.x,
      startPanY: pan.y,
      moved: false,
    };
  };
  const handleCanvasMove = (e: React.PointerEvent) => {
    const p = panRef.current;
    if (!p || p.pointerId !== e.pointerId) return;
    const dx = e.clientX - p.startClientX;
    const dy = e.clientY - p.startClientY;
    if (!p.moved && (Math.abs(dx) > 3 || Math.abs(dy) > 3)) p.moved = true;
    setPan({ x: p.startPanX + dx, y: p.startPanY + dy });
  };
  const handleCanvasUp = (e: React.PointerEvent) => {
    const p = panRef.current;
    if (!p || p.pointerId !== e.pointerId) return;
    panRef.current = null;
    try {
      (e.currentTarget as HTMLElement).releasePointerCapture(e.pointerId);
    } catch {
      /* noop */
    }
    if (!p.moved) setSelectedLink(null); // clic simple en el fondo: deseleccionar
  };

  const zoomBy = (factor: number) => setZoom((z) => clampZoom(z * factor));
  const resetView = () => {
    setZoom(1);
    setPan({ x: 0, y: 0 });
  };

  // Enlaces cruzados deduplicados.
  const crossLinks: {
    a: { x: number; y: number };
    b: { x: number; y: number };
    from: string;
    to: string;
    key: string;
  }[] = [];
  const seenPairs = new Set<string>();
  for (const n of board.nodes) {
    for (const targetId of n.links ?? []) {
      const t = board.nodes.find((m) => m.id === targetId);
      if (!t) continue;
      const pairKey = [n.id, targetId].sort().join('~');
      if (seenPairs.has(pairKey)) continue;
      seenPairs.add(pairKey);
      crossLinks.push({ a: posOf(n), b: posOf(t), from: n.id, to: targetId, key: pairKey });
    }
  }

  const linkingSource = linking ? board.nodes.find((n) => n.id === linking.sourceId) : null;
  const selCross = selectedLink ? crossLinks.find((c) => c.key === selectedLink) : null;

  return (
    <div className="canvas-wrap">
      <p className="canvas-title">
        <span className="tools">
          <button type="button" className="tool-btn add" onClick={() => onCreateNode(50, 42)}>
            + Nodo
          </button>
          <span className="hint">
            Doble-clic en el mapa para crear · arrastra el fondo para mover · ⚬→nodo para
            enlazar · clic en una línea para borrarla
          </span>
        </span>
        <span className="hint2">
          {board.nodes.length} nodo{board.nodes.length === 1 ? '' : 's'}
        </span>
      </p>
      <div
        className="canvas"
        ref={canvasRef}
        style={{ ['--acc' as string]: board.color } as React.CSSProperties}
        onPointerDown={handleCanvasDown}
        onPointerMove={handleCanvasMove}
        onPointerUp={handleCanvasUp}
        onPointerCancel={handleCanvasUp}
        onDoubleClick={(e) => {
          if (!isBackground(e.target)) return;
          const { x, y } = toPct(e.clientX, e.clientY);
          onCreateNode(x, y);
        }}
      >
        {/* Controles de zoom (fijos, fuera del viewport) */}
        <div className="zoom-ctl">
          <button type="button" onClick={() => zoomBy(1.2)} aria-label="Acercar" title="Acercar">
            +
          </button>
          <button type="button" onClick={() => zoomBy(1 / 1.2)} aria-label="Alejar" title="Alejar">
            −
          </button>
          <button type="button" onClick={resetView} aria-label="Reajustar" title="Reajustar vista">
            ⤢
          </button>
        </div>

        <div
          className="viewport"
          ref={viewportRef}
          style={{ transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})`, transformOrigin: '0 0' }}
        >
          {/* Capa visual */}
          <svg className="links" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
            {board.nodes.map((n) => {
              if (!n.parent) return null;
              const parent = board.nodes.find((p) => p.id === n.parent);
              if (!parent) return null;
              const a = posOf(parent);
              const b = posOf(n);
              return (
                <line
                  key={`link-${n.id}`}
                  x1={a.x}
                  y1={a.y}
                  x2={b.x}
                  y2={b.y}
                  stroke={board.color}
                  strokeOpacity="0.4"
                  strokeWidth="0.5"
                />
              );
            })}
            {crossLinks.map(({ a, b, key }) => (
              <line
                key={`x-${key}`}
                x1={a.x}
                y1={a.y}
                x2={b.x}
                y2={b.y}
                stroke="#e8ca78"
                strokeOpacity={selectedLink === key ? 0.95 : 0.55}
                strokeWidth={selectedLink === key ? 0.7 : 0.4}
                strokeDasharray="1.6 1.4"
              />
            ))}
            {linking && linkingSource && (
              <line
                x1={posOf(linkingSource).x}
                y1={posOf(linkingSource).y}
                x2={linking.x}
                y2={linking.y}
                stroke="#e8ca78"
                strokeOpacity="0.8"
                strokeWidth="0.5"
                strokeDasharray="1.2 1.2"
              />
            )}
          </svg>

          {/* Capa interactiva de líneas (para clicar y borrar) */}
          <svg className="links-hit" viewBox="0 0 100 100" preserveAspectRatio="none">
            {crossLinks.map(({ a, b, key }) => (
              <line
                key={`hit-${key}`}
                x1={a.x}
                y1={a.y}
                x2={b.x}
                y2={b.y}
                stroke="transparent"
                strokeWidth="2.4"
                style={{ pointerEvents: 'stroke', cursor: 'pointer' }}
                onPointerDown={(e) => {
                  e.stopPropagation();
                  setSelectedLink((prev) => (prev === key ? null : key));
                }}
              />
            ))}
          </svg>

          {selCross && (
            <button
              type="button"
              className="link-del"
              style={{
                left: `${(selCross.a.x + selCross.b.x) / 2}%`,
                top: `${(selCross.a.y + selCross.b.y) / 2}%`,
              }}
              aria-label="Borrar enlace"
              title="Borrar enlace"
              onClick={() => {
                onRemoveLink(selCross.from, selCross.to);
                setSelectedLink(null);
              }}
            >
              ✕
            </button>
          )}

          {board.nodes.map((n) => {
            const p = posOf(n);
            const isRoot = n.id === 'root';
            const isSel = n.id === selectedId;
            const isDragging = live?.id === n.id;
            const cls =
              'node st-' +
              n.status +
              (isRoot ? ' root' : '') +
              (isSel ? ' sel' : '') +
              (isDragging ? ' dragging' : '');
            return (
              <div
                key={n.id}
                className={cls}
                data-id={n.id}
                style={{ left: `${p.x}%`, top: `${p.y}%` }}
                role="button"
                tabIndex={0}
                aria-label={`Nodo ${n.name} (${n.status})`}
                aria-pressed={isSel}
                onPointerDown={(e) => handlePointerDown(e, n)}
                onPointerMove={handlePointerMove}
                onPointerUp={finishDrag}
                onPointerCancel={finishDrag}
                onKeyDown={(e) => {
                  if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    onSelect(n.id);
                  }
                }}
              >
                <span className="ic" aria-hidden="true">
                  {n.icon}
                </span>
                <span className="nm">{n.name}</span>
                {/* Borrar nodo (solo si seleccionado y no es la raíz) */}
                {isSel && !isRoot && (
                  <button
                    type="button"
                    className="node-del"
                    aria-label={`Borrar ${n.name}`}
                    title="Borrar nodo"
                    onPointerDown={(e) => e.stopPropagation()}
                    onPointerUp={(e) => e.stopPropagation()}
                    onClick={(e) => {
                      e.stopPropagation();
                      onDeleteNode(n);
                    }}
                  >
                    ✕
                  </button>
                )}
                {/* Puerto de conexión */}
                <span
                  className="port"
                  title="Arrastra hasta otro nodo para enlazar"
                  aria-label="Crear enlace"
                  onPointerDown={(e) => handlePortDown(e, n)}
                  onPointerMove={handlePortMove}
                  onPointerUp={handlePortUp}
                  onPointerCancel={handlePortUp}
                />
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
