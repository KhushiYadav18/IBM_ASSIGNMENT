type Reminder = { remind_at: string; sent?: boolean; assignment_title?: string };

type Props = { reminders: Reminder[] };

export default function ReminderList({ reminders }: Props) {
  return (
    <div className="rounded-lg border bg-white p-4">
      <div className="mb-2 text-lg font-semibold">Notifications</div>
      <ul className="space-y-1 text-sm">
        {reminders.map((r, i) => (
          <li key={i} className="rounded-md border p-2 flex justify-between">
            <div>
              {r.assignment_title ? <span className="font-medium">{r.assignment_title}:</span> : null} {new Date(r.remind_at).toLocaleString()}
            </div>
            <span className={r.sent ? 'text-green-600' : 'text-orange-600'}>{r.sent ? 'sent' : 'scheduled'}</span>
          </li>
        ))}
        {reminders.length === 0 && <li className="text-gray-500">No notifications.</li>}
      </ul>
    </div>
  );
}


