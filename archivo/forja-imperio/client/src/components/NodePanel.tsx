import { useEffect, useState } from 'react';
import type { Board, CampNode, NodeStatus, UpdateNodeInput } from '../api';

interface NodePanelProps {
  board: Board;
  node: CampNode | null;
  onSaveNode: (id: string, patch: UpdateNodeInput) => Promise<void>;
  onAddChild: (parent: CampNode) => Promise<void>;
  onDeleteNode: (node: CampNode) => Promise<void>;
  onAddLog: (id: string, text: string) => Promise<void>;
  onDeleteLog: (id: string, realIndex: number) => Promise<void>;
}

const STATUSES: NodeStatus[] = ['activo', 'reserva', 'idea', 'hecho'];

function countDescendants(board: Board, id: string): number {
  let n = 0;
  const kids = board.nodes.filter((x) => x.parent === id);
  for (const k of kids) n += 1 + countDescendants(board, k.id);
  return n;
}

export default function NodePanel({
  board,
  node,
  onSaveNode,
  onAddChild,
  onDeleteNode,
  onAddLog,
  onDeleteLog,
}: NodePanelProps) {
  const [icon, setIcon] = useState('');
  const [name, setName] = useState('');
  const [status, setStatus] = useState<NodeStatus>('activo');
  const [objective, setObjective] = useState('');
  const [entry, setEntry] = useState('');
  const [busy, setBusy] = useState(false);

  // Sincronizar el formulario cuando cambia el nodo seleccionado.
  useEffect(() => {
    if (node) {
      setIcon(node.icon);
      setName(node.name);
      setStatus(node.status);
      setObjective(node.objective);
      setEntry('');
    }
  }, [node?.id]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!node) {
    return (
      <aside className="panel" aria-live="polite">
        <div>
          <p className="eyebrow">{board.name}</p>
          <h3>Selecciona un nodo</h3>
        </div>
        <p className="empty">
          Toca cualquier nodo del mapa para ver su objetivo, su diario, o para añadirle un
          hijo. Arrastra un nodo para moverlo — se guarda solo.
        </p>
      </aside>
    );
  }

  const isRoot = node.id === 'root';
  const descCount = countDescendants(board, node.id);
  const links = node.links ?? [];
  const linkable = board.nodes.filter((n) => n.id !== node.id && !links.includes(n.id));

  // Entradas ordenadas por fecha desc, conservando el índice REAL en el array almacenado.
  const sorted = node.log
    .map((e, realIndex) => ({ e, realIndex }))
    .sort((a, b) => (a.e.date < b.e.date ? 1 : a.e.date > b.e.date ? -1 : b.realIndex - a.realIndex));

  const dirty =
    icon !== node.icon ||
    name !== node.name ||
    status !== node.status ||
    objective !== node.objective;

  const run = async (fn: () => Promise<void>) => {
    setBusy(true);
    try {
      await fn();
    } finally {
      setBusy(false);
    }
  };

  return (
    <aside className="panel" aria-live="polite">
      <div>
        <p className="eyebrow">
          {board.name}
          {isRoot ? ' · nodo raíz' : ''}
        </p>
      </div>

      <div className="row2">
        <div className="field">
          <label htmlFor="f-icon">Icono</label>
          <input
            id="f-icon"
            type="text"
            value={icon}
            maxLength={4}
            onChange={(e) => setIcon(e.target.value)}
          />
        </div>
        <div className="field" style={{ flex: 2 }}>
          <label htmlFor="f-name">Nombre</label>
          <input
            id="f-name"
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
          />
        </div>
      </div>

      <div className="field">
        <label htmlFor="f-status">Estado</label>
        <select
          id="f-status"
          value={status}
          onChange={(e) => setStatus(e.target.value as NodeStatus)}
        >
          {STATUSES.map((s) => (
            <option key={s} value={s}>
              {s}
            </option>
          ))}
        </select>
      </div>

      <div className="field">
        <label htmlFor="f-obj">Objetivo / qué representa</label>
        <textarea
          id="f-obj"
          value={objective}
          onChange={(e) => setObjective(e.target.value)}
        />
      </div>

      <div className="btnrow">
        <button
          type="button"
          className="btn"
          disabled={busy || !dirty || !name.trim()}
          onClick={() =>
            run(() =>
              onSaveNode(node.id, {
                icon: icon.trim() || node.icon,
                name: name.trim() || node.name,
                status,
                objective,
              }),
            )
          }
        >
          Guardar cambios
        </button>
        <button
          type="button"
          className="btn ghost"
          disabled={busy}
          onClick={() => run(() => onAddChild(node))}
        >
          + Nodo hijo
        </button>
        {!isRoot && (
          <button
            type="button"
            className="btn danger"
            disabled={busy}
            onClick={() => run(() => onDeleteNode(node))}
          >
            Eliminar nodo{descCount > 0 ? ` (+${descCount} hijos)` : ''}
          </button>
        )}
      </div>

      <div className="field">
        <label>Enlaces cruzados (relaciones)</label>
        <div className="links-chips">
          {links.length === 0 ? (
            <span className="empty">Sin enlaces. Conéctalo con otro nodo del mapa.</span>
          ) : (
            links.map((id) => {
              const t = board.nodes.find((m) => m.id === id);
              return (
                <span className="chip" key={id}>
                  <span aria-hidden="true">{t?.icon}</span> {t?.name ?? id}
                  <button
                    type="button"
                    className="chip-x"
                    aria-label={`Quitar enlace con ${t?.name ?? id}`}
                    title="Quitar enlace"
                    disabled={busy}
                    onClick={() =>
                      run(() =>
                        onSaveNode(node.id, { links: links.filter((l) => l !== id) }),
                      )
                    }
                  >
                    ✕
                  </button>
                </span>
              );
            })
          )}
        </div>
        {linkable.length > 0 && (
          <select
            value=""
            disabled={busy}
            onChange={(e) => {
              const target = e.target.value;
              if (target)
                void run(() => onSaveNode(node.id, { links: [...links, target] }));
            }}
          >
            <option value="">+ Enlazar con…</option>
            {linkable.map((n) => (
              <option key={n.id} value={n.id}>
                {n.icon} {n.name}
              </option>
            ))}
          </select>
        )}
      </div>

      <div className="diary">
        <p className="eyebrow">Diario</p>
        <div className="add">
          <div className="field">
            <label htmlFor="f-entry">Nueva entrada</label>
            <textarea
              id="f-entry"
              placeholder="¿Qué has hecho hoy en esto?"
              value={entry}
              onChange={(e) => setEntry(e.target.value)}
            />
          </div>
          <button
            type="button"
            className="btn"
            disabled={busy || !entry.trim()}
            onClick={() =>
              run(async () => {
                await onAddLog(node.id, entry.trim());
                setEntry('');
              })
            }
          >
            Añadir
          </button>
        </div>
        <div className="entries">
          {sorted.length === 0 ? (
            <p className="empty">Sin entradas todavía.</p>
          ) : (
            sorted.map(({ e, realIndex }) => (
              <div className="entry" key={`${realIndex}-${e.date}`}>
                <div className="body">
                  <span className="d">{e.date}</span>
                  <span className="text">{e.text}</span>
                </div>
                <button
                  type="button"
                  className="del"
                  aria-label={`Eliminar entrada del ${e.date}`}
                  title="Eliminar entrada"
                  disabled={busy}
                  onClick={() => run(() => onDeleteLog(node.id, realIndex))}
                >
                  ✕
                </button>
              </div>
            ))
          )}
        </div>
      </div>
    </aside>
  );
}
