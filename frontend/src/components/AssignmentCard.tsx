import dayjs from 'dayjs';

type Props = {
  title: string;
  course?: string;
  dueDate: string;
  estimatedHours: number;
  weight: number;
  priorityScore?: number | null;
  onPlan?: () => void;
};

export default function AssignmentCard({ title, course, dueDate, estimatedHours, weight, priorityScore, onPlan }: Props) {
  return (
    <div className="rounded-lg border bg-white p-4 shadow-sm flex items-start justify-between">
      <div>
        <div className="text-lg font-semibold">{title}</div>
        {course && <div className="text-sm text-gray-500">{course}</div>}
        <div className="mt-2 text-sm">
          <span className="font-medium">Due:</span> {dayjs(dueDate).format('DD MMM, YYYY HH:mm')}
        </div>
        <div className="text-sm text-gray-600">Effort: {estimatedHours}h · Weight: {weight}%</div>
        {priorityScore != null && (
          <div className="mt-1 text-sm">
            <span className="font-medium">Priority:</span> {(priorityScore as number).toFixed(2)}
          </div>
        )}
      </div>
      {onPlan && (
        <button onClick={onPlan} className="ml-3 inline-flex items-center rounded-md bg-blue-600 px-3 py-1.5 text-white hover:bg-blue-700">
          Plan
        </button>
      )}
    </div>
  );
}


