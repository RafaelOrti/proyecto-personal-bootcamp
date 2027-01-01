// Capa de acceso a la API del cuartel general (backend en :4000, vía proxy /api).
// Tipos idénticos al contrato de SPEC.md.

export type NodeStatus = 'activo' | 'reserva' | 'idea' | 'hecho';

export interface LogEntry {
  date: string; // "YYYY-MM-DD"
  text: string;
}

export interface CampNode {
  id: string; // "root" para la raíz del board; uid corto para el resto
  parent: string | null; // id del padre; null solo para la raíz
  name: string;
  icon: string; // 1 emoji
  x: number; // 0-100 (% dentro del canvas)
  y: number; // 0-100
  status: NodeStatus;
  objective: string; // texto libre, puede estar vacío
  log: LogEntry[];
  links?: string[]; // enlaces cruzados a otros nodos del mismo board
}

export interface Board {
  key: string; // slug estable
  name: string;
  icon: string; // 1 emoji
  color: string; // hex, acento del board
  order: number; // para ordenar las pestañas
  nodes: CampNode[];
}

// Payloads
export interface CreateBoardInput {
  key?: string;
  name: string;
  icon: string;
  color: string;
}

export type UpdateBoardInput = Partial<Pick<Board, 'name' | 'icon' | 'color' | 'order'>>;

export interface CreateNodeInput {
  parent: string | null;
  name: string;
  icon: string;
  x: number;
  y: number;
  status: NodeStatus;
  objective: string;
}

export type UpdateNodeInput = Partial<Pick<CampNode, 'name' | 'icon' | 'x' | 'y' | 'status' | 'objective' | 'links'>>;

const BASE = '/api';

export class ApiError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let res: Response;
  try {
    res = await fetch(`${BASE}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
  } catch {
    // Fallo de red: el backend no responde.
    throw new ApiError(
      'No se puede conectar con el cuartel general (backend en :4000).',
      0,
    );
  }
  if (!res.ok) {
    let message = `Error ${res.status}`;
    try {
      const body = (await res.json()) as { error?: string };
      if (body && body.error) message = body.error;
    } catch {
      /* respuesta sin JSON */
    }
    throw new ApiError(message, res.status);
  }
  if (res.status === 204) {
    return undefined as T;
  }
  return (await res.json()) as T;
}

// ---- Boards ----
export function getBoards(): Promise<Board[]> {
  return request<Board[]>('/boards');
}

export function createBoard(input: CreateBoardInput): Promise<Board> {
  return request<Board>('/boards', {
    method: 'POST',
    body: JSON.stringify(input),
  });
}

export function updateBoard(key: string, input: UpdateBoardInput): Promise<Board> {
  return request<Board>(`/boards/${encodeURIComponent(key)}`, {
    method: 'PUT',
    body: JSON.stringify(input),
  });
}

export function deleteBoard(key: string): Promise<void> {
  return request<void>(`/boards/${encodeURIComponent(key)}`, {
    method: 'DELETE',
  });
}

// ---- Nodes ----
export function createNode(boardKey: string, input: CreateNodeInput): Promise<CampNode> {
  return request<CampNode>(`/boards/${encodeURIComponent(boardKey)}/nodes`, {
    method: 'POST',
    body: JSON.stringify(input),
  });
}

export function updateNode(
  boardKey: string,
  nodeId: string,
  input: UpdateNodeInput,
): Promise<CampNode> {
  return request<CampNode>(
    `/boards/${encodeURIComponent(boardKey)}/nodes/${encodeURIComponent(nodeId)}`,
    {
      method: 'PUT',
      body: JSON.stringify(input),
    },
  );
}

export function deleteNode(boardKey: string, nodeId: string): Promise<void> {
  return request<void>(
    `/boards/${encodeURIComponent(boardKey)}/nodes/${encodeURIComponent(nodeId)}`,
    { method: 'DELETE' },
  );
}

// ---- Diario ----
export function addLog(boardKey: string, nodeId: string, text: string): Promise<CampNode> {
  return request<CampNode>(
    `/boards/${encodeURIComponent(boardKey)}/nodes/${encodeURIComponent(nodeId)}/log`,
    {
      method: 'POST',
      body: JSON.stringify({ text }),
    },
  );
}

// index = índice REAL en el array log almacenado (no reordenado).
export function deleteLog(boardKey: string, nodeId: string, index: number): Promise<void> {
  return request<void>(
    `/boards/${encodeURIComponent(boardKey)}/nodes/${encodeURIComponent(nodeId)}/log/${index}`,
    { method: 'DELETE' },
  );
}

// ---- Export ----
export function exportMarkdownUrl(): string {
  return `${BASE}/export/markdown`;
}
