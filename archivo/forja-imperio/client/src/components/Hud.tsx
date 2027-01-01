interface HudProps {
  doneTotal: number;
  rank: string;
}

export default function Hud({ doneTotal, rank }: HudProps) {
  return (
    <header className="hud">
      <div className="brand">
        <svg viewBox="0 0 100 100" role="img" aria-label="Escudo de la campaña">
          <circle cx="50" cy="50" r="44" fill="none" stroke="#c9a44c" strokeWidth="3" />
          <path
            d="M50 12 L58 42 L88 50 L58 58 L50 88 L42 58 L12 50 L42 42 Z"
            fill="#e8ca78"
          />
          <circle cx="50" cy="50" r="6" fill="#0a0904" stroke="#e8ca78" strokeWidth="2" />
        </svg>
        <div>
          <div className="t">La Forja del Imperio</div>
          <div className="s">Campaña Laboral · Q3 2026</div>
        </div>
      </div>
      <div className="rank">
        <div className="stat">
          <span className="ic" aria-hidden="true">
            🏆
          </span>
          <span>
            <span className="k">Victorias</span>
            <span className="v">{doneTotal}</span>
          </span>
        </div>
        <span className="rank-badge">General · {rank}</span>
      </div>
    </header>
  );
}
