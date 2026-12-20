# Attention Ping

A Codex skill for people who switch windows while an agent works. Get a short chat cue when work finishes, a review is needed, or progress is blocked. Opt into native Windows notifications without switching windows.

## Install

1. Download this repository and extract it.
2. Copy the folder containing SKILL.md, agents and scripts to ~/.codex/skills/attention-ping. On Windows, ~ means your user profile. Back up an older copy before replacing it.
3. Start a fresh Codex session. Ask "$attention-ping, turn on Windows notifications and send one review test."

Chat cues work without additional software. Desktop banners need an interactive Windows session, Windows PowerShell with a registered Start menu entry, Python 3.10 or newer, and permission to run the helper. No pip packages are required. Windows notification settings may silence or suppress banners.

## How it chooses the message

Codex picks a short subject from the conversation at each milestone. The helper receives that subject only for the current notification. It does not read your chat history. The default messages use English or Arabic according to the language Codex selects.

| Event | Example banner |
|---|---|
| done | Calendar testing is complete. |
| review | The homepage is ready for review. |
| blocked | The deployment needs your input. |
| question | A question about the color palette is waiting in Codex. |

## Make it yours

- "Use your own wording and name the task each time."
- "Whenever a task finishes, say {task} is ready!"
- "For this one only, tell me The draft is ready."
- "When you ask me something, show a notification before waiting."

Use {task} in the title or any event message to insert the current subject. A message without the placeholder stays fixed. Saved messages override default translations. A one-time message overrides saved wording but respects muted events. Existing saved fixed messages stay unchanged until you edit them.


Try these prompts in Codex.

- "$attention-ping, use the title Workshop and make notifications silent."
- "$attention-ping, mute completion banners but keep review and blocker alerts."
- "$attention-ping, set my review message to Please check the draft."
- "$attention-ping, show my preferences."
- "$attention-ping, turn desktop alerts off."

Settings stay in ~/.attention-ping.json outside this repository. The title and each message support up to 160 characters. Leave a message empty to mute that desktop event. Keep messages generic because notifications can appear on the lock screen.

## Run the helper directly

From the installed skill folder, run these commands with Python 3.10+. Substitute python3 or the full Python path if necessary.

```powershell
python scripts/ping.py show
python scripts/ping.py configure --set desktop=true --set silent=true --set "title=My workspace"
python scripts/ping.py configure --set "review=Please check the draft" --set done=
python scripts/ping.py configure --set "done={task} is ready!"
python scripts/ping.py done --task "Calendar testing" --preview
python scripts/ping.py question --task "Theme selection" --preview
python scripts/ping.py review --message "The draft is ready" --preview
python scripts/ping.py review
python scripts/ping.py configure --set desktop=false
```

## Limits and privacy

This is an on-demand skill. Codex must invoke it during a task. It installs no background service, uses no network calls in the helper, and does not change OS settings. Chat is the fallback on other systems. A submitted banner may still be suppressed by Windows. To uninstall, remove the skill folder and optionally your local preferences file.
