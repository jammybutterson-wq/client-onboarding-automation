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
<!-- 2–3 sentences: what goes wrong in manual onboarding? Delays, missing/invalid documents, chasing customers. Mention your financial services experience. -->

With Manual Onboarding, there can be alot of problems especially if there is alot of applications in progress.It is very easy for them to be lost, or unncescarily stalled. This can be due to outstanding actions on the side of customers, employees or managers. Manually chasing theses stakeholders is very time consuming and ineffective. Documentation needs to be checked, and if required accepted or rejected allowing and it can be difficult keeping track of all the different appl;cations and their requiremetns - idk how my financial service experience comes into this-

## Solution
<!-- 2–3 sentences: what the system does, in plain English. No tech words yet. -->
This system automates the application process. It tracks its status and also sends reminders to the stakeholder whom the application is awaiting input from. If an application is left without action for too long by the customer it is then deemed inactive
## Tech Stack
<!-- Python, SQLite, SQL — one line each on what it's used for. -->
SQLite was used to create the database for the system.
Python was used to create the workflow and change alter the database based on applciation updats
SQL was used to create CTEs i g
## Workflow
<!-- The statuses in order, then your transitions table: Role | From | Can move to -->
Applications progress from awaiting-employee-review through awaiting-customer-action and awaiting-manager-approval before ending in approved or rejected. 
Employees review and route new or returned applications, customers respond when action is required, and managers make the final approval or rejection decision.

## Business Rules
### Submission
<!-- When an application can be submitted. Why "Ready" means supplied, not validated. -->
An application can be submitted once the documents are all uploaded. Ready means supplied not validate because the documents can be uploaded but they may be incorrect so the employee and manager will need to be validated
### Reminders
<!-- Your reminder table. "Any customer response resets the clock." -->
Reminder table shows the logic behind how reminders are sent and how they impact the application. Any customer response resets the clock.
### Approval
<!-- Four-eyes rule: employees can't approve, only managers. -->
There is a four eye rule. Employees can give the thumbs up for an application and then pass it onto the manager so another set of eyes can read over the applciation and then approve/reject it 
## Delay Tracking
<!-- What delay_report.sql shows, and the business question it answers. -->
Delay report compiles data from the Database into a report summary of how many applciations are delayed and it answers the question of the average wait time for application
## Database Design
<!-- The 3 tables, one line each on what they hold. -->
Applications -- holds info about the application- the cusotomer it belongs to, the status of the application and how long it has been in that status
application_requirements -- This table holds information on the 4 application requirements,  status of them and the reason for the status
customers -- Customer information

## Project Structure
<!-- One line per file in src/ and sql/. -->
src- holds all python related files and .gitignore
sql holds all sql realted files
## How to Run
<!-- Clone, then: python src/end_to_end_test.py -->
Clone the file then run python src/end_to_end_test.py
## Example Output
<!-- Paste your end-to-end run in a code block. -->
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
Step 5:Employee sends it back to the customer (awaiting-customer-action)
Application 1: awaiting-employee-review → awaiting-customer-action
Step 6: Customer responds (awaiting-employee-review)
Application 1: awaiting-customer-action → awaiting-employee-review
Step 7:Employee passes it to manager
Application 1: awaiting-employee-review → awaiting-manager-approval
Step 8:Manager approves
Application 1: awaiting-manager-approval → approved
@jammybutterson-wq ➜ /workspaces
## Limitations and Future Improvements
<!-- No UI yet, 4 requirements hardcoded, extensions, reactivating inactive applications. -->
Currently, there is no UI and the four core requirements are hardcoded into the backend logic. Planned future extensions include adding support for reactivating inactive applications.