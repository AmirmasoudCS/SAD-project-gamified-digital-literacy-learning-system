#!/usr/bin/env python3
"""
Record an AI/LLM activity for the System Analysis and Design project.

Run from the project root:
    python record_prompt.py

The script creates prompts/records/ and writes one Markdown file per activity.
No third-party packages are required.
"""

from datetime import date
from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parent
PROMPTS_DIR = ROOT / "prompts"
RECORDS_DIR = PROMPTS_DIR / "records"


def ask(label, default=None):
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or (default or "")


def ask_multiline(label):
    print(f"\n{label}")
    print("Paste/type the text below. Enter a line containing only END to finish.")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def slug(value):
    value = re.sub(r"[^A-Za-z0-9_-]+", "-", value.strip())
    return value.strip("-_").lower() or "activity"


def ensure_readme():
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    RECORDS_DIR.mkdir(parents=True, exist_ok=True)
    readme = PROMPTS_DIR / "README.md"
    if not readme.exists():
        readme.write_text(textwrap.dedent("""\
            # LLM / AI usage records

            This folder contains the team's records of significant AI-assisted activities.

            - `records/`: one Markdown file per activity.
            - `evidence/`: optional full conversation exports, screenshots, or supporting files.

            Keep the original prompt and relevant model response accurate. Do not rewrite them
            as if they were the team's own words. Record the team's independent review and
            decision separately. Avoid including passwords, private personal data, or API keys.

            For the Phase 1 report, prepare at least one main activity record for each required
            book chapter (Chapters 4, 5, and 6 in the course guide). A single activity may include
            several prompt/response exchanges. Attach or reference the readable full conversation
            as evidence when required by the instructor.
            """), encoding="utf-8")
    (PROMPTS_DIR / "evidence").mkdir(exist_ok=True)


def main():
    ensure_readme()
    print("\n=== AI / LLM Activity Recorder ===")
    print("Record one meaningful activity, not every trivial message.\n")

    activity_id = ask("Activity ID (e.g. LLM-CH5-001)")
    if not activity_id:
        activity_id = f"LLM-{date.today().strftime('%Y%m%d')}-001"

    chapter = ask("Related chapter / phase (e.g. Chapter 5)")
    activity_title = ask("Short activity title")
    activity_date = ask("Date", date.today().isoformat())
    tool = ask("AI tool (e.g. ChatGPT, Gemini, Claude)")
    model = ask("Model name/version (if visible; otherwise write 'Not displayed')", "Not displayed")
    driver = ask("Team member who led this activity")
    reviewer = ask("Team member who reviewed the result")

    objective = ask_multiline("1) What were you trying to accomplish?")
    initial_view = ask_multiline(
        "2) What was the team's initial understanding / proposed approach BEFORE using AI?"
    )
    inputs = ask_multiline(
        "3) What context/material did you provide to the AI? Mention document names or versions."
    )

    exchanges = []
    while True:
        number = len(exchanges) + 1
        prompt = ask_multiline(f"4) Exchange {number}: exact prompt sent to the AI")
        response = ask_multiline(
            f"5) Exchange {number}: relevant AI response (paste the useful part; preserve wording)"
        )
        exchanges.append((prompt, response))
        more = ask("Add another prompt/response exchange? (y/n)", "n").lower()
        if more not in {"y", "yes"}:
            break

    decision = ask(
        "6) Team decision: accepted / modified / rejected / no change",
        "modified"
    )
    rationale = ask_multiline(
        "7) Why did the team make this decision? Include the rule, source, evidence, or reasoning used to check it."
    )
    impact = ask_multiline(
        "8) What changed in the project deliverable? Give the section, requirement ID, diagram, table, or file location. If nothing changed, explain why."
    )
    verification = ask_multiline(
        "9) How did you verify the suggestion, and what was the result?"
    )
    contribution = ask_multiline(
        "10) Briefly describe each team member's contribution / review."
    )
    evidence = ask(
        "11) Full conversation evidence filename/path (optional; place files in prompts/evidence/)"
    )

    lines = [
        f"# {activity_id}: {activity_title or 'AI-assisted activity'}",
        "",
        "## Activity details",
        f"- **Chapter / phase:** {chapter or 'Not specified'}",
        f"- **Date:** {activity_date}",
        f"- **AI tool:** {tool or 'Not specified'}",
        f"- **Model:** {model}",
        f"- **Activity leader:** {driver or 'Not specified'}",
        f"- **Reviewer:** {reviewer or 'Not specified'}",
        "",
        "## Objective",
        objective or "_Not recorded._",
        "",
        "## Team's initial understanding (before AI assistance)",
        initial_view or "_Not recorded._",
        "",
        "## Input/context supplied to the AI",
        inputs or "_Not recorded._",
        "",
        "## Prompt and response evidence",
    ]

    for i, (prompt, response) in enumerate(exchanges, start=1):
        lines.extend([
            "",
            f"### Exchange {i}",
            "**Exact prompt sent:**",
            "",
            prompt or "_Not recorded._",
            "",
            "**Relevant AI response:**",
            "",
            response or "_Not recorded._",
        ])

    lines.extend([
        "",
        "## Team review and decision",
        f"- **Decision:** {decision or 'Not recorded.'}",
        "",
        "**Reason for the decision and verification reference:**",
        "",
        rationale or "_Not recorded._",
        "",
        "**Effect on the project deliverable:**",
        "",
        impact or "_Not recorded._",
        "",
        "**Verification performed and result:**",
        "",
        verification or "_Not recorded._",
        "",
        "**Team members' contributions / review:**",
        "",
        contribution or "_Not recorded._",
        "",
        "## Full conversation evidence",
        evidence or "_No separate evidence file specified._",
        "",
        "> Keep a readable copy/export of the complete relevant conversation in `prompts/evidence/` "
        "when required. This activity summary is not a substitute for the full conversation evidence.",
        "",
    ])

    safe_id = slug(activity_id)
    filename = f"{safe_id}.md"
    output = RECORDS_DIR / filename
    counter = 2
    while output.exists():
        output = RECORDS_DIR / f"{safe_id}-{counter}.md"
        counter += 1

    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nSaved activity record:\n{output}")
    print("\nRemember to copy/export the full conversation into prompts/evidence/ if it is required.")


if __name__ == "__main__":
    main()
