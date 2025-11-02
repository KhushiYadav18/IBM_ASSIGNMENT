import dayjs from 'dayjs';

type Session = { start_time: string; end_time: string; assignment_title?: string };

type Props = { sessions: Session[] };

export default function CalendarView({ sessions }: Props) {
  return (
    <div className="rounded-lg border bg-white p-4">
      <div className="mb-2 text-lg font-semibold">Calendar</div>
      <ul className="space-y-1 text-sm">
        {sessions.map((s, i) => (
          <li key={i} className="rounded-md border p-2">
            {dayjs(s.start_time).format('DD MMM, HH:mm')} → {dayjs(s.end_time).format('HH:mm')}
            {s.assignment_title ? <span className="ml-2 text-gray-600">({s.assignment_title})</span> : null}
          </li>
        ))}
        {sessions.length === 0 && <li className="text-gray-500">No sessions scheduled.</li>}
      </ul>
    </div>
  );
}


