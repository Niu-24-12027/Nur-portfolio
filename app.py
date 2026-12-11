"""Zero-dependency Python + SQLite server for Nurani Ansari's portfolio."""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from database import (
    DEFAULT_DB_PATH,
    DEFAULT_PROFILE,
    add_education,
    add_project,
    add_skill,
    delete_contact_message,
    delete_education,
    delete_project,
    delete_skill,
    get_full_portfolio,
    get_stats,
    init_db,
    list_contact_messages,
    list_projects,
    save_contact_message,
    update_profile,
)

BASE_DIR = Path(__file__).resolve().parent
ALLOWED_STATIC_FILES = {
    "/": "index.html",
    "/index.html": "index.html",
    "/admin": "admin.html",
    "/admin.html": "admin.html",
    "/enter-data": "admin.html",
    "/admin.js": "admin.js",
    "/styles.css": "styles.css",
    "/script.js": "script.js",
    "/favicon.svg": "favicon.svg",
}

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
MAX_BODY_BYTES = 64 * 1024


def _clean_list(raw: Any) -> list[str]:
    if isinstance(raw, list):
        return [str(item).strip() for item in raw if str(item).strip()]
    if isinstance(raw, str):
        return [part.strip() for part in re.split(r"[\n,]+", raw) if part.strip()]
    return []


def validate_contact_payload(payload: Any) -> tuple[dict[str, str] | None, str | None]:
    """Validate incoming contact JSON payload and return (clean_data, error_message)."""
    if not isinstance(payload, dict):
        return None, "Invalid JSON payload."

    name = str(payload.get("name", "")).strip()
    email = str(payload.get("email", "")).strip()
    message = str(payload.get("message", "")).strip()

    if not name or not email or not message:
        return None, "Please fill in your name, email, and message."
    if len(name) < 2 or len(name) > 100:
        return None, "Name must be between 2 and 100 characters."
    if len(email) > 160 or not EMAIL_RE.match(email):
        return None, "Please enter a valid email address."
    if len(message) < 5 or len(message) > 2000:
        return None, "Message must be between 5 and 2000 characters."

    return {"name": name, "email": email, "message": message}, None


def validate_profile_payload(payload: Any) -> tuple[dict[str, str] | None, str | None]:
    """Validate profile update payload."""
    if not isinstance(payload, dict):
        return None, "Invalid JSON payload."

    email = str(payload.get("email", "")).strip()
    if "email" in payload and email and not EMAIL_RE.match(email):
        return None, "Please enter a valid profile email address."

    cleaned = {k: str(payload[k]).strip() for k in DEFAULT_PROFILE if k in payload}
    if not cleaned:
        return None, "No valid profile fields provided."
    if "full_name" in cleaned and not cleaned["full_name"]:
        return None, "Full name cannot be empty."
    return cleaned, None


def validate_skill_payload(payload: Any) -> tuple[dict[str, Any] | None, str | None]:
    """Validate new skill category payload."""
    if not isinstance(payload, dict):
        return None, "Invalid JSON payload."

    title = str(payload.get("title", "")).strip()
    group_tag = str(payload.get("groupTag", "") or payload.get("group_tag", "")).strip() or "SKILL"
    description = str(payload.get("description", "")).strip()
    items = _clean_list(payload.get("items"))

    if not title or not description or not items:
        return None, "Title, description, and at least one skill item are required."
    return {
        "group_tag": group_tag,
        "title": title,
        "description": description,
        "items": items,
    }, None


def validate_education_payload(payload: Any) -> tuple[dict[str, Any] | None, str | None]:
    """Validate new education entry payload."""
    if not isinstance(payload, dict):
        return None, "Invalid JSON payload."

    period = str(payload.get("period", "")).strip()
    location = str(payload.get("location", "")).strip()
    degree = str(payload.get("degree", "")).strip()
    institution = str(payload.get("institution", "")).strip()
    description = str(payload.get("description", "")).strip()
    highlights = _clean_list(payload.get("highlights"))

    if not period or not degree or not institution:
        return None, "Period, degree, and institution are required."
    return {
        "period": period,
        "location": location or "India",
        "degree": degree,
        "institution": institution,
        "description": description,
        "highlights": highlights,
    }, None


