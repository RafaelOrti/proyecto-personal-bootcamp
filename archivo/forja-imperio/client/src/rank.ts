// Cálculo de rango del General a partir del total de nodos en estado "hecho".
import type { Board } from './api';

interface RankTier {
  threshold: number;
  name: string;
}

const RANKS: RankTier[] = [
  { threshold: 0, name: 'Recluta' },
  { threshold: 4, name: 'Soldado' },
  { threshold: 10, name: 'Veterano' },
  { threshold: 18, name: 'Sargento' },
  { threshold: 28, name: 'Capitán' },
  { threshold: 40, name: 'Campeón' },
  { threshold: 55, name: 'Señor de la Guerra' },
];

export function doneCount(boards: Board[]): number {
  return boards.reduce(
    (total, b) => total + b.nodes.filter((n) => n.status === 'hecho').length,
    0,
  );
}

export function rankFor(done: number): string {
  let name = RANKS[0].name;
  for (const tier of RANKS) {
    if (done >= tier.threshold) name = tier.name;
  }
  return name;
}

// Umbral del siguiente rango (para barra de progreso). Devuelve null si ya en el máximo.
export function nextThreshold(done: number): number | null {
  for (const tier of RANKS) {
    if (done < tier.threshold) return tier.threshold;
  }
  return null;
}
