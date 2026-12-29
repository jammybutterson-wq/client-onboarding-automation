# client-onboarding-automation

reminder_count	Days to wait	Counted from	Action
0	3	status_changed_at	Send reminder 1
1	5	last_reminder_at	Send reminder 2
2	7	last_reminder_at	Send reminder 3
3	7	last_reminder_at	Set status to inactive


LATER IMPROVEMENTS
extensions with a custom date ("pause reminders until X")
reactivating inactive applications

# Client Onboarding Automation

## Problem

While working in financial services, I saw that customers often had little visibility of where their application was or what was holding it up. Missing or expired documentation could create additional steps, while staff spent time chasing outstanding information. This highlighted an opportunity to improve application visibility and make onboarding more efficient.

## Solution

This system automates the client onboarding workflow by tracking application statuses, enforcing document requirements and managing approvals. Customers can check their application's status and any outstanding actions at any time. Incomplete applications are blocked from submission, with clear feedback explaining exactly what needs fixing. The system also generates customer reminders and automatically marks applications inactive after prolonged inactivity.

## Tech Stack

- **Python:** Implements workflow logic, validation and status transitions.
- **SQLite:** Stores customer, application and document requirement data.
- **SQL:** Handles readiness checks, conditional updates and delay reporting.

## Workflow

Applications move between statuses depending on whether action is required from customers, employees or managers.

| Status | Description |
|---|---|
| Draft | Application is being completed. |
| Awaiting Employee Review | Submitted application awaiting document review. |
| Awaiting Customer Action | Customer must provide further information. |
| Awaiting Manager Approval | Application awaiting final approval. |
| Approved | Application successfully approved. |
| Rejected | Application rejected. |
| Inactive | Application marked inactive after prolonged customer inactivity. |

### Status Transitions

| Role | From | Can move to |
|---|---|---|
| Customer | Draft | Awaiting Employee Review |
| Employee | Awaiting Employee Review | Awaiting Customer Action, Awaiting Manager Approval, Rejected |
| Customer | Awaiting Customer Action | Awaiting Employee Review |
| Manager | Awaiting Manager Approval | Approved, Rejected, Awaiting Employee Review, Awaiting Customer Action |
| System | Draft, Awaiting Customer Action | Inactive |

## Business Rules

### Submission

Applications can only be submitted from **Draft** when all four required documents have been supplied.

Ready confirms that documents have been supplied, not validated. Employees must still review them. Incomplete or invalid requirements block submission, with feedback identifying exactly what needs fixing.

### Reminders

Reminders are generated for customers with applications in **Draft** or **Awaiting Customer Action**.

| Reminder Count | Days to Wait | Action |
|---|---|---|
| 0 | 3 days | First reminder |
| 1 | 5 days | Second reminder |
| 2 | 7 days | Final reminder |
| 3 | 7 days | Mark inactive |

Customer responses reset the reminder clock.

### Approval

The system follows a four-eyes principle. Employees review documents and can reject applications, return them to customers or forward them to managers. Managers make the final approval or rejection decision and can return applications for further review or information.

## Delay Tracking

`delay_report.sql` shows how many days each application has spent in its current status, grouped by who it is waiting on: staff or customer.

It answers the operational question: **Where are delays happening?**

## Database Design

The database contains three main tables:

- **customers:** Customer details and identifiers.
- **applications:** Application information, status and timestamps.
- **application_requirements:** Required documents, their statuses and reasons for missing or invalid requirements.

## Project Structure

- `.gitignore` — Specifies files Git should ignore.
- `src/workflow.py` — Status changes and approval rules.
- `src/submission.py` — Submission and readiness checks.
- `src/reminders.py` — Reminder scheduling and inactivity logic.
- `src/reset_db.py` — Database reset for testing.
- `src/documents.py` — Customer document uploads.
- `src/status.py` — Application status reporting.
- `src/end_to_end_test.py` — End-to-end workflow demonstration.
- `sql/schema.sql` — Database table definitions.
- `sql/seed.sql` — Sample database records.
- `sql/delay_report.sql` — Application delay reporting.

## How to Run

Requires **Python 3**. No additional installations are needed.

From the project root folder, run:

```bash
python src/end_to_end_test.py
```

## Example Output

```text
Step 1: Reset the database
Database reset

Step 2: Try to submit application 1 → Blocked
--- Application 1---
Missing: Please upload Application Form
Missing: Please upload Photo ID
Missing: Please upload Proof of Address
Missing: Please upload Proof of Income
Blocked

Step 3: Customer uploads all 4 documents
Application 1: Photo ID uploaded
Application 1: Proof of Income uploaded
Application 1: Proof of Address uploaded
Application 1: Application Form uploaded

Step 4: Customer submits again → Success
--- Application 1---
Success!

Step 5: Employee sends it back to the customer
Application 1: awaiting-employee-review → awaiting-customer-action

Step 6: Customer responds
Application 1: awaiting-customer-action → awaiting-employee-review

Step 7: Employee passes it to manager
Application 1: awaiting-employee-review → awaiting-manager-approval

Step 8: Manager approves
Application 1: awaiting-manager-approval → approved
```

## Limitations and Future Improvements

- **User Interface:** Currently operated through the backend.
- **Email Integration:** Reminders are printed rather than emailed.
- **Application Requirements:** All four document requirements are hardcoded; future versions could support different requirements by application type.
- **Reminder Scheduling:** Pausing reminders until a specified date is not yet supported.
- **Sample Data:** Currently uses one sample customer.
- **Inactive Applications:** Reactivation functionality is not yet implemented.