def validate_project_payload(payload: Any) -> tuple[dict[str, Any] | None, str | None]:
    """Validate new project entry payload."""
    if not isinstance(payload, dict):
        return None, "Invalid JSON payload."

    title = str(payload.get("title", "")).strip()
    category = str(payload.get("category", "web")).strip().lower()
    if category not in {"web", "python"}:
        category = "web"

    category_label = str(payload.get("categoryLabel", "")).strip() or (
        "Web & Frontend" if category == "web" else "Python & Data"
    )
    year = str(payload.get("year", "")).strip() or "2026"
    summary = str(payload.get("summary", "")).strip()
    problem = str(payload.get("problem", "")).strip() or summary
    solution = str(payload.get("solution", "")).strip() or summary
    highlights = _clean_list(payload.get("highlights"))
    stack = _clean_list(payload.get("stack"))
    live_url = str(payload.get("liveUrl", "")).strip()
    repo_url = str(payload.get("repoUrl", "")).strip()
    preview_variant = str(payload.get("previewVariant", "portfolio")).strip().lower()
    if preview_variant not in {"sudoku", "prediction", "dataviz", "portfolio"}:
        preview_variant = "portfolio"

    if not title or not summary:
        return None, "Project title and summary are required."
    if not stack:
        stack = ["HTML5", "CSS3", "JavaScript"] if category == "web" else ["Python"]
    if not highlights:
        highlights = [summary]

    return {
        "title": title,
        "category": category,
        "categoryLabel": category_label,
        "year": year,
        "summary": summary,
        "problem": problem,
        "solution": solution,
        "highlights": highlights,
        "stack": stack,
        "liveUrl": live_url,
        "repoUrl": repo_url,
        "previewVariant": preview_variant,
    }, None


