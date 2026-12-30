"""
Optional Google Sheets / Drive Bridge (0 DH Service Account).
Safety default: READ and APPEND only.
Any overwrite or delete raises PermissionError and queues DRIVE_SHEETS_MUTATION approval.
"""
from __future__ import annotations

import json
import os
from typing import Any

from core.approvals import queue_approval


class SafeDriveSheetsBridge:
    def __init__(self) -> None:
        self.sa_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
        self.sheet_id = os.getenv("GOOGLE_SHEET_ID", "").strip()
        self.folder_id = os.getenv("GOOGLE_DRIVE_FOLDER_ID", "").strip()
        self.allow_destructive = os.getenv("ALLOW_DESTRUCTIVE_MUTATIONS", "false").lower() == "true"

    def status(self) -> dict[str, Any]:
        return {
            "configured": bool(self.sa_json and self.sheet_id),
            "drive_folder_set": bool(self.folder_id),
            "safety_mode": "append_only" if not self.allow_destructive else "owner_override_enabled",
        }

    def append_audit_row(self, worksheet_name: str, row: list[Any]) -> dict[str, Any]:
        """Append-only row insertion into Google Sheets (safe without approval)."""
        if not (self.sa_json and self.sheet_id):
            return {"ok": False, "reason": "google_sheets_not_configured"}
        try:
            import gspread  # type: ignore
            from google.oauth2.service_account import Credentials  # type: ignore
        except ImportError:
            return {"ok": False, "reason": "install requirements-optional.txt (gspread, google-auth)"}

        creds_dict = json.loads(self.sa_json)
        creds = Credentials.from_service_account_info(
            creds_dict,
            scopes=["https://www.googleapis.com/auth/spreadsheets"],
        )
        client = gspread.authorize(creds)
        sh = client.open_by_key(self.sheet_id)
        ws = sh.worksheet(worksheet_name)
        ws.append_row(row, value_input_option="USER_ENTERED")
        return {"ok": True, "worksheet": worksheet_name, "action": "append_row"}

    def request_destructive_mutation(self, action: str, target: str, reason: str) -> dict[str, Any]:
        """Hard block deletes/overwrites and queue mandatory human approval."""
        rec = queue_approval(
            gate="DRIVE_SHEETS_MUTATION",
            summary=f"{action} on {target}: {reason}",
            requested_by="sheets_drive_ops",
            details={"action": action, "target": target, "reason": reason},
        )
        return {"ok": False, "blocked": True, "approval": rec}
