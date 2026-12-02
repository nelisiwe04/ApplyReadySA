# ApplyReady SA â€” Project Brief

## 1. Project overview

**Project name:** ApplyReady SA  
**Audience:** Tshwane University of Technology (TUT) students  
**Product type:** Responsive web application prototype  
**Purpose:** Help students organize bursary and internship opportunities, understand published eligibility requirements, prepare application documents, and keep track of deadlines and progress.

## 2. Problem statement

TUT students often find bursary and internship opportunities across multiple websites. They may struggle to confirm whether they qualify, keep track of application requirements, and meet deadlines. Eligible students can miss opportunities because information and application tasks are spread across different places.

ApplyReady SA brings opportunity information and personal application tasks into one organized workspace. Students can review requirements, perform an informational eligibility self-check, save opportunities, track documents, and manage application progress.

## 3. Project goal

Deliver a simple, accessible prototype that demonstrates the complete student workflow from discovering an opportunity to preparing and tracking an application.

### Success indicators for a student project

- A student can find a listing using search or type filters.
- A student can review its eligibility criteria and required documents.
- A student can save a listing and add it to the application tracker.
- A student can check off documents and update application status.
- The interface clearly distinguishes sample data from verified opportunities.

## 4. Users and needs

### Primary user: TUT student

- Wants opportunities relevant to their study area and career stage.
- Needs eligibility and deadline details in a clear format.
- Needs a checklist for documents and application preparation.
- Wants to remember which applications are in progress or submitted.

### Future administrative user: opportunity reviewer

- Needs to add, edit, verify, and archive listings.
- Needs to record the official source and last verification date.
- Needs to prevent expired or unverified listings from appearing as current.

The first prototype focuses on the student workflow; the reviewer workflow is a proposed future feature.

## 5. MVP scope

### Included

1. Opportunity catalogue for bursaries and internships.
2. Search by title, provider, field, or keywords.
3. Filters by opportunity type and saved status.
4. Opportunity details, including criteria, documents, amount or stipend, location, and deadline.
5. Informational eligibility self-check.
6. Save and unsave opportunities.
7. Application tracker with document checklist and status.
8. Overview of saved listings, active applications, and tracked deadlines.
9. Responsive layout for desktop and mobile.
10. Account sign-in and sign-up, backend sessions, and per-account saved state in SQLite.
11. Explainable opportunity suggestions based on study-field keywords.

### Not included in this first prototype

- Cloud synchronization or institutional single sign-on.
- Live scraping or automatic collection of listings.
- Actual eligibility decisions or provider endorsements.
- Submission of applications to external providers.
- Admin review portal and database.
- Notifications by email, SMS, or push.

## 6. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall display a catalogue of opportunity listings. |
| FR-02 | The student shall be able to search listings by title, provider, field, and keywords. |
| FR-03 | The student shall be able to filter by bursary, internship, or saved status. |
| FR-04 | The system shall display provider, field, closing date, location, and description for each listing. |
| FR-05 | The system shall display eligibility criteria and required documents in the detail view. |
| FR-06 | The student shall be able to complete an informational eligibility self-check. |
| FR-07 | The student shall be able to save and remove a listing from their shortlist. |
| FR-08 | The student shall be able to add an opportunity to the application tracker. |
| FR-09 | The student shall be able to mark required documents as ready. |
| FR-10 | The student shall be able to update an application status. |
| FR-11 | The system shall show upcoming deadlines for tracked applications. |
| FR-12 | The system shall persist student application data in the account's database record. |
| FR-13 | The system shall identify sample listings as unverified demonstration data. |
| FR-14 | The system shall allow a student to create an account, sign in, and sign out. |
| FR-15 | The system shall return explainable study-field matching suggestions. |

## 7. Non-functional requirements

- **Usability:** Common actions should be clear and require minimal steps.
- **Accessibility:** Use semantic controls, visible labels, keyboard navigation, and readable contrast; further accessibility review is needed before release.
- **Responsive design:** Core screens should work at desktop and mobile widths.
- **Privacy:** Explain how account and application data is stored and avoid collecting unnecessary sensitive data.
- **Reliability:** Invalid or unavailable database state should produce a clear error without exposing another student's information.
- **Accuracy:** Eligibility language should reproduce provider criteria carefully and must not imply guaranteed qualification.
- **Maintainability:** Keep sample opportunity data separate from interface logic where practical.

## 8. Core user stories

- As a TUT student, I want to search opportunities by my field so I can find relevant options quickly.
- As a student, I want to see the deadline and requirements so I can decide whether to apply.
- As a student, I want to save promising opportunities so I can compare them later.
- As an applicant, I want a document checklist so I can prepare a complete application.
- As an applicant, I want to track status and deadlines so I know what needs attention.
- As an opportunity reviewer, I want to record the official source and verification date so students can assess whether a listing is trustworthy.

## 9. Main data entities

### Opportunity

`id`, `name`, `provider`, `type`, `field`, `deadline`, `amount`, `location`, `description`, `eligibilityCriteria[]`, `requiredDocuments[]`, `officialSourceUrl`, `verifiedAt`, `status`.

### Student opportunity record

`opportunityId`, `saved`, `applicationStatus`, `documentChecklist[]`, `notes`, `updatedAt`.

The prototype uses sample records in an SQLite database and stores each student's private application state separately. Opportunity source and verification fields are included for future use; demo records have no verified source.

## 10. Proposed technical approach

The current prototype uses HTML, CSS, JavaScript, a Python standard-library backend, and SQLite. This keeps setup lightweight while supporting server-side accounts and per-user data. If the assignment requires a framework, MongoDB, or another stack, adapt the implementation to the course specification.

Possible future architecture:

- Front end: React or a stack specified by the course.
- Back end: REST API for opportunities and student records.
- Database: SQLite tables for users, sessions, opportunities, and student state (or MongoDB collections if required by the brief).
- Authentication: email and password sign-in with server-side sessions in the prototype.
- Listing governance: admin review, official source URL, verification date, expiry date, and audit trail.

## 11. Verification and safety of listings

The demo listings are fictional examples and are not verified bursaries or jobs. A real deployment needs an editorial process: use the provider's official source, record when it was checked, confirm application dates and eligibility, review links periodically, and label expired or uncertain listings. The self-check must remain guidance; only the provider can make an official eligibility decision.

## 12. Milestones

1. **Confirm the brief:** Gather the assignment rubric, stack constraints, and submission format.
2. **Validate needs:** Ask a small group of TUT students how they currently discover and manage applications.
3. **Prototype:** Build authentication, catalogue, opportunity details, self-check, saved list, and application tracker.
4. **Populate verified content:** Replace demo records only with sourced, reviewed listings.
5. **Review:** Evaluate usability, keyboard access, mobile layout, and data handling.
6. **Extend if required:** Add a reviewer workflow, production hosting, or any stack required by the brief.
7. **Submit:** Prepare report, diagrams, screenshots, and demonstration notes to match the marking rubric.

## 13. Open questions for the assignment

- What programming languages, framework, or database does the course require?
- Is the expected deliverable a proposal, a working prototype, a deployed system, or all three?
- What report sections and diagrams are required by the rubric?
- Should the project use real opportunities? If yes, which sources can be approved and maintained?

