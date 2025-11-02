import { useEffect, useMemo, useState } from 'react';
import { applyPlan, listAssignments, login, planAssignment, signup } from '../lib/api';
import AssignmentCard from '../components/AssignmentCard';
import PlannerModal from '../components/PlannerModal';

type Assignment = {
  id: number;
  title: string;
  due_date: string;
  estimated_hours: number;
  weight: number;
  priority_score?: number | null;
};

export default function DashboardPage() {
  const [token, setToken] = useState<string | null>(null);
  const [assignments, setAssignments] = useState<Assignment[]>([]);
  const [loading, setLoading] = useState(true);
  const [modal, setModal] = useState<{ open: boolean; assignment?: Assignment; result?: any }>(() => ({ open: false }));

  useEffect(() => {
    (async () => {
      try {
        // dev convenience: auto-signup/login demo user
        const email = `demo+${Math.floor(Date.now()/1000)}@example.com`;
        const pass = 'demo';
        try {
          const t = await signup(email, pass);
          setToken(t.access_token);
        } catch {
          const t = await login(email, pass);
          setToken(t.access_token);
        }
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  useEffect(() => {
    if (!token) return;
    (async () => {
      const data = await listAssignments(token);
      setAssignments(data);
    })();
  }, [token]);

  const upcoming = useMemo(() => assignments.slice().sort((a, b) => a.due_date.localeCompare(b.due_date)), [assignments]);

  return (
    <div className="mx-auto max-w-5xl p-6 space-y-6">
      <div>
        <div className="text-2xl font-bold">Assignment Dashboard</div>
        <div className="text-gray-600">Track deadlines, plan sessions, and stay on top of your work.</div>
      </div>

      <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
        {upcoming.map((a) => (
          <AssignmentCard
            key={a.id}
            title={a.title}
            dueDate={a.due_date}
            estimatedHours={a.estimated_hours}
            weight={a.weight}
            priorityScore={a.priority_score ?? null}
            onPlan={!token ? undefined : async () => {
              setModal({ open: true, assignment: a });
              const result = await planAssignment(token, a.id);
              setModal({ open: true, assignment: a, result });
            }}
          />
        ))}
        {upcoming.length === 0 && (
          <div className="text-gray-600">No assignments yet. Add via API or seed.</div>
        )}
      </div>

      <PlannerModal
        open={modal.open}
        onClose={() => setModal({ open: false })}
        assignmentTitle={modal.assignment?.title || ''}
        result={modal.result}
        onApply={!token || !modal.assignment ? undefined : async (sessions) => {
          await applyPlan(token, modal.assignment.id, sessions);
        }}
      />
    </div>
  );
}


