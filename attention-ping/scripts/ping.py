"""Local notification helper. No network calls or third-party dependencies."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

CONFIG = Path.home() / ".attention-ping.json"
DEFAULTS = {
    "desktop": False, "silent": False, "title": "Attention Ping",
    "done": "{task} is complete.",
    "review": "{task} is ready for review.",
    "blocked": "{task} needs your input.",
    "question": "A question about {task} is waiting in Codex.",
}
EVENTS = ("done", "review", "blocked", "question")
ARABIC = {
    "done": "تم إنجاز {task}.",
    "review": "يرجى مراجعة {task}.",
    "blocked": "نحتاج إلى قرارك لمتابعة {task}.",
    "question": "لديك سؤال بخصوص {task}.",
}

# Pass XML through the environment. User text never becomes PowerShell code.
SEND = r"""
$ErrorActionPreference='Stop'
$sender=(Get-StartApps | Where-Object AppID -Like '*\WindowsPowerShell\v1.0\powershell.exe' | Select-Object -First 1).AppID
if(!$sender){throw 'Windows PowerShell sender unavailable'}
$null=[Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime]
$null=[Windows.UI.Notifications.ToastNotification,Windows.UI.Notifications,ContentType=WindowsRuntime]
$xml=[Windows.Data.Xml.Dom.XmlDocument,Windows.Data.Xml.Dom.XmlDocument,ContentType=WindowsRuntime]::new()
$xml.LoadXml($env:ATTENTION_PING_XML)
$sender=[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($sender)
$sender.Show([Windows.UI.Notifications.ToastNotification]::new($xml))
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("event", choices=[*EVENTS, "configure", "show"])
    parser.add_argument("--task", help="Short, lock-screen-safe subject for this event")
    parser.add_argument("--message", help="One-time user-requested message")
    parser.add_argument("--lang", choices=["en", "ar"], default="en")
    parser.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    for value in (args.task, args.message):
        if value is not None and (not value.strip() or len(value)>160 or not value.isprintable()):
            parser.error("Use a short, single-line task or message")
    settings = DEFAULTS.copy()
    if CONFIG.exists():
        with CONFIG.open(encoding="utf-8-sig") as stream:
            settings.update(json.load(stream))
    if args.set and args.event != "configure":
        parser.error("--set requires configure")
    for pair in args.set:
        key, separator, value = pair.partition("=")
        if not separator or key not in DEFAULTS:
            parser.error("Unknown setting. Use show for supported keys.")
        if isinstance(DEFAULTS[key], bool):
            if value.lower() not in ("true", "false"):
                parser.error("Use true or false")
            value = value.lower() == "true"
        settings[key] = value
    for key, value in settings.items():
        if key not in DEFAULTS or type(value) is not type(DEFAULTS[key]):
            parser.error("Check the keys and types in " + str(CONFIG))
        if isinstance(value, str) and (len(value) > 160 or any(ord(c) < 32 for c in value)):
            parser.error("Use a single line of at most 160 characters")
    if args.event in ("configure", "show"):
        content = json.dumps(settings, indent=2, ensure_ascii=False)
        if args.event == "configure" and not args.preview:
            CONFIG.write_text(content + "\n", encoding="utf-8")
        print(json.dumps(settings, indent=2))
        return
    if not settings[args.event]:
        print("Event muted")
        return
    task = args.task or ("المهمة" if args.lang == "ar" else "Your task")
    template = settings[args.event]
    if args.lang == "ar" and template == DEFAULTS[args.event]:
        template = ARABIC[args.event]
    body = (args.message or template).replace("{task}", task)
    if len(body) > 160:
        body = body[:159] + "…"
    toast = ET.Element("toast")
    binding = ET.SubElement(ET.SubElement(toast, "visual"), "binding", template="ToastGeneric")
    for message in (settings["title"].replace("{task}", task)[:160], body):
        ET.SubElement(binding, "text").text = message
    if settings["silent"]:
        ET.SubElement(toast, "audio", silent="true")
    xml = ET.tostring(toast, encoding="unicode")
    if args.preview:
        print(ascii(xml))
    elif not settings["desktop"] or os.name != "nt":
        print("Chat only")
    else:
        shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
        subprocess.run([str(shell), "-NoProfile", "-NonInteractive", "-Command", SEND],
                       env=dict(os.environ, ATTENTION_PING_XML=xml), check=True,
                       creationflags=subprocess.CREATE_NO_WINDOW, timeout=15)
        print("Submitted to Windows")

if __name__ == "__main__":
    main()
