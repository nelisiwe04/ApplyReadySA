# ApplyReady SA â€” Design Notes

## Navigation map

```mermaid
flowchart TD
    O[Overview] --> C[Opportunity catalogue]
    O --> T[Application tracker]
    O --> S[Saved opportunities]
    C --> D[Opportunity details]
    S --> D
    D --> E[Eligibility self-check]
    D --> K[Document checklist]
    D --> T
    T --> D
```

## Student journey

```mermaid
flowchart LR
    A[Discover listing] --> B{Relevant?}
    B -- No --> C[Adjust search or filters]
    C --> A
    B -- Yes --> D[Review official criteria and deadline]
    D --> E[Self-check answers]
    E --> F[Save or track]
    F --> G[Prepare required documents]
    G --> H[Update application status]
    H --> I[Submit through provider]
```

ApplyReady SA organizes preparation and tracking. In this prototype, submission takes place with the opportunity provider; the app does not submit applications on the student's behalf.

## Conceptual data model

```mermaid
erDiagram
    OPPORTUNITY ||--o{ OPPORTUNITY_CRITERION : has
    OPPORTUNITY ||--o{ REQUIRED_DOCUMENT : requests
    OPPORTUNITY ||--o{ APPLICATION : tracked_as
    STUDENT ||--o{ APPLICATION : manages
    APPLICATION ||--o{ DOCUMENT_PROGRESS : tracks
    OPPORTUNITY }o--|| SOURCE : published_by

    STUDENT {
      string student_id
      string display_name
    }
    OPPORTUNITY {
      string opportunity_id
      string title
      string type
      string field
      date deadline
      string status
      date verified_at
    }
    SOURCE {
      string source_id
      string provider_name
      string official_url
    }
    OPPORTUNITY_CRITERION {
      string criterion_id
      string text
    }
    REQUIRED_DOCUMENT {
      string document_id
      string document_name
    }
    APPLICATION {
      string application_id
      string status
      string notes
      date updated_at
    }
    DOCUMENT_PROGRESS {
      string document_id
      boolean is_ready
    }
```

The diagram describes a possible backend data model, not the current local-storage implementation. A production design should define access controls, retention, and deletion for personal records.

## Screen inventory

| Screen | Main purpose | Key actions |
|---|---|---|
| Overview | Summarize opportunities and tracked activity | Explore listings, review upcoming deadlines |
| Opportunities | Search and filter catalogue | Search, filter, sort, open details, save |
| Opportunity details | Explain one listing and its requirements | Self-check, check off documents, add to tracker |
| My applications | Show each tracked application | Update status, open checklist |
| Saved | Keep a shortlist | Reopen details or remove a saved item |

## Status model

```mermaid
stateDiagram-v2
    [*] --> NotStarted
    NotStarted --> Preparing
    Preparing --> ReadyToSubmit
    ReadyToSubmit --> Submitted
    Preparing --> NotStarted
    ReadyToSubmit --> Preparing
```

The prototype's status labels use spaces (â€œNot startedâ€, â€œReady to submitâ€). A later version may add provider outcomes such as â€œAwardedâ€ or â€œUnsuccessfulâ€ only if those are useful and consistently maintained by students.

