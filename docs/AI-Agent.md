## AI Agent Pattern

This system uses a simple multi-agent pattern:

- Planner Agent: Computes priority and proposes sessions based on due date, effort, and weight. Returns natural-language reasoning.
- Executor Agent: Persists sessions and creates reminders.
- Verifier Agent: Light validation ensuring sessions exist and end before due date (implicit checks in services; can be extended).

### Planning Logic
- urgency = 1 - (days_left / 30)
- priority_score = 0.5*urgency + 0.3*(estimated_hours/10) + 0.2*(weight/100)
- Sessions distributed evenly from now to due date using user settings (work hours/day, working days)
- Earlier start for high effort or short deadlines by using every available day window

Example prompt for reasoning:
“Explain why this assignment’s priority is {score} considering its due date and effort.”
