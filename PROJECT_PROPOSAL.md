# ApplyReady SA â€” Project Proposal

> **Draft for adaptation.** Add your name, student number, module, supervisor, and submission date. Check the assignment brief and marking rubric before submitting; this draft does not claim that user research or formal evaluation has already taken place.

## Cover page details

- **Project title:** ApplyReady SA: A Web Application for Organizing Student Bursary and Internship Applications
- **Student:** [Your name]
- **Student number:** [Your student number]
- **Programme / module:** [Programme and module]
- **Supervisor / lecturer:** [Name]
- **Institution:** Tshwane University of Technology
- **Submission date:** [Date]

## 1. Introduction

Funding and work experience can help students continue their studies and prepare for employment. Information about bursaries and internships is often published across separate provider websites and notices. Students must identify relevant opportunities, interpret eligibility requirements, prepare documents, and remember closing dates. Managing these steps separately can make it harder to stay organized.

ApplyReady SA is a proposed web application that gives students one workspace to browse opportunity listings, review eligibility requirements, keep a document checklist, and track application progress. The project will first deliver a prototype for the student workflow. Any opportunity data used in a real deployment must come from official sources and be checked regularly.

## 2. Problem statement

TUT students often find bursary and internship opportunities across multiple websites, but may struggle to confirm whether they qualify, keep track of application requirements, and meet deadlines. This can cause eligible students to miss opportunities. ApplyReady SA will help students organize verified opportunities, understand eligibility requirements, and manage each application through to submission.

## 3. Aim

To design and develop a responsive web application prototype that helps TUT students organize bursary and internship opportunities and manage the preparation and progress of their applications.

## 4. Objectives

1. Identify the information students need when evaluating bursaries and internships.
2. Define a clear opportunity format for provider, study field, eligibility, required documents, closing date, and official source.
3. Build a searchable catalogue with filters for opportunity type and saved listings.
4. Provide an informational eligibility self-check that points students back to the official provider requirements.
5. Provide a personal tracker for saved opportunities, required documents, deadlines, and application status.
6. Evaluate the prototype with a small number of representative users or an agreed usability review, subject to course requirements and participant consent.

## 5. Research / development questions

- What information do students need to decide whether an opportunity is relevant?
- Which application preparation tasks are most useful to track in one place?
- Can a student find an opportunity and understand its requirements using the prototype?
- Which usability or accessibility issues should be addressed before a later implementation?

## 6. Proposed solution

ApplyReady SA will organize opportunity information in a common format. A student can search by title, provider, study field, and keywords, then filter by bursary or internship. The detail view presents criteria, documents, amount or stipend, location, and deadline. A self-check summarizes the student's answers but does not make an official eligibility decision. Students can save a listing, add it to a tracker, check off prepared documents, and update its status.

The current prototype uses fictional sample listings, a Python backend, account sessions, and SQLite persistence for student tracking data. It is suitable for demonstrating the workflow, not for publishing live opportunities or storing sensitive personal information. It does not provide cross-device sync beyond access to the same local database/server.

## 7. Scope

### In scope

- Responsive student-facing web interface.
- Opportunity catalogue, search, and basic filters.
- Detail view with eligibility and document information.
- Informational self-check.
- Saved opportunities and application tracking.
- Document checklist, status selection, and deadline overview.
- Clear labeling of demo or unverified content.

### Out of scope for the first version

- Automatic scraping of third-party websites.
- Submitting applications to providers.
- Eligibility decisions or guarantees.
- Cloud storage and institutional single sign-on.
- Administrative content-review dashboard.
- Email, SMS, or push notifications.

These could be considered in a later phase if the assignment requires them and the data, privacy, and technical requirements are defined.

## 8. Development methodology

An iterative prototyping approach is proposed:

1. **Requirements:** Review the course brief and gather student needs through a small interview or questionnaire if permitted.
2. **Design:** Define user stories, data fields, navigation, and low-fidelity screen sketches.
3. **Prototype:** Implement the student workflow and use sample records clearly labeled as fictional.
4. **Review:** Ask representative users to complete a short set of tasks, or use the evaluation method required by the module.
5. **Refine:** Prioritize issues found during review and document changes.
6. **Prepare submission:** Complete the report, diagrams, screenshots, references, and demonstration according to the rubric.

No research participants have been consulted as part of this draft. If participant feedback is collected, follow the lecturer's guidance on consent, privacy, and research ethics.

## 9. Requirements summary

### Functional

- Display bursary and internship listings.
- Search and filter listings.
- Show requirements, deadlines, provider, and source details.
- Offer an informational criteria self-check.
- Save and remove listings from a shortlist.
- Track application status and document preparation.
- Show deadlines for tracked opportunities.
- Persist student preferences and application progress in their account record.
- Create an account, sign in, sign out, and retrieve explainable study-field matches.

### Quality requirements

- Work on common desktop and mobile screen sizes.
- Use clear language and readable layouts.
- Support keyboard access to key controls.
- Explain how prototype data is stored.
- Avoid presenting sample listings as verified or eligibility results as official decisions.

## 10. Proposed tools and technology

The current prototype uses HTML, CSS, and JavaScript with a Python standard-library backend and SQLite database. The final stack should follow the lecturer's requirements. If a different backend or MongoDB is required, the database and API can be migrated to that stack.

## 11. Evaluation plan

Evaluation should be matched to the module rubric. A possible usability review could ask a few TUT students to:

1. Find an internship related to their study area.
2. Identify its deadline and required documents.
3. Complete the self-check.
4. Save the opportunity and add it to the tracker.
5. Mark one document as prepared and change application status.

Observe whether participants complete each task, where they hesitate, and what information they expect to see. Ask short follow-up questions about clarity and usefulness. Do not collect unnecessary personal details. Report the number and profile of participants accurately, and do not generalize results beyond the evaluation group.

## 12. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Listings become outdated | Store official source and verification date; recheck listings and remove expired records. |
| Students treat self-check as an official decision | Use clear wording that only the provider determines eligibility. |
| Sample information is mistaken for a real opportunity | Label all demo records prominently and replace only with confirmed official data. |
| Personal application data is exposed on a shared device | Explain local storage behavior, avoid sensitive data, and provide a clear-data option in a later iteration. |
| Assignment requirements differ from the proposed stack | Confirm the rubric and required tools before expanding the implementation. |

## 13. Preliminary work plan

| Phase | Activity | Deliverable |
|---|---|---|
| 1 | Confirm rubric and refine requirements | Approved scope and requirements |
| 2 | Gather user needs and sketch workflow | User stories and design sketches |
| 3 | Implement core prototype | Working student-facing MVP |
| 4 | Review usability and accessibility | Findings and prioritized changes |
| 5 | Refine and prepare project evidence | Updated prototype and screenshots |
| 6 | Complete final report and demonstration | Submission package |

Add actual dates and durations once the course deadline and required deliverables are known.

## 14. Expected outcome

The expected outcome is a working prototype and supporting documentation that demonstrate how a student can organize opportunities and prepare applications in one place. The prototype can show the workflow, but a production service would additionally require verified listing operations, secure accounts, backend storage, privacy review, and ongoing maintenance.

## 15. References

Add references required by your department's citation style. For the final version, cite sources used for background claims, research methods, design standards, and any real opportunity listings. Do not cite the fictional prototype records as evidence of available funding or employment.

