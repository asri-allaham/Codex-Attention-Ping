<div align="center">

# 🔔 Codex Attention Ping

### Stop babysitting your AI.

Get notified when Codex finishes working, needs your approval, or has a question.

[![Latest Release](https://img.shields.io/github/v/release/asri-allaham/Codex-Attention-Ping?style=for-the-badge&color=2563eb)](https://github.com/asri-allaham/Codex-Attention-Ping/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/asri-allaham/Codex-Attention-Ping/total?style=for-the-badge&color=16a34a)](https://github.com/asri-allaham/Codex-Attention-Ping/releases)
[![License](https://img.shields.io/github/license/asri-allaham/Codex-Attention-Ping?style=for-the-badge&color=8b5cf6)](LICENSE)
[![Stars](https://img.shields.io/github/stars/asri-allaham/Codex-Attention-Ping?style=for-the-badge&color=eab308)](https://github.com/asri-allaham/Codex-Attention-Ping/stargazers)

<br>

[![Download](https://img.shields.io/badge/⬇_DOWNLOAD-LATEST_VERSION-22c55e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/asri-allaham/Codex-Attention-Ping/releases/latest/download/attention-ping.zip)

[Installation](#installation) • [Features](#features) • [Customization](#customization) • [Releases](https://github.com/asri-allaham/Codex-Attention-Ping/releases)

</div>

---

## 💡 Why Attention Ping?

Ever asked Codex to work on something, switched to another window, and completely forgotten about it?

Meanwhile, Codex has been waiting for your answer.

**Attention Ping helps solve that problem.**

Watch a video, work on another project, or take a break. Let Codex notify you when your attention is needed.

---

<a id="features"></a>

## ✨ Features

| Feature | Description |
|---|---|
| 🔔 Desktop notifications | Native Windows notification banners |
| 🧠 Context awareness | Notifications include the current task |
| ✅ Task completion | Know when your work is finished |
| 👀 Review requests | Get notified when something needs reviewing |
| 💬 Question alerts | Know when Codex is waiting for an answer |
| ⚠️ Blocker alerts | Get notified when progress requires your input |
| 🎨 Custom messages | Personalize notification titles and wording |
| 🔇 Silent mode | Receive notifications without sound |
| 🌍 Multilingual | English and Arabic support |
| 🔒 Local preferences | Your settings stay on your computer |
| ⚡ Lightweight | No background service or third-party Python packages |

---

## 🖥️ Notification Examples

> 🔔 **Attention Ping**
>
> Calendar implementation is complete.

> 👀 **Attention Ping**
>
> Your new dashboard is ready for review.

> 💬 **Attention Ping**
>
> A question about your website design is waiting in Codex.

> ⚠️ **Attention Ping**
>
> Database configuration needs your input.

These examples illustrate how Codex can customize notifications based on your conversation.

---

<a id="installation"></a>

## 🚀 Installation

### Requirements

- Windows 10 or Windows 11 for desktop notifications
- OpenAI Codex with skill support
- Python 3.10 or newer
- Windows PowerShell

### Step 1 — Download

**[Download Attention Ping ZIP](https://github.com/asri-allaham/Codex-Attention-Ping/releases/latest/download/attention-ping.zip)**

### Step 2 — Extract

Extract the ZIP file into the following directory:

```text
%USERPROFILE%\.codex\skills\attention-ping
```

Your folder should look like this:

```text
attention-ping/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
└── scripts/
    └── ping.py
```

### Step 3 — Activate

Start a new Codex session and send this message:

```text
Use $attention-ping, enable Windows desktop notifications,
and send me a test notification.
```

### Step 4 — Make it part of your workflow

For consistent behavior, add the following instruction to your project's AGENTS.md file:

```text
Use the attention-ping skill whenever you finish a task,
need my approval, ask me a question, or encounter a blocker
that requires my attention. Include the current task name
and avoid unnecessary notifications.
```

You're ready to go!

---

<a id="customization"></a>

## 🎨 Customization

Customize your experience directly through natural conversation with Codex.

### Custom notification title

```text
Change my notification title to My AI Assistant.
```

### Custom completion message

```text
Whenever you finish something, tell me:
Hey boss, {task} is ready!
```

### Arabic notifications

```text
أرسل لي إشعارًا باللغة العربية عند انتهاء المهمة
أو عندما تحتاج إلى موافقتي.
```

### Silent mode

```text
Enable silent notifications.
```

### Important notifications only

```text
Only notify me when you need my approval or input.
Mute completion notifications.
```

### Disable notifications

```text
Turn off desktop notifications.
```

---

## ⚙️ Advanced Configuration

You can also control Attention Ping directly using Python.

Run these commands from the skill directory.

**View preferences**

```powershell
python scripts/ping.py show
```

**Enable desktop notifications**

```powershell
python scripts/ping.py configure --set desktop=true
```

**Enable silent mode**

```powershell
python scripts/ping.py configure --set silent=true
```

**Send a test notification**

```powershell
python scripts/ping.py done --task "My first test"
```

**Customize your completion message**

```powershell
python scripts/ping.py configure --set "done={task} is ready!"
```

Preferences are stored locally in:

```text
%USERPROFILE%\.attention-ping.json
```

---

## 🔐 Privacy

- No telemetry in the notification helper.
- No external network requests from the helper.
- No background monitoring service.
- No additional API keys required.
- No automatic window switching.
- Preferences are stored locally.

Notification text may appear on your lock screen. Avoid including sensitive information.

---

## 📋 How It Works

```text
         Codex is working
                │
                ▼
       Attention is needed
                │
                ▼
      Identify the task context
                │
                ▼
       Apply user preferences
                │
                ▼
      Send Windows notification
                │
                ▼
       Continue in Codex
```

Attention Ping is an on-demand Codex skill. Codex must invoke it during your workflow.

Desktop notification delivery depends on Windows settings and execution permissions.

---

## 🛠️ Troubleshooting

### Notifications are not appearing

- Check that Windows notifications are enabled.
- Check Do Not Disturb or Focus Assist.
- Verify that Python is installed.
- Confirm that desktop notifications are enabled in the skill.
- Check that Codex has permission to run the helper.

### Codex cannot find the skill

- Verify the installation directory.
- Make sure SKILL.md is directly inside the attention-ping folder.
- Start a new Codex session.

---

## 🗺️ Roadmap

- [x] Windows desktop notifications
- [x] Context-aware task messages
- [x] Custom notification titles
- [x] English and Arabic support
- [x] Silent mode
- [x] Persistent preferences
- [ ] macOS desktop notifications
- [ ] Linux desktop notifications
- [ ] Custom notification sounds
- [ ] Additional languages

---

## 🤝 Contributing

Suggestions, bug reports, and improvements are welcome.

- [Report a Bug](https://github.com/asri-allaham/Codex-Attention-Ping/issues/new)
- [Request a Feature](https://github.com/asri-allaham/Codex-Attention-Ping/issues/new)
- [View Releases](https://github.com/asri-allaham/Codex-Attention-Ping/releases)

---

## 📄 License

Released under the [MIT License](LICENSE).

---

<div align="center">

### ⭐ Enjoying Attention Ping?

Give this repository a star to support its development.

**Created by [Asri Allaham](https://github.com/asri-allaham)**

Built for developers who have better things to do than watch a progress bar.

</div>
