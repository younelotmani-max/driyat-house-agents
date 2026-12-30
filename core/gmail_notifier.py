"""
Gmail SMTP SSL notifier (port 465 on smtp.gmail.com) for DRIYAT HOUSE reports.
Uses Python stdlib only (0 DH, zero extra deps).
Reads GMAIL_SENDER, GMAIL_TO, and GMAIL_APP_PASSWORD from environment / .env.
NEVER prints or returns secret values.
"""
from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage


def is_configured() -> bool:
    sender = os.getenv("GMAIL_SENDER", "").strip()
    recipient = os.getenv("GMAIL_TO", "").strip()
    password = os.getenv("GMAIL_APP_PASSWORD", "").strip()
    return bool(sender and recipient and password)


def missing_vars() -> list[str]:
    missing: list[str] = []
    for k in ("GMAIL_SENDER", "GMAIL_TO", "GMAIL_APP_PASSWORD"):
        if not os.getenv(k, "").strip():
            missing.append(k)
    return missing


def send_report(subject: str, body_text: str, to_override: str | None = None) -> dict:
    """Send a UTF-8 plain-text report via Gmail SMTP SSL (smtp.gmail.com:465)."""
    sender = os.getenv("GMAIL_SENDER", "").strip()
    recipient = (to_override or os.getenv("GMAIL_TO", "")).strip()
    app_password = os.getenv("GMAIL_APP_PASSWORD", "").replace(" ", "").strip()

    if not sender or not recipient or not app_password:
        return {"sent": False, "reason": "gmail_env_missing", "missing": missing_vars()}

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body_text, charset="utf-8")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=25) as server:
            server.login(sender, app_password)
            server.send_message(msg)
        return {"sent": True, "to": recipient, "host": "smtp.gmail.com:465"}
    except smtplib.SMTPAuthenticationError:
        return {"sent": False, "reason": "smtp_auth_failed"}
    except Exception as exc:
        return {"sent": False, "reason": "smtp_error", "error": type(exc).__name__}
