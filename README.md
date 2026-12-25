# AI Job Application Agent

A public, open-source **review-first job application assistant**. This starter project ranks job listings against your stated skills, drafts an editable cover letter, and logs opportunities without claiming to apply for you.

## What works today

- Rank listings from a CSV file against skills and preferred role titles.
- See matched skills and a transparent heuristic match score (**not an AI prediction or hiring probability**).
- Create a personalized draft using only the information you provide.
- Save an opportunity in a local CSV tracker.
- No automatic website scraping, logins, submissions, or paid APIs.

## Requirements

Python 3.10+; no external dependencies.

## Quick start

```bash
git clone https://github.com/Aloshy1999/ai-job-application-agent.git
cd ai-job-application-agent
python agent.py
python agent.py --draft 1
python agent.py --track 1
```

The sample profile and sample job listings are fictional examples. For your own data, create `profile.json` and `jobs.csv` (see example files) and run:

```bash
python agent.py --profile profile.json --jobs jobs.csv --draft 1
```

Use `--top 5` to limit results. The `--draft` and `--track` numbers refer to the ranked results printed by the tool. Drafts are saved to `application_draft.txt` unless you pass `--output another_name.txt`.

CSV columns: `title,company,location,url,description`.

## Safety and privacy

**You review and approve all applications.** The tool never submits an application, logs into job platforms, or uploads resume data. Personal `profile.json`, `jobs.csv`, generated drafts, and `applications.csv` are ignored by Git. Do not commit personal details, API keys, or credentials to this public repository. Always check the accuracy of drafts before using them. Comply with job platform terms and applicable laws.

## Roadmap (not yet implemented)

- Approved job board integrations.
- Better resume-to-job matching and document generation.
- Optional LLM integration with safe credential handling.
- Review dashboard and reminders.
- Explicit, per-application confirmation before supported submissions.

## License

MIT. See [LICENSE](LICENSE).
