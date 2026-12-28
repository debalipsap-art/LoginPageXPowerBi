# AI-assisted development practice

The project owner describes an AI-assisted development process. Git provides evidence of code changes. It cannot establish which model, prompt or reviewer produced an individual line. The following is a recommended workflow for Summit.

## Turn an idea into a reviewed change

1. **Describe the outcome.** Ask for a narrow behavior such as preserving dashboard filters across tabs. Identify the expected result and a failure case.
2. **Supply safe context.** Share the relevant function, public field names and synthetic records. Exclude environment files, account data, database storage and raw logs.
3. **Trace dependencies.** Ask the assistant to map the control to `update()`, the report route and `metrics()` before suggesting changes.
4. **Review a small diff.** Check escaping, form tokens, SQL placeholders, permissions, empty selections and image packaging. A human should confirm the business meaning of each measure.
5. **Verify independently.** Use the [isolated scenario](TESTING.md) and visual checks. Compare a filtered example against source rows. Record failures as well as successes.
6. **Document decisions.** Distinguish source evidence from inferred rationale. Include review notes with the proposed change.

## Example review lesson

The greeting changed in one commit and its test changed in the next. A useful assistant can flag the coupling in advance. Reviewers should verify the new wording is intentional before updating an assertion. A passing string assertion alone says little about the usability of the page.

[Reconstructed prompts](PROMPTS.md) · [Agent guidance](../AGENTS.md)

[Documentation index](INDEX.md)
