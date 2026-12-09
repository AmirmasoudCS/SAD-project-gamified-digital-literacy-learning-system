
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
