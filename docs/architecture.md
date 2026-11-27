# Classroom Companion — System Architecture

## 1. Project Overview

Classroom Companion is an AI-powered classroom assignment tracking system that connects teachers and students through a Telegram bot and web dashboards.

The system allows teachers to create assignments using natural language, track student progress, send reminders, review submissions, and provide feedback.

Students can receive assignments, acknowledge them, report progress, request help, and submit their work through Telegram.

The platform provides separate teacher and student web interfaces for visibility and assignment management.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, TypeScript, Vite |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| AI / LLM | Groq API |
| Messaging | Telegram Bot API |
| Background Jobs | APScheduler |
| Authentication | Email-based authentication |
| Containerization | Docker |
| Testing | Pytest |
| API Communication | REST API |

## 3. High-Level Architecture

The application follows a modular monolithic architecture.

The frontend communicates with the FastAPI backend through REST APIs. The backend handles authentication, authorization, business logic, AI interpretation, Telegram communication, database operations, and background reminders.

Main components:

1. Teacher Web Dashboard
2. Student Web Dashboard
3. FastAPI Backend
4. AI Interpretation Service
5. Telegram Bot Integration
6. PostgreSQL Database
7. Background Reminder Scheduler

## 4. Core Domain Entities

### School
- Represents a school.
- Contains multiple classes and grades.
- Has a configured timezone.

### User
- Represents an authenticated platform user.
- Uses email-based authentication.
- Can have one or more roles.

### Class
- Belongs to a school.
- Contains students and assigned teachers.

### Teacher Membership
- Connects teachers to the classes they manage.
- Supports teachers belonging to multiple classes.

### Student
- Belongs to a school and a class.
- Can link a Telegram account through an invitation process.

### Invitation
- Used to link an unlinked student to the correct school and class.
- Must be validated before linking.
- Supports expiration and one-time use.

### Assignment
- Created by a teacher.
- Contains title, instructions, creation time, and deadline.
- Can target an individual student, a group, or an entire class.

### Submission
- Stores student submissions.
- Supports text submissions and, where implemented, file or photo references.

### Feedback
- Stores teacher feedback associated with a submission.
- Is visible to the relevant student.

### Progress Event
- Records student activity, including acknowledgement, progress updates, help requests, and blocked status.

### Reminder
- Records reminder attempts and delivery outcomes.
- Helps prevent duplicate notifications.

### Telegram Update
- Tracks processed Telegram updates to support idempotent webhook handling.

## 5. Role-Based Access Control

All authorization decisions must be enforced on the backend.

### Coordinator
- Can view school-level operational information.
- Has access only to their authorized school.
- Has minimal administrative responsibilities.

### Teacher
- Can manage assignments in authorized classes.
- Can view students and their assignment progress within those classes.
- Can review submissions and provide feedback.

### Student
- Can view only their own assignments.
- Can update their progress.
- Can submit work and view their feedback.

An authenticated user must not gain access to another school or class by changing an identifier in an API request.

## 6. Assignment Lifecycle

An assignment progresses through these states:

- Draft
- Assigned
- Acknowledged
- In Progress
- Blocked
- Submitted
- Needs Revision
- Completed
- Cancelled

Overdue is calculated from the deadline and completion status rather than being treated as an independent student action.

The backend validates every state transition.

## 7. AI Integration

Groq is used for natural-language understanding and AI-assisted communication.

AI capabilities include:

- Interpreting teacher instructions to create assignments.
- Extracting relative deadlines such as "tomorrow evening".
- Understanding student progress messages.
- Identifying blocked or help-needed situations.
- Generating concise teacher activity summaries.
- Generating contextual reminder messages.

The AI service returns structured information.

The backend validates the result before making any database changes.

AI must not independently authorize users, change access permissions, or bypass business rules.

If the instruction is unclear or the model response has low confidence, the system requests clarification.

## 8. Telegram Integration

The Telegram bot is the primary communication interface for students and teachers.

Supported interactions include:

- Receiving assignments.
- Acknowledging assignments.
- Reporting progress.
- Requesting help.
- Reporting blocked status.
- Submitting work.
- Receiving reminders.
- Receiving teacher feedback.

Students who have not linked their Telegram accounts remain in a pending state.

Account linking requires a valid invitation and explicit confirmation. Telegram usernames alone must not be used to identify or link students.

Webhook updates must be processed idempotently to avoid duplicate actions.

## 9. Reminder System

The background scheduler periodically checks assignment deadlines and student activity.

Reminder behavior depends on:

- Assignment deadline.
- Student completion status.
- Last recorded activity.
- Blocked status.
- Previous reminder attempts.
- School timezone and configured quiet hours.

Different reminder strategies are used:

- Silent student: receives a suitable progress reminder.
- Blocked student: receives a supportive message or help-oriented prompt.
- Completed student: does not receive further assignment reminders.
- Cancelled assignment: receives no further reminders.

