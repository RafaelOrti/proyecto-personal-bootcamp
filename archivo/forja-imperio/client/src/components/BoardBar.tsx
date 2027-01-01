import type { Board } from '../api';

interface BoardBarProps {
  boards: Board[];
  currentKey: string;
  onSelect: (key: string) => void;
  onAdd: () => void;
  onDelete: (key: string) => void;
}

export default function BoardBar({
  boards,
  currentKey,
  onSelect,
  onAdd,
  onDelete,
}: BoardBarProps) {
  const canDelete = boards.length > 1;
  return (
    <nav className="boardbar" aria-label="Frentes de campaña">
      {boards.map((b) => {
        const active = b.key === currentKey;
        return (
          <div
            key={b.key}
            className={'btab' + (active ? ' active' : '')}
            role="button"
            tabIndex={0}
            aria-pressed={active}
            onClick={() => onSelect(b.key)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                onSelect(b.key);
              }
            }}
          >
            <span aria-hidden="true">{b.icon}</span>
            <span>{b.name}</span>
            {canDelete && (
              <button
                type="button"
                className="del"
                aria-label={`Eliminar frente ${b.name}`}
                title="Eliminar frente"
                onClick={(e) => {
                  e.stopPropagation();
                  onDelete(b.key);
                }}
              >
                ✕
              </button>
            )}
          </div>
        );
      })}
      <button type="button" className="addboard" onClick={onAdd}>
        + Frente
      </button>
    </nav>
  );
}
