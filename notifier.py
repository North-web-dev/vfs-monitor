"""Operator notifications for the booking executor.

The ТЗ requires the executor to notify the operator over **three channels**
immediately after a booking attempt. This module fans a single message out to:

    1. Telegram  — reuses ``tg_notifier.broadcast`` (subscribers list).
    2. Email     — SMTP, configured via ``NOTIFY_SMTP_*`` / ``NOTIFY_EMAIL_*``.
    3. Webhook   — generic JSON ``POST`` (Slack / Discord / SMS gateway / custom),
                   configured via ``NOTIFY_WEBHOOK_URL``.

Every channel is optional: a channel with no configuration is *skipped* (not
counted as a failure). Only stdlib is used, so there are no new dependencies.

Environment variables
---------------------
    Telegram : TG_TOKEN, OWNER_CHAT_ID           (see tg_notifier.py)
    Email    : NOTIFY_SMTP_HOST, NOTIFY_SMTP_PORT (default 587),
               NOTIFY_SMTP_USER, NOTIFY_SMTP_PASS,
               NOTIFY_EMAIL_FROM, NOTIFY_EMAIL_TO (comma-separated)
    Webhook  : NOTIFY_WEBHOOK_URL
"""
from __future__ import annotations

import json
import os
import smtplib
import ssl
import urllib.request
from email.message import EmailMessage

# A channel result is (status, info) where status is:
#   True  -> delivered
#   False -> configured but failed
#   None  -> not configured / skipped
ChannelResult = tuple[bool | None, str]


def _telegram(text: str) -> ChannelResult:
    if not os.getenv("TG_TOKEN"):
        return None, "not configured (TG_TOKEN)"
    try:
        from tg_notifier import broadcast

        n = broadcast(text)
        return (n > 0), f"{n} subscribers"
    except Exception as e:  # pragma: no cover - network/runtime
        return False, str(e)


def _email(text: str, subject: str | None) -> ChannelResult:
    host = os.getenv("NOTIFY_SMTP_HOST")
    to = os.getenv("NOTIFY_EMAIL_TO")
    if not host or not to:
        return None, "not configured (NOTIFY_SMTP_HOST/NOTIFY_EMAIL_TO)"
    port = int(os.getenv("NOTIFY_SMTP_PORT", "587"))
    user = os.getenv("NOTIFY_SMTP_USER", "")
    password = os.getenv("NOTIFY_SMTP_PASS", "")
    sender = os.getenv("NOTIFY_EMAIL_FROM") or user or "vfs-bot@localhost"

    msg = EmailMessage()
    msg["Subject"] = subject or "VFS booking"
    msg["From"] = sender
    msg["To"] = to
    msg.set_content(text)
    try:
        ctx = ssl.create_default_context()
        if port == 465:
            with smtplib.SMTP_SSL(host, port, timeout=15, context=ctx) as s:
                if user:
                    s.login(user, password)
                s.send_message(msg)
        else:
            with smtplib.SMTP(host, port, timeout=15) as s:
                s.starttls(context=ctx)
                if user:
                    s.login(user, password)
                s.send_message(msg)
        return True, to
    except Exception as e:  # pragma: no cover - network/runtime
        return False, str(e)


def _webhook(text: str) -> ChannelResult:
    url = os.getenv("NOTIFY_WEBHOOK_URL")
    if not url:
        return None, "not configured (NOTIFY_WEBHOOK_URL)"
    # ``text`` is the Slack/Discord-compatible field; ``content`` covers Discord.
    body = json.dumps({"text": text, "content": text}).encode()
    try:
        req = urllib.request.Request(
            url, data=body, headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            return (200 <= r.status < 300), f"http {r.status}"
    except Exception as e:  # pragma: no cover - network/runtime
        return False, str(e)


def notify(text: str, subject: str | None = None) -> dict[str, ChannelResult]:
    """Send ``text`` to every configured channel. Returns per-channel results."""
    return {
        "telegram": _telegram(text),
        "email": _email(text, subject),
        "webhook": _webhook(text),
    }


def format_results(results: dict[str, ChannelResult]) -> str:
    parts = []
    for name, (ok, info) in results.items():
        mark = "skip" if ok is None else ("ok" if ok else "FAIL")
        parts.append(f"{name}={mark}({info})")
    return ", ".join(parts)


if __name__ == "__main__":
    import sys

    text = " ".join(sys.argv[1:]) or "notifier self-test"
    print(format_results(notify(text, subject="VFS notifier test")))
