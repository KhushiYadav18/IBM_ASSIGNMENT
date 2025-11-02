## API Endpoints

Base URL: `/`

Auth
- POST `/api/auth/signup` { email, password } → { access_token }
- POST `/api/auth/login` { email, password } → { access_token }

Courses (Auth)
- GET `/api/courses/` → Course[]
- POST `/api/courses/` { name, instructor? } → Course
- DELETE `/api/courses/{id}` → { ok }

Assignments (Auth)
- GET `/api/assignments/` → Assignment[]
- POST `/api/assignments/` { course_id, title, due_date, estimated_hours, weight } → Assignment
- GET `/api/assignments/{id}` → Assignment

Planner (Auth)
- POST `/api/planner/plan` { assignment_id } → { priority_score, reasoning, sessions[] }

Executor (Auth)
- POST `/api/executor/apply` { assignment_id, sessions[] } → { ok }

Settings (Auth)
- GET `/api/settings/` → Settings
- PUT `/api/settings/` { work_hours_per_day, working_days, notification_lead_days } → Settings


