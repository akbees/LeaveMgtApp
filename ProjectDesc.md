# LeaveMgtApp
A Leave Management Application

---

# Overview

The Time-Off Management System is a web application designed to streamline the leave request and approval process within an organization.

The system addresses common problems associated with informal channel leave management processes, such as requests submitted through emails or chat messages, difficulty tracking request status, lack of visibility into leave balances, and challenges faced by managers when reviewing and communicating leave decisions.

The application provides a centralized platform for employees, managers, and administrators to manage leave requests efficiently and transparently.

---

# Business Problem

Many organizations manage employee leave requests through informal communication channels such as emails, instant messaging applications, or verbal conversations. This often results in:

- Lost or overlooked requests
- Difficulty tracking request status & leave balance
- Uncertainty regarding leave balances
- Poor visibility of approval decisions
- Lack of historical records
- Manual administrative work
- Inefficient communication between employees and managers

This project aims to provide a structured and reliable workflow for managing time-off requests.

---

# Objectives

- Centralize leave request management
- Simplify approval workflows for managers
- Maintain accurate leave balances
- Provide request history and auditability
- Reduce administrative effort

---

# User Roles

## Employee

Employees can:

- Submit leave requests
- View leave balances
- Track request status
- View past leave records
- drop or edit pending requests
- Manage their profile

---

## Manager

Managers can:

- Review leave requests
- Approve requests
- Reject requests
- Provide comments
- View employee leave history

---

## Administrator

Administrators can:

- Manage employee records
- Manage leave types
- Assign user role
- View reports

---

# Core Workflows

## Authentication

- user registration as employee
- User Login

## Employee Workflows

- Make Leave Request
- Track Leave Request Status
- View Leave History
- drop  or edit pending Leave Request

## Manager Workflows

- Review Requests
- Approve Requests
- Reject Requests
- View employees leave history 

## Administrator Workflows

- aSSIGN USER role
- Manage Leave Types
- Manage Employees

---

# Business Rules

- Employees can only view and manage their own requests.
- Managers can only review requests assigned to them.
- Leave requests must have valid start and end dates.
- Leave requests cannot exceed available leave balance.
- Rejected requests do not affect leave balance.
- Managers are employee with role manager
- Manager can approve request to employees of their department only
- Each leave type have it's own limited number an employee can take

---

# Top Priority Features

The following features are prioritized for the initial release:

- User authentication
- Leave request submission
- Leave approval and rejection
- Leave Status tracking
- Leave balance tracking
- Request history

---

## Risk and Edge Cases

- Insufficient leave balance
- Employee request for leave of type they are not entitled to take
- Overlapping leave requests
- Invalid date ranges
- department might not have a user assigned as manager

---

## Database Design

Main entities include:

- Roles
- Users
- Employees
- Departments
- LeaveTypes
- LeaveRequests
- LeaveDecisions

Refer to the ER diagram (erD.png) for entity relationships.

---

## Future Enhancements
- User management
- Manage what type of leave employee is entitled to take
- Department management
- Email notifications
- Reminder notification to manager
- Advanced reporting and analytics

---

## Technology Stack

### Dev Environment
- Docker Containers

### Frontend
- React

### Backend
- Django Python

### Database
- PostgreSQL

### Authentication
- JWT Authentication
- Access token validity = 5 minutes
- Refresh token validity = 1 day

---
