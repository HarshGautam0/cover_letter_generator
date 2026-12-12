Input JSON format
The agent prepares one JSON file containing these fields:
{
  "candidate": {
    "name": "Candidate Name",
    "email": "candidate@example.com",
    "phone": "+1 555 0100",
    "location": "City, Country"
  },
  "company": {
    "name": "Example Company",
    "job_title": "Software Engineer",
    "hiring_manager": "Hiring Manager"
  },
  "template": "modern",
  "date": "12 December 2026",
  "body": "Dear Hiring Manager,\n\nI am applying for ..."
}
Required:
candidate.name
company.name
company.job_title
body
Optional:
candidate.email, candidate.phone, candidate.location
company.hiring_manager
template: classic, modern, or minimal (defaults to modern)
date (defaults to today's date)
Keep body as plain text with blank lines between paragraphs. Do not include the candidate's address or contact details unless they are present in the resume or explicitly provided by the user.
Data handling
Use only information supplied by the user or present in the resume.
Do not add personal contact details that are not provided.
body should contain the complete letter text, including salutation and paragraphs; the renderer adds the date, recipient/company block, subject line, and sign-off.
Escape is handled by the renderer; provide plain text rather than HTML.