Reminder attempts are recorded to prevent duplicate notifications.

The scheduler must recover pending reminder work after an application restart. A manual reminder trigger is also provided for demonstration and testing.

## 10. Timezone Handling

Each school has its own configured timezone.

- Store timestamps in UTC in the database.
- Interpret relative deadlines using the school's timezone.
- Display dates and times in the school's local timezone.
- Apply quiet hours using the school's timezone.

## 11. Database and Persistence

PostgreSQL is the primary persistent database.

SQLAlchemy is used for database operations and ORM models.

The database stores:

- Schools and classes.
- Users and role memberships.
- Student and teacher relationships.
- Invitations and Telegram account links.
- Assignments and targets.
- Submissions and feedback.
- Progress events and activity.
- Reminder history.
- Processed Telegram updates.

Application state must survive server restarts.

## 12. Failure Handling and Reliability

The system should handle:

- Invalid or expired invitation codes.
- Unlinked Telegram users.
- Duplicate Telegram webhook updates.
- Duplicate submission requests.
- Invalid assignment instructions.
- AI service failures.
- Telegram API failures.
- Database errors.
- Unauthorized requests.
- Scheduler restarts.

Errors should be logged clearly. Failed external operations should not silently corrupt assignment state.

## 13. Security and Privacy

- Enforce authorization on every protected backend endpoint.
- Restrict teachers to their assigned classes.
- Restrict students to their own records.
- Restrict coordinators to their own school.
- Validate invitation codes and their expiration.
- Store secrets in environment variables.
- Never commit API keys or database credentials.
- Avoid exposing private student conversations in teacher summaries.
- Validate uploaded files before accepting them.

## 14. Testing Strategy

The project will include tests for:

1. User authentication and role-based authorization.
2. School and class access restrictions.
3. Assignment creation and deadline updates.
4. Assignment lifecycle transitions.
5. Student progress and submission.
6. Duplicate webhook handling.
7. Reminder behavior for silent and blocked students.
8. AI interpretation and invalid responses.

## 15. Implementation Approach

The project will be developed in the following phases:

1. Project setup and architecture.
2. Database configuration and domain models.
3. Authentication and role-based access.
4. School, class, and student management.
5. Assignment creation and lifecycle.
6. AI-powered natural-language interpretation.
7. Telegram bot integration.
8. Background reminder scheduler.
9. Teacher and student dashboards.
10. Integration testing and Docker setup.
11. Documentation and demonstration.

## 16. Key Architectural Decision

The application uses a modular monolithic backend instead of microservices.

This keeps development, testing, deployment, and debugging manageable while maintaining clear separation between business logic, AI services, Telegram integration, database operations, and background jobs.

The AI layer assists with understanding natural language, while deterministic backend logic remains responsible for authorization, validation, persistence, and state transitions.

## 17. Detailed Domain Relationships

- A School contains multiple Classes.
- A School can have multiple Teachers and Coordinators.
- A Teacher can manage multiple Classes.
- Multiple Teachers can share the same Class.
- A Student belongs to one School and an appropriate Class.
- An Assignment belongs to a School and Class context.
- An Assignment can target an individual Student, a Group, or an entire Class.
- Each targeted Student has an independent Assignment progress record.
- Submissions and Feedback are linked to the relevant Student and Assignment.

## 18. Multiple Roles and Memberships

A user may have multiple roles, such as Teacher and Coordinator.

Permissions are evaluated using the user's role and authorized school/class membership.

A Teacher's access in one Class does not automatically grant access to another Class.

## 19. Per-Student Assignment Tracking

When an Assignment targets multiple students, each student has an independent progress record.

This allows the system to track:
- Acknowledgement.
- In-progress activity.
- Blocked status.
- Submission.
- Revision requests.
- Completion.

One student's progress must not change another student's status.

## 20. Assignment Updates and Corrections

Teachers can update assignment deadlines and instructions after assignment creation.

The system records the updated information and notifies affected students.

When an assignment is cancelled, students are notified and further reminders are stopped.

## 21. Submission Lifecycle

A Submission belongs to a specific Student and Assignment.

Teacher feedback is associated with the relevant Submission.

If revision is requested, the student can submit updated work.

Submission history should remain traceable.

## 22. Idempotency and Duplicate Prevention

Telegram updates are tracked using their unique update identifiers.

Repeated webhook requests must not create duplicate progress events or submissions.

Submission requests should use an idempotency mechanism to prevent duplicate records.

## 23. Scheduler Recovery and Observability

The reminder scheduler checks persistent database records rather than relying only on in-memory state.

After a restart, pending reminder work can be identified and processed safely.

Important events are logged:
- Assignment created or updated.
- Reminder sent or failed.
- Student submission received.
- Teacher feedback sent.
- AI service failure.
- Unauthorized access attempt.