# Product requirements document

**Objective** — Give a first-time reviewer a guided way to compare retail sales and profitability while demonstrating authenticated access. This is a reconstruction of the shipped experience.

## User journeys and acceptance

| Journey | Observable success | Specification |
|---|---|---|
| Visitor creates an account | Registration returns to sign-in with confirmation. Duplicate email receives feedback. | A1 |
| Returning user opens a report | Greeting uses the registered name and links to a separate dashboard. | A2 |
| Analyst compares periods | Three South Furniture shortcuts change all filters together. Reset restores the full sample. | R1, R2 |
| Reviewer leaves a shared browser | Sign-out returns to sign-in and protected requests lose access. | A3 |

## Scope and evaluation

Users share a read-only sample. There is no upload, role editor, custom saved-view persistence or embedded external BI service. The operator manages the database outside the interface.

For a proposed usability trial, observe whether a first-time user can identify a loss-making selection and return to the full report unaided. Record errors and time to completion with consent. No adoption or time-saving measurements are available.

[Software requirements](SRS.md) · [User manual](USER_MANUAL.md)

[Documentation index](INDEX.md)
