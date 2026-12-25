#!/usr/bin/env python3
"""Local, review-first job application assistant (standard library only)."""
import argparse
import csv
import json
import re
from datetime import date
from pathlib import Path

def terms(text):
    return set(re.findall(r"[a-z][a-z0-9+#.-]{1,}", text.lower()))

def match(job, profile):
    skills = [str(s).strip() for s in profile.get("skills", []) if str(s).strip()]
    content = (job.get("title", "") + " " + job.get("description", "")).lower()
    hits = [s for s in skills if s.lower() in content]
    score = round(100 * len(hits) / len(skills)) if skills else 0
    preferred = [x.lower() for x in profile.get("preferred_roles", [])]
    if preferred and any(x in job.get("title", "").lower() for x in preferred):
        score = min(100, score + 15)
    return score, hits

def load_jobs(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def rank(jobs, profile):
    results = []
    for job in jobs:
        score, hits = match(job, profile)
        results.append((score, job, hits))
    return sorted(results, key=lambda item: item[0], reverse=True)

def draft(job, profile, hits):
    name = profile.get("name", "[Your name]")
    background = profile.get("summary", "[Write a truthful professional summary]")
    skills = ", ".join(hits) if hits else "[relevant skills from your actual experience]"
    return (f"Dear Hiring Team,\n\nI am interested in the {job.get('title', '[position]')} "
            f"role at {job.get('company', '[company]')}. {background}\n\n"
            f"My relevant skills include {skills}. I would welcome an opportunity "
            "to discuss how my experience matches your needs.\n\n"
            f"Best regards,\n{name}\n")

def main():
    parser = argparse.ArgumentParser(description="Review-first job search assistant")
    parser.add_argument("--profile", default="profile.example.json")
    parser.add_argument("--jobs", default="jobs.example.csv")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--draft", type=int, help="Draft for ranked job number (1-based)")
    parser.add_argument("--track", type=int, help="Track ranked job number as 'saved', not applied")
    parser.add_argument("--output", default="application_draft.txt")
    args = parser.parse_args()
    profile = json.loads(Path(args.profile).read_text(encoding="utf-8"))
    ranked = rank(load_jobs(args.jobs), profile)
    for i, (score, job, hits) in enumerate(ranked[:args.top], start=1):
        print(f"{i}. {score}% | {job.get('title')} | {job.get('company')} | {job.get('url')}")
        print("   Matched skills:", ", ".join(hits) or "none")
    if args.draft:
        if not 1 <= args.draft <= len(ranked):
            parser.error("--draft index is out of range")
        _, job, hits = ranked[args.draft - 1]
        Path(args.output).write_text(draft(job, profile, hits), encoding="utf-8")
        print(f"Draft created: {args.output} (review and edit before use)")
    if args.track:
        if not 1 <= args.track <= len(ranked):
            parser.error("--track index is out of range")
        job = ranked[args.track - 1][1]
        target = Path("applications.csv")
        new = not target.exists()
        with target.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new:
                writer.writerow(["date", "company", "title", "url", "status"])
            writer.writerow([date.today().isoformat(), job.get("company", ""),
                             job.get("title", ""), job.get("url", ""), "saved"])
        print("Saved to applications.csv. No application was submitted.")

if __name__ == "__main__":
    main()
