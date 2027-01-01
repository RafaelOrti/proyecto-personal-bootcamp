import { useCallback, useEffect, useMemo, useState } from 'react';
import * as api from './api';
import { ApiError, type Board, type CampNode, type UpdateNodeInput } from './api';
import { doneCount, rankFor } from './rank';
import Hud from './components/Hud';
import BoardBar from './components/BoardBar';
import MapCanvas from './components/MapCanvas';
import NodePanel from './components/NodePanel';

function slugify(name: string): string {
  return (
    name
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/(^-|-$)/g, '') || 'frente'
  );
}

export default function App() {
  const [boards, setBoards] = useState<Board[]>([]);
  const [currentKey, setCurrentKey] = useState<string | null>(null);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const data = await api.getBoards();
      setBoards(data);
      setError(null);
      setCurrentKey((prev) => {
        if (prev && data.some((b) => b.key === prev)) return prev;
        return data.length ? data[0].key : null;
      });
      return data;
    } catch (err) {
      const msg =
        err instanceof ApiError
          ? err.message
          : 'Ha ocurrido un error inesperado al contactar con el cuartel general.';
      setError(msg);
      return null;
    }
  }, []);

  useEffect(() => {
    void load().finally(() => setLoading(false));
  }, [load]);

  // Reejecuta una acción y refresca desde el backend para dejar la UI consistente.
  const withRefresh = useCallback(
    async (action: () => Promise<void>) => {
      try {
        await action();
        await load();
      } catch (err) {
        const msg =
          err instanceof ApiError
            ? err.message
            : 'No se pudo completar la acción.';
        setError(msg);
        // Reintentar refresco para no dejar la vista desincronizada.
        await load();
      }
    },
    [load],
  );

  const currentBoard = useMemo(
    () => boards.find((b) => b.key === currentKey) ?? null,
    [boards, currentKey],
  );

  const selectedNode = useMemo(() => {
    if (!currentBoard || !selectedId) return null;
    return currentBoard.nodes.find((n) => n.id === selectedId) ?? null;
  }, [currentBoard, selectedId]);

  const done = useMemo(() => doneCount(boards), [boards]);
  const rank = rankFor(done);

  // ---- Handlers de boards ----
  const handleSelectBoard = (key: string) => {
    setCurrentKey(key);
    setSelectedId(null);
  };

  const handleAddBoard = () => {
    const name = window.prompt('Nombre del nuevo frente (p.ej. Aqo, Idiomas, Finanzas):');
    if (!name || !name.trim()) return;
    const icon = window.prompt('Un emoji para representarlo:', '🧭') || '🧭';
    void withRefresh(async () => {
      const created = await api.createBoard({
        key: slugify(name),
        name: name.trim(),
        icon: icon.trim() || '🧭',
        color: '#e0a63a',
      });
      setCurrentKey(created.key);
      setSelectedId(null);
    });
  };

  const handleDeleteBoard = (key: string) => {
    if (boards.length <= 1) return;
    const target = boards.find((b) => b.key === key);
    if (!target) return;
    if (!window.confirm(`¿Eliminar el frente "${target.name}" y todos sus nodos?`)) return;
    void withRefresh(async () => {
      await api.deleteBoard(key);
      if (currentKey === key) setSelectedId(null);
    });
  };

  // ---- Handlers de nodos ----
  const handleMoveNode = (id: string, x: number, y: number) => {
    if (!currentBoard) return;
    // Optimista sobre las posiciones + persistir.
    setBoards((prev) =>
      prev.map((b) =>
        b.key === currentBoard.key
          ? { ...b, nodes: b.nodes.map((n) => (n.id === id ? { ...n, x, y } : n)) }
          : b,
      ),
    );
    void withRefresh(async () => {
      await api.updateNode(currentBoard.key, id, { x, y });
    });
  };

  const handleSaveNode = async (id: string, patch: UpdateNodeInput) => {
    if (!currentBoard) return;
    await withRefresh(async () => {
      await api.updateNode(currentBoard.key, id, patch);
    });
  };

  // Crear enlace cruzado desde el mapa (arrastre nodo→nodo).
  const handleAddLink = (fromId: string, toId: string) => {
    if (!currentBoard || fromId === toId) return;
    const from = currentBoard.nodes.find((n) => n.id === fromId);
    if (!from) return;
    const existing = from.links ?? [];
    if (existing.includes(toId)) return;
    void withRefresh(async () => {
      await api.updateNode(currentBoard.key, fromId, { links: [...existing, toId] });
    });
  };

  // Borrar un enlace cruzado en cualquier dirección (limpia ambos extremos).
  const handleRemoveLink = (aId: string, bId: string) => {
    if (!currentBoard) return;
    const a = currentBoard.nodes.find((n) => n.id === aId);
    const b = currentBoard.nodes.find((n) => n.id === bId);
    void withRefresh(async () => {
      if (a && (a.links ?? []).includes(bId)) {
        await api.updateNode(currentBoard.key, aId, {
          links: (a.links ?? []).filter((l) => l !== bId),
        });
      }
      if (b && (b.links ?? []).includes(aId)) {
        await api.updateNode(currentBoard.key, bId, {
          links: (b.links ?? []).filter((l) => l !== aId),
        });
      }
    });
  };

  // Crear un nodo suelto desde el mapa (doble-clic o botón). Cuelga de la raíz.
  const handleCreateNode = (x: number, y: number) => {
    if (!currentBoard) return;
    const hasRoot = currentBoard.nodes.some((n) => n.id === 'root');
    const parentId = hasRoot ? 'root' : (currentBoard.nodes[0]?.id ?? null);
    void withRefresh(async () => {
      const node = await api.createNode(currentBoard.key, {
        parent: parentId,
        name: 'Nuevo nodo',
        icon: '🔹',
        x: Math.max(4, Math.min(96, x)),
        y: Math.max(6, Math.min(94, y)),
        status: 'idea',
        objective: '',
      });
      setSelectedId(node.id);
    });
  };

  const handleAddChild = async (parent: CampNode) => {
    if (!currentBoard) return;
    const x = Math.max(6, Math.min(94, parent.x + (Math.random() * 24 - 12)));
    const y = Math.min(94, parent.y + 16);
    await withRefresh(async () => {
      const child = await api.createNode(currentBoard.key, {
        parent: parent.id,
        name: 'Nuevo nodo',
        icon: '🔹',
        x,
        y,
        status: 'idea',
        objective: '',
      });
      setSelectedId(child.id);
    });
  };

  const handleDeleteNode = async (node: CampNode) => {
    if (!currentBoard) return;
    if (!window.confirm(`¿Eliminar "${node.name}" y todos sus nodos hijos?`)) return;
    await withRefresh(async () => {
      await api.deleteNode(currentBoard.key, node.id);
      setSelectedId((prev) => (prev === node.id ? null : prev));
    });
  };

  const handleAddLog = async (id: string, text: string) => {
    if (!currentBoard) return;
    await withRefresh(async () => {
      await api.addLog(currentBoard.key, id, text);
    });
  };

  const handleDeleteLog = async (id: string, realIndex: number) => {
    if (!currentBoard) return;
    await withRefresh(async () => {
      await api.deleteLog(currentBoard.key, id, realIndex);
    });
  };

  if (loading) {
    return (
      <>
        <Hud doneTotal={done} rank={rank} />
        <div className="app-loading">Reuniendo a las tropas…</div>
      </>
    );
  }

  return (
    <>
      <Hud doneTotal={done} rank={rank} />

      {error && (
        <div className="notice" role="alert">
          <span>{error}</span>
          <button type="button" onClick={() => void load()}>
            Reintentar
          </button>
        </div>
      )}

      {boards.length > 0 && currentBoard ? (
        <>
          <BoardBar
            boards={boards}
            currentKey={currentBoard.key}
            onSelect={handleSelectBoard}
            onAdd={handleAddBoard}
            onDelete={handleDeleteBoard}
          />
          <div className="stage">
            <MapCanvas
              board={currentBoard}
              selectedId={selectedId}
              onSelect={setSelectedId}
              onMove={handleMoveNode}
              onAddLink={handleAddLink}
              onRemoveLink={handleRemoveLink}
              onCreateNode={handleCreateNode}
              onDeleteNode={handleDeleteNode}
            />
            <NodePanel
              board={currentBoard}
              node={selectedNode}
              onSaveNode={handleSaveNode}
              onAddChild={handleAddChild}
              onDeleteNode={handleDeleteNode}
              onAddLog={handleAddLog}
              onDeleteLog={handleDeleteLog}
            />
          </div>
        </>
      ) : (
        !error && (
          <div className="notice info">
            <span>No hay frentes todavía.</span>
            <button type="button" onClick={handleAddBoard}>
              + Crear el primer frente
            </button>
          </div>
        )
      )}

      <footer className="foot">
        <span>
          General · <span className="n">{rank}</span> · {done} victoria
          {done === 1 ? '' : 's'} en el campo
        </span>
        <a
          className="export"
          href={api.exportMarkdownUrl()}
          target="_blank"
          rel="noopener noreferrer"
          download="forja-imperio-contexto.md"
        >
          Exportar contexto (.md)
        </a>
      </footer>
    </>
  );
}
