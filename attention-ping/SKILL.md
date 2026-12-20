---
name: attention-ping
description: Give task-specific Codex alerts for completed work, reviews, blockers and questions. Use for requested notification workflows, custom wording, or Windows banner tests. Skip routine progress and scheduled reminders.
---

# Attention Ping

Only the coordinator sends alerts. Use one notification per milestone. Never change focus or contact others. Use Python 3.10+ and resolve scripts/ping.py relative to this skill folder.

Choose the subject from the current conversation. Use a short, public-safe noun phrase such as "Calendar testing" or "GitHub package". Never include names of people, private data, credentials, paths, or raw chat text. If sensitive, omit --task for a generic subject. Match the conversation with --lang en or --lang ar. For other languages use a localized subject and the user's saved template.

Before asking for input, including via a question tool, run the helper with the appropriate event. Do not wait for the user to respond before alerting. Use question for a question, review for an approval or deliverable, blocked for an obstacle requiring action. For verified completion use done just before the final response. When a decision is needed, send only that event. Never repeat alerts while waiting.

Example command for a finished test run

    python scripts/ping.py done --task "Calendar testing" --lang en

Follow the user's preferences. For exact wording on this occasion pass --message with a safe literal string. For recurring requests, first run show, then configure only the requested keys. A fixed message stays literal. Use {task} to insert the chosen subject. An empty event setting mutes it. Use separate literal arguments, never shell-evaluate user text. Never store temporary subjects as preferences.

    python scripts/ping.py configure --set desktop=true --set "done={task} is ready!"
    python scripts/ping.py configure --set silent=true --set question=

Pair the alert with a short chat cue, result link or specific decision. Respect chat-only requests. Use chat alone if the helper or permissions are unavailable. Submission is not proof of delivery. Never claim background monitoring.