import axios from 'axios';

export const API_BASE = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000';

export function api(token?: string) {
  return axios.create({
    baseURL: API_BASE,
    headers: token ? { Authorization: `Bearer ${token}` } : {},
  });
}

export async function signup(email: string, password: string) {
  const r = await api().post('/api/auth/signup', { email, password });
  return r.data as { access_token: string };
}

export async function login(email: string, password: string) {
  const r = await api().post('/api/auth/login', { email, password });
  return r.data as { access_token: string };
}

export async function listAssignments(token: string) {
  const r = await api(token).get('/api/assignments/');
  return r.data as any[];
}

export async function planAssignment(token: string, assignmentId: number) {
  const r = await api(token).post('/api/planner/plan', { assignment_id: assignmentId });
  return r.data as { priority_score: number; reasoning: string; sessions: { start_time: string; end_time: string }[] };
}

export async function applyPlan(token: string, assignmentId: number, sessions: { start_time: string; end_time: string }[]) {
  const r = await api(token).post('/api/executor/apply', { assignment_id: assignmentId, sessions });
  return r.data;
}


