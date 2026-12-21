# Copilot Instructions

## Project Overview

This project is a Time-Off Management System designed to help employees request leave and managers review, approve, or reject requests.

The application addresses the following business problems:

- No proper channel for requesting time off
- Poor management of requests and decisions
- Difficulty tracking leave request status
- Managers might need continuous reminders by employees
- Additional administrative work for managers (drafting decision response)
- Excessive administrative effort
- No access to past request and decisions
- Lost count of remaining leave

The system should provide a complete workflow from leave request submission to manager approval.

---

## Technology Stack

### Reverse Proxy
- Nginx

### Frontend
- React
- React Router
- Axios
- Vite

### Backend
- Python
- Django
- Django REST Framework (DRF)

### Database
- PostgreSQL

#### Database schema explain
- user has a role (employee, manager, admin) from table `roles`
- employee is a user
- employee belongs to a department
- employee can have multiple leave requests
- leave request has a leave type from table `leave_types`
- every leave request has a request decision in table `request_decisions`
- every request decision i made by an employee from table `employees` with role manager

#### Database Schema
Roles:
- id (PK)
- name (employee, manager, admin)

Users:
- id (PK)
- email
- password
- role_id (FK to Roles.id)

Departments:
- id (PK)
- name

Employees:
- id (PK)
- user_id (FK to Users.id)
- department_id (FK to Departments.id)
- first_name
- last_name

LeaveTypes:
- id (PK)
- name
- permitted_days_per_year
- description

LeaveRequests:
- id (PK)
- employee_id (FK to Employees.id)
- leave_type_id (FK to LeaveTypes.id)
- start_date
- end_date
- total _days
- reason

RequestDecisions:
- id (PK)
- leave_request_id (FK to LeaveRequests.id)
- approver (FK to Employees.id)
- status (pending, approved, rejected)
- comments

#### Database Relationships
- role has many users, user has only one role
- user is an employee
- employee belongs to a department only
- employee has many leave requests
- one leave request belongs to an employee only
- each leave request has one leave type only
- each leave request has one request decision only
- each request decision is made by one employee with role manager only

### Authentication
- JWT Authentication
- Role-based authorization

### Infrastructure
- Docker
- Docker Compose
- Dockerfile

All application services (Nginx, React, Django, and PostgreSQL) must run inside Docker containers and be orchestrated with Docker Compose.

---

## Development Approach

The developer has prior experience with React but limited experience with:

- Django
- Django REST Framework
- PostgreSQL
- Docker

When generating code:

- Prefer beginner level solutions.
- Explain Django conventions when relevant.
- Include comments to explain the purpose and functionality of the code
- Avoid overly complex patterns or premature optimization.
- Favor readability and maintainability.

---

## User Roles

### Employee

Can:
- Login
- View dashboard
- Submit leave requests
- View leave balance
- View request history
- Cancel pending requests
- Drop or Edit pending requests

### Manager

Can:
- Login
- Review leave requests
- Approve requests
- Reject requests
- View employee leave balance
- View employee leave history

### Admin

Can:
- Change users role
- Manage leave types
- View all leave requests
- View all Approved/Rejected requests

---

## Top Priority Features

Focus on completing these features first:

1. Authentication
3. Leave Request Submission
4. Leave Approval/Rejection
5. Leave Balance Tracking
6. Status Tracking
7. Request History

Avoid implementing advanced features unless requested.

Examples of non-priority features:

- Users management
- Types of leaves management
- Department Management
- Notification by email
- Multi-level approvals
- Reporting dashboards

---

## Business Rules

- Employees can only view and manage their own requests.
- Managers can only review requests assigned to them.
- Leave requests must have valid start and end dates.
- Leave requests cannot exceed available leave balance.
- Rejected requests do not affect leave balance.
- Managers are employee with role manager
- Manager can approve request to employees of their department only
- Each leave type have it's own limited number an employee can take

---

## Project Structure

Recommended structure:

```

project-root/
│
├── .github/
│
├── api/
│
├── ui/
│
├── docker/
│
├── docker-compose.yml
│
└── README.md

```
