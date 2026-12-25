# Review a Created File with GitHub Copilot

Use this prompt in GitHub Copilot Chat in VS Code after creating or changing a file:

```text
Review the file `COPILOT_REVIEW_EXAMPLE.md` in this repository.
Check it for incorrect Copilot instructions, unclear steps, and Markdown problems.
Do not change the file. Return a short list of findings, ordered by severity,
with the file and relevant line number for each finding.
```

For the file you just created, replace `COPILOT_REVIEW_EXAMPLE.md` with that file's
repository-relative path. A prompt with a specific file and clear review constraints
produces more useful findings than asking Copilot to "review everything."
