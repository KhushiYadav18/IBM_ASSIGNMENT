import { useState } from 'react';
import dayjs from 'dayjs';

type Session = { start_time: string; end_time: string };

type Props = {
  open: boolean;
  onClose: () => void;
  assignmentTitle: string;
  result?: { priority_score: number; reasoning: string; sessions: Session[] } | null;
  onApply?: (sessions: Session[]) => Promise<void> | void;
};

export default function PlannerModal({ open, onClose, assignmentTitle, result, onApply }: Props) {
  const [applying, setApplying] = useState(false);
  if (!open) return null;
  const sessions = result?.sessions ?? [];
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 p-4">
      <div className="w-full max-w-2xl rounded-lg bg-white p-4">
        <div className="flex items-center justify-between">
          <div className="text-xl font-semibold">Plan for {assignmentTitle}</div>
          <button onClick={onClose} className="text-gray-600 hover:text-gray-800">✕</button>
        </div>
        {result ? (
          <div className="mt-3 space-y-2">
            <div><span className="font-medium">Priority:</span> {result.priority_score.toFixed(2)}</div>
            <div className="text-gray-700">{result.reasoning}</div>
            <div className="mt-2">
              <div className="font-medium mb-1">Sessions</div>
              <ul className="space-y-1">
                {sessions.map((s, i) => (
                  <li key={i} className="rounded-md border p-2 text-sm">
                    {dayjs(s.start_time).format('DD MMM, HH:mm')} → {dayjs(s.end_time).format('HH:mm')}
                  </li>
                ))}
                {sessions.length === 0 && <li className="text-sm text-gray-500">No sessions suggested.</li>}
              </ul>
            </div>
          </div>
        ) : (
          <div className="mt-3 text-gray-600">Planning...</div>
        )}
        <div className="mt-4 flex justify-end gap-2">
          <button onClick={onClose} className="rounded-md border px-3 py-1.5">Close</button>
          {onApply && result && result.sessions.length > 0 && (
            <button
              onClick={async () => {
                try {
                  setApplying(true);
                  await onApply(result.sessions);
                  onClose();
                } finally {
                  setApplying(false);
                }
              }}
              disabled={applying}
              className="rounded-md bg-blue-600 px-3 py-1.5 text-white hover:bg-blue-700 disabled:opacity-50"
            >
              {applying ? 'Applying...' : 'Apply Plan'}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}


