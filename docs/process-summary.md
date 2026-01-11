# Project Management Process — Summary & Copilot Spaces Guide

This file summarizes the existing OctoAcme project-management documents and provides practical steps to add this repository as a source to Copilot Spaces, plus example custom chat-mode templates for deep process analysis.
## High-level summary
- **Overview:** Purpose, scope, principles, roles, and lifecycle. Recommends adding process-specific docs into `.copilot/` for Copilot Spaces indexing.
- **Initiation:** One-pager template, initiation checklist, and decision gate to move into planning.
- **Planning:** Backlog templates, DoD, release planning, and risk register guidance.
- **Execution & Tracking:** Team rhythm, PR/CI practices, tracking metrics, and escalation paths.
- **Release & Deployment:** Release types, pre-release checklist, deployment and rollback guidance.
- **Retrospectives:** Format, action-item tracking, and follow-up cadence.
- **Risks & Communication:** Risk register format, stakeholder comms, templates, and escalation paths.
- **Roles & Personas:** Developer, Product Manager, Project Manager descriptions and suggested persona prompts for Copilot Spaces.

## Quick findings & opportunities
- Documents are clear, actionable, and well-structured — good for onboarding and consistent delivery.
- Opportunity: add a `.copilot/` folder with explicit artifacts and chat-mode definitions so Copilot Spaces can index process guidance and persona prompts.
- Opportunity: include small machine-readable templates (JSON/YAML) for Risk Register, One-pager, and Release Notes to allow quick automation.

## Add this repo as a source in Copilot Spaces (recommended steps)
1. In Copilot Spaces (web UI), add this GitHub repository as a content source (choose the repo and grant access if required).
2. To make process docs especially discoverable, create a `.copilot/` folder at the repo root and include the key artifacts you want Copilot to use:
   - `process-summary.md` (this file)
   - `one-pager-template.md` (human-readable template)
   - `chat-modes/` (custom chat-mode definitions)
3. Optionally pin or tag the most relevant files in the Copilot Spaces source configuration so the assistant prioritizes them.

## Example `.copilot/chat-modes` templates
Create a subfolder `.copilot/chat-modes/` and add JSON files per chat mode. Below are two example modes you can copy and adapt.

### 1) `process-analyst.json`
```json
{
  "name": "Process Analyst",
  "description": "Analyze project documents and produce concise, actionable improvements and checklists.",
  "systemPrompt": "You are a senior project operations analyst. Use the repository docs and project artifacts to summarize processes, find gaps, and produce concrete recommendations with owners and priorities.",
  "usageGuidelines": "Ask clarifying questions, then produce a one-page summary, a 3-item improvement list, and sample GitHub issue templates for each improvement."
}
```

### 2) `retrospective-facilitator.json`
```json
{
  "name": "Retrospective Facilitator",
  "description": "Help teams run focused retrospectives and convert actions into backlog items.",
  "systemPrompt": "You are an empathetic facilitator. Guide the team through 'What went well', 'What could be improved', and generate 2-3 prioritized action items with owners and measurable success criteria.",
  "usageGuidelines": "When asked, propose an agenda, a set of facilitation prompts, and an action item tracker that can be converted into issues."
}
```

## Example machine-readable templates (optional)
- `one-pager-template.yaml` — key fields: name, problem, objective, success_metrics, stakeholders, timeline, risks.
- `risk-register.csv` — columns: id,description,impact,likelihood,owner,mitigation,status.

## Suggested documentation updates (this repo)
- Add `.copilot/` with the chat-mode JSONs above.
- Add `templates/` with one-pager and risk-register examples (YAML/CSV) for automation.
- Add this summary (`docs/process-summary.md`) and link it from `README.md`.

## Next steps I can do for you
- Create the `.copilot/chat-modes/` files in the repository and add `one-pager-template.yaml` and `risk-register.csv` templates.
- Update `README.md` with a Copilot Spaces section linking to this summary.


If you want, I can apply these repo changes now (create the `.copilot/` chat-mode files and update the README). Tell me to proceed and I'll make the edits.
If you want, I can apply these repo changes now (create the `.copilot/` chat-mode files and update the README). Tell me to proceed and I'll make the edits.