class PortfolioHandler(BaseHTTPRequestHandler):
    """HTTP handler serving static portfolio assets and SQLite-backed JSON APIs."""

    db_path: Path | str = DEFAULT_DB_PATH
    static_dir: Path = BASE_DIR

    def log_message(self, format: str, *args: Any) -> None:
        print(f"[{self.log_date_time_string()}] {format % args}")

    def _send_json(self, status: int, data: dict[str, Any]) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> tuple[Any | None, str | None]:
        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return None, "Invalid Content-Length."

        if content_length <= 0 or content_length > MAX_BODY_BYTES:
            return None, "Request body is empty or too large."

        raw_body = self.rfile.read(content_length)
        try:
            return json.loads(raw_body.decode("utf-8")), None
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None, "Malformed JSON body."

    def _send_static_file(self, filename: str) -> None:
        target = (self.static_dir / filename).resolve()
        if not target.is_file() or target.parent != self.static_dir.resolve():
            self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Not found"})
            return

        content_type, _ = mimetypes.guess_type(str(target))
        if target.suffix == ".svg":
            content_type = "image/svg+xml"
        elif not content_type:
            content_type = "application/octet-stream"

        raw = target.read_bytes()
        self.send_response(HTTPStatus.OK)
        if content_type.startswith("text/") or content_type in {
            "application/javascript",
            "image/svg+xml",
        }:
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        else:
            self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/health":
            stats = get_stats(self.db_path)
            self._send_json(HTTPStatus.OK, {"ok": True, **stats})
            return

        if path == "/api/portfolio":
            payload = get_full_portfolio(self.db_path)
            self._send_json(HTTPStatus.OK, {"ok": True, **payload})
            return

        if path == "/api/projects":
            query = parse_qs(parsed.query)
            category = query.get("category", ["all"])[0]
            projects = list_projects(category=category, db_path=self.db_path)
            self._send_json(HTTPStatus.OK, {"ok": True, "projects": projects})
            return

        if path == "/api/messages":
            messages = list_contact_messages(db_path=self.db_path)
            self._send_json(HTTPStatus.OK, {"ok": True, "messages": messages})
            return

        if path in ALLOWED_STATIC_FILES:
            self._send_static_file(ALLOWED_STATIC_FILES[path])
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Resource not found"})

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path

        payload, err = self._read_json_body()
        if err:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": err})
            return

        if path == "/api/contact":
            cleaned, error = validate_contact_payload(payload)
            if error or cleaned is None:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
                return
            client_ip = self.client_address[0] if self.client_address else ""
            saved = save_contact_message(
                name=cleaned["name"],
                email=cleaned["email"],
                message=cleaned["message"],
                ip_address=client_ip,
                db_path=self.db_path,
            )
            self._send_json(
                HTTPStatus.CREATED,
                {
                    "ok": True,
                    "id": saved["id"],
                    "createdAt": saved["created_at"],
                    "message": "Thank you! Your message has been saved.",
                },
            )
            return

        if path == "/api/profile":
            cleaned, error = validate_profile_payload(payload)
            if error or cleaned is None:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
                return
            updated = update_profile(cleaned, db_path=self.db_path)
            self._send_json(HTTPStatus.OK, {"ok": True, "profile": updated})
            return

        if path == "/api/skills":
            cleaned, error = validate_skill_payload(payload)
            if error or cleaned is None:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
                return
            created = add_skill(
                group_tag=cleaned["group_tag"],
                title=cleaned["title"],
                description=cleaned["description"],
                items=cleaned["items"],
                db_path=self.db_path,
            )
            self._send_json(HTTPStatus.CREATED, {"ok": True, "skill": created})
            return

        if path == "/api/education":
            cleaned, error = validate_education_payload(payload)
            if error or cleaned is None:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
                return
            created = add_education(
                period=cleaned["period"],
                location=cleaned["location"],
                degree=cleaned["degree"],
                institution=cleaned["institution"],
                description=cleaned["description"],
                highlights=cleaned["highlights"],
                db_path=self.db_path,
            )
            self._send_json(HTTPStatus.CREATED, {"ok": True, "education": created})
            return

        if path == "/api/projects":
            cleaned, error = validate_project_payload(payload)
            if error or cleaned is None:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
                return
            created = add_project(cleaned, db_path=self.db_path)
            self._send_json(HTTPStatus.CREATED, {"ok": True, "project": created})
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Endpoint not found"})

    def do_PUT(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != "/api/profile":
            self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Endpoint not found"})
            return

        payload, err = self._read_json_body()
        if err:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": err})
            return

        cleaned, error = validate_profile_payload(payload)
        if error or cleaned is None:
            self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": error})
            return

        updated = update_profile(cleaned, db_path=self.db_path)
        self._send_json(HTTPStatus.OK, {"ok": True, "profile": updated})

    def do_DELETE(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) != 3 or parts[0] != "api":
            self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Endpoint not found"})
            return

        resource, target_id = parts[1], parts[2]
        if resource == "projects":
            deleted = delete_project(target_id, db_path=self.db_path)
        elif resource in {"skills", "education", "messages"}:
            try:
                num_id = int(target_id)
            except ValueError:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": "Invalid numeric ID."})
                return
            if resource == "skills":
                deleted = delete_skill(num_id, db_path=self.db_path)
            elif resource == "education":
                deleted = delete_education(num_id, db_path=self.db_path)
            else:
                deleted = delete_contact_message(num_id, db_path=self.db_path)
        else:
            self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Unknown resource."})
            return

        if not deleted:
            self._send_json(HTTPStatus.NOT_FOUND, {"ok": False, "error": "Item not found."})
            return
        self._send_json(HTTPStatus.OK, {"ok": True})


def create_server(
    host: str = "127.0.0.1",
    port: int = 8000,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> ThreadingHTTPServer:
    """Initialize SQLite database and create the HTTP server instance."""
    init_db(db_path)

    class ConfiguredHandler(PortfolioHandler):
        pass

    ConfiguredHandler.db_path = db_path
    ConfiguredHandler.static_dir = BASE_DIR
    return ThreadingHTTPServer((host, port), ConfiguredHandler)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Nurani Ansari portfolio server.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.environ.get("PORT", "8000")),
        help="Port to listen on (default: 8000)",
    )
    parser.add_argument(
        "--init-only",
        action="store_true",
        help="Initialize and seed portfolio.db without starting the HTTP server.",
    )
    parser.add_argument(
        "--messages",
        action="store_true",
        help="Print saved contact messages from portfolio.db and exit.",
    )
    args = parser.parse_args()

    init_db(DEFAULT_DB_PATH)

    if args.init_only:
        stats = get_stats(DEFAULT_DB_PATH)
        print(f"Database initialized at {DEFAULT_DB_PATH} ({stats})")
        return

    if args.messages:
        messages = list_contact_messages(db_path=DEFAULT_DB_PATH)
        if not messages:
            print("No contact messages saved yet.")
            return
        for msg in messages:
            print(
                f"#{msg['id']} [{msg['created_at']}] {msg['name']} <{msg['email']}>\n"
                f"   {msg['message']}\n"
            )
        return

    server = create_server(host=args.host, port=args.port, db_path=DEFAULT_DB_PATH)
    actual_port = server.server_address[1]
    print(f"Portfolio server running at http://{args.host}:{actual_port}")
    print(f"Enter Data Studio: http://{args.host}:{actual_port}/admin")
    print(f"SQLite database: {DEFAULT_DB_PATH}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down portfolio server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
