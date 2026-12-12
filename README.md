# SAD-project-gamified-digital-literacy-learning-system

A System Analysis and Design project focused on designing a web-based educational platform that helps university students improve their digital literacy through interactive learning content and simulated missions.

**Team Members:**
- Fatemeh Alidosti
- Amirmasoud Mohammadian

## Project Overview

The system covers three main digital literacy topics:

- **Account Protection:** Password security, multi-factor authentication, and recognizing unauthorized access.
- **Privacy:** Personal information sharing, privacy settings, and application permissions.
- **Suspicious Messages and Information:** Identifying fraudulent messages, suspicious links, and evaluating information credibility.

The project focuses on requirements engineering, domain modeling, and architectural design. It does not require a complete software implementation.

## Repository Structure

| Directory | Description |
|---|---|
| `SRS/` | Software Requirements Specification |
| `Domain_Modeling/` | Domain model diagrams, classes, attributes, and design decisions |
| `Architectural_Design/` | Architectural objectives, system classification, architecture selection, subsystem design, and architectural review |
| `project_specifications/` | Project guidelines and specification documents |
| `scripts/prompts/records/` | Recorded prompts and LLM activity documentation |
| `scripts/prompts/evidence/` | Supporting evidence for LLM activities |

## Architectural Design

<div>
    <img src="assets/n_tier.png" width=100%>
</div>

The proposed architecture follows the **N-Tier Architectural Style**, organized into five layers:

1. Graphical User Interface
2. Controller
3. Business Objects
4. Database
5. Network Communication

The business logic is organized into eight functional subsystems based on the SRS requirements.

## Prompt Records

The `scripts/prompts/records/` directory contains Markdown records documenting the prompts used during the project.

To combine all records into a single PDF:

```bash
python scripts/combine_prompt_records.py
```

The generated PDF is saved as:

```text
scripts/prompts/prompt_records.pdf
```

## Project Scope

This repository contains the analysis and design deliverables for the academic System Analysis and Design project, including requirements specifications, domain modeling, architectural documentation, diagrams, and LLM activity records.