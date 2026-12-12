
# Cover Letter Generator — Agensi Skill Package

An agent-neutral skill package for creating truthful, tailored cover letters from a resume and a job description. The ZIP is structured for Agensi submission, with `SKILL.md` at the archive root.

## Capabilities

- Guides an AI agent through reading a PDF or DOCX resume (subject to the host agent's file-reading capabilities).
- Matches relevant, evidence-backed experience to a job description.
- Produces an editable draft for user review before export.
- Exports a polished A4 PDF in Classic, Modern, or Minimal style.
- Includes a local Python PDF renderer; it does not send resume data to an external API.

## Important scope

This is an agent skill plus a PDF-formatting script, not a standalone application and not the original browser-based GitHub app. The host agent performs resume analysis and cover-letter writing. The Python script formats the completed letter from JSON. Compatibility depends on each host's skill support and local Python environment; do not assume untested hosts are supported.

## Requirements

- Python 3.9 or later
- `reportlab>=4.0,<5.0` (see `scripts/requirements.txt`)
- A host agent that supports installing and invoking skill packages and can read the user's resume file, or can accept pasted resume text.

## Test locally

From the extracted package directory:

```bash
python -m pip install -r scripts/requirements.txt
python scripts/create_cover_letter.py examples/sample-input.json --output sample.pdf
```

The command should create a non-empty `sample.pdf`. The sample uses fictional details.

## ZIP structure

`SKILL.md` is at the ZIP root, as required by the Agensi submission instructions provided to the author. Do not add an extra enclosing folder when creating the ZIP.
