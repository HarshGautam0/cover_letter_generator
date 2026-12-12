
# Cover Letter Generator

A privacy-friendly Cover Letter Generator that helps users create professional, tailored cover letters using their resume and job description.

This repository contains two components:

1. **Cover Letter Designer** – A browser-based application.
2. **Agensi AI Agent Skill** – An AI agent skill for generating professional cover letters.

---

## Features

### Browser Application

- **Resume Upload:** Supports PDF and DOCX resumes.
- **Tailored Letters:** Matches resume skills and experience with job requirements.
- **Three Templates:** Classic, Modern, and Minimal.
- **PDF Download:** Exports professional A4 cover letters.
- **Editable Preview:** Edit generated cover letter content.
- **Saved Letters:** Save and reload letters in browser storage.
- **Copy Text:** Copy generated letter content.
- **Privacy-Friendly:** Resume processing happens locally in the browser.

### AI Agent Skill

- Generates professional cover letters.
- Uses resume information and job descriptions.
- Highlights relevant skills and experience.
- Supports Classic, Modern, and Minimal styles.
- Generates PDF cover letters using Python.
- Includes input documentation and example files.

---

## Repository Structure

```text
cover_letter_generator/
│
├── index.html
├── designer.html
├── app.js
├── style.css
├── favicon.ico
├── README.md
│
└── agents-skill/
    ├── SKILL.md
    ├── README.md
    │
    ├── scripts/
    │   ├── create_cover_letter.py
    │   └── requirements.txt
    │
    ├── references/
    │   └── input-format.md
    │
    ├── examples/
    │   └── sample-input.json
    │
    └── templates/
        ├── README.md
        ├── classic.md
        ├── modern.md
        └── minimal.md
```

---

## Part 1: Browser Application

### Requirements

- Modern web browser (Chrome, Firefox, Edge, or Safari).
- Internet connection for loading external libraries.

### How to Run

1. Download or clone this repository.
2. Open `index.html` in your browser.
3. Click **Start designing**.
4. Upload your resume.
5. Enter the job and company details.
6. Select a cover letter template.
7. Generate, edit, and download your cover letter.

---

## Part 2: Agensi AI Agent Skill

The `agents-skill/` directory contains the AI agent skill package.

### Skill Features

- Resume-based cover letter generation.
- Job-description-based customization.
- Professional writing and formatting.
- Three cover letter design styles.
- PDF document generation.

### Supported Templates

| Template | Description |
|---|---|
| Classic | Traditional and formal design |
| Modern | Contemporary design with a navy header |
| Minimal | Clean and simple layout |

### Requirements

- Python installed on the local system.
- Python packages listed in `agents-skill/scripts/requirements.txt`.
- An AI agent environment that supports the skill format.

### Installation

1. Open the `agents-skill/` directory.
2. Follow the installation instructions in `SKILL.md`.
3. Install the required Python packages.
4. Provide the resume and job information in the documented input format.
5. Follow the skill instructions to generate a cover letter.

For detailed instructions, see:

- [Skill Instructions](agents-skill/SKILL.md)
- [Skill Documentation](agents-skill/README.md)
- [Input Format](agents-skill/references/input-format.md)

---

## Template Documentation

The three template descriptions are available in:

- [Classic Template](agents-skill/templates/classic.md)
- [Modern Template](agents-skill/templates/modern.md)
- [Minimal Template](agents-skill/templates/minimal.md)

---

## Privacy

### Browser Application

Resume information is processed locally in the browser. Saved letters are stored in browser local storage.

### AI Agent Skill

The Python generator processes the supplied information locally. When using an AI agent, information provided to that agent may be processed according to that agent provider's privacy policies.

---

## Limitations

- Scanned resumes without selectable text may not be parsed.
- Resume extraction may require manual corrections.
- Generated cover letters should always be reviewed before submission.
- The AI agent skill currently generates PDF documents.
- Python and its required packages must be installed to run the skill's local generator.

---

## Testing

Before using the skill in production, test:

- Resume information extraction.
- Job-description matching.
- Cover letter content accuracy.
- All three template styles.
- PDF generation.
- Missing or invalid input handling.

---

## Agensi Submission

The AI agent skill is prepared as a separate package for Agensi.

The submission ZIP must contain `SKILL.md` directly at its root, with valid frontmatter containing a name and description.

Supporting scripts, references, examples, and templates can be included in the ZIP.

---

## Acknowledgements

- [PDF.js](https://mozilla.github.io/pdf.js/)
- [Mammoth.js](https://github.com/mwilliamson/mammoth.js)
- [jsPDF](https://github.com/parallax/jsPDF)

---

## Licence

Add your preferred open-source licence before distributing the project.

---

**Project:** Cover Letter Generator  
**Repository:** https://github.com/HarshGautam0/cover_letter_generator
