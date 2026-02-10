# Decision Log – Drone Operations Coordinator AI Agent

## Key Assumptions
- The Google Sheet provided by the client is treated as the single source of truth.
- Pilot availability is determined solely by the `status` field in the roster.
- Skill and certification matching is string-based for transparency and simplicity.
- Reassignments should be suggested, not auto-executed.

## Trade-offs and Rationale
- Chose rule-based logic instead of machine learning to ensure explainability and predictable behavior.
- Limited conversational NLP to avoid incorrect automation in high-risk operational decisions.
- Restricted write access to only pilot status updates to reduce chances of accidental data corruption.
- Used Google Sheets instead of a database to align with existing operational workflows.

## Interpretation of "Urgent Reassignments"
Urgent reassignment is triggered when a high-priority mission cannot be staffed due to availability or conflicts.
The agent identifies pilots or drones assigned to lower-priority missions and proposes reassignment options.
Each suggestion includes a clear explanation of trade-offs and requires human approval before execution.

## What I Would Improve With More Time
- Confidence scoring for pilot–mission matches
- Better intent classification for conversational inputs
- Role-based access control
- Automated alerts for conflicts and maintenance deadlines
