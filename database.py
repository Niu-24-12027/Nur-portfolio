"""SQLite database layer for all portfolio sections and visitor messages."""

from __future__ import annotations

from contextlib import contextmanager
import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Iterator

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "portfolio.db"

DEFAULT_PROFILE: dict[str, str] = {
    "full_name": "Nurani Ansari",
    "brand_initials": "NA",
    "availability_text": "MCA Graduate · Open to Full-Stack & Software Developer Roles",
    "headline_prefix": "Aspiring Full-Stack Developer building",
    "headline_highlight": "responsive, scalable",
    "headline_suffix": "web applications.",
    "hero_bio": (
        "I'm Nurani Ansari from Noida, India — an MCA graduate from Noida "
        "International University with a strong foundation in HTML, CSS, "
        "JavaScript, C++, Python, and Java. Detail-oriented, structured, "
        "and committed to reliable engineering."
    ),
    "qualification": "MCA · Noida International University",
    "core_stack": "HTML · CSS · JavaScript · Python · SQLite · C++ · Java",
    "location": "Greater Noida / Noida, India",
    "summary_lead": (
        "Highly principled and detail-oriented, I thrive on structure, "
        "accountability, and reliable execution."
    ),
    "summary_body_1": (
        "I believe in integrity and efficiency—taking full ownership of my decisions "
        "and following a methodical approach to solve problems cleanly. Whether "
        "building interactive frontend interfaces or working with Python data "
        "models, I prioritize clarity and consistent quality."
    ),
    "summary_body_2": (
        "As an MCA graduate aspiring to grow as a Full-Stack Developer, I am eager "
        "to contribute my skills in HTML, CSS, JavaScript, C++, Python, and Java "
        "to a collaborative engineering team."
    ),
    "languages": "Hindi, English",
    "nationality": "Indian",
    "dob": "03 June 2002",
    "email": "ansarinurani232@gmail.com",
    "phone": "+91 8789934200",
    "linkedin_url": "https://www.linkedin.com/in/nurani-ansari-97575836b",
    "github_url": "",
    "contact_desc": (
        "Open to entry-level Full-Stack Developer, Software Engineer, and Frontend "
        "opportunities in Noida, NCR, or remote teams. Reach out directly via email, "
        "phone, or LinkedIn."
    ),
    "cert_title": "AI & ML — Noida International University",
    "cert_desc": (
        "Completed a focused 1-month certification course in Artificial Intelligence "
        "and Machine Learning at Noida International University, reinforcing applied Python workflows."
    ),
    "cert_duration": "1-Month Course",
    "cert_issuer": "Noida International University",
}

DEFAULT_SKILLS: list[dict[str, Any]] = [
    {
        "group_tag": "01 · FRONTEND",
        "title": "Web Development",
        "description": (
            "Building responsive, structured, and interactive user interfaces with "
            "semantic markup, modern styling, and clean client-side logic."
        ),
        "items": ["HTML5", "CSS3", "JavaScript", "Responsive Design"],
        "sort_order": 1,
    },
    {
        "group_tag": "02 · PROGRAMMING",
        "title": "Core Languages",
        "description": (
            "Solid foundation in object-oriented programming, problem-solving, "
            "and structured software logic across multiple languages."
        ),
        "items": ["C++", "Python", "Java", "OOP & Logic"],
        "sort_order": 2,
    },
    {
        "group_tag": "03 · DATA, SQL & AI/ML",
        "title": "Backend, Database & ML",
        "description": (
            "Python backend APIs with SQLite persistence alongside exploratory "
            "data visualization, predictive modeling, and AI & ML training."
        ),
        "items": ["Python", "SQLite / SQL", "Data Visualization", "Price Prediction", "AI & ML Basics"],
        "sort_order": 3,
    },
]

DEFAULT_EDUCATION: list[dict[str, Any]] = [
    {
        "period": "2024 — Present (Completed)",
        "location": "Noida, Uttar Pradesh",
        "degree": "Master of Computer Applications (MCA)",
        "institution": "Noida International University",
        "description": (
            "Postgraduate studies in Computer Science & Applications focused on "
            "full-stack web development, programming foundations, and applied AI/ML."
        ),
        "highlights": [
            "Completed MCA coursework alongside hands-on web and Python data science projects.",
            "Earned the 1-month AI & ML Certification at Noida International University.",
        ],
        "sort_order": 1,
    },
    {
        "period": "2020 — 2023",
        "location": "Hazaribagh, Jharkhand",
        "degree": "Bachelor of Computer Science",
        "institution": "St. Columba’s College, Hazaribagh",
        "description": (
            "Undergraduate degree covering core computer science principles, "
            "programming in C++ and Java, and foundational software engineering."
        ),
        "highlights": [],
        "sort_order": 2,
    },
    {
        "period": "2018 — 2020",
        "location": "Koderma, Jharkhand",
        "degree": "Secondary Education (+2)",
        "institution": "Project +2 High School, Devipur",
        "description": "Completed higher secondary schooling with a disciplined analytical foundation.",
        "highlights": [],
        "sort_order": 3,
    },
    {
        "period": "2016 — 2018",
        "location": "Koderma, Jharkhand",
        "degree": "Matriculation (10th)",
        "institution": "Project High School, Devipur",
        "description": "Completed matriculation in Koderma, Jharkhand.",
        "highlights": [],
        "sort_order": 4,
    },
]

DEFAULT_PROJECTS: list[dict[str, Any]] = [
    {
        "slug": "sudoku-game",
        "title": "Interactive Sudoku Game",
        "category": "web",
        "category_label": "Web & Frontend",
        "year_label": "MCA Project",
        "summary": (
            "Interactive browser-based Sudoku puzzle game built with HTML, CSS, and "
            "JavaScript featuring responsive grid controls and real-time validation."
        ),
        "problem": (
            "Needed an engaging, clean puzzle interface in the browser where players "
            "can fill cells smoothly and verify rule constraints immediately."
        ),
        "solution": (
            "Implemented a structured 9x9 grid layout with CSS, keyboard/click cell "
            "selection, and JavaScript constraint checking across rows, columns, and 3x3 subgrids."
        ),
        "highlights": [
            "Interactive 9x9 Sudoku board with clear 3x3 subgrid visual separation",
            "JavaScript validation logic checking row, column, and box rules",
            "Responsive styling so the puzzle remains playable across desktop and mobile screens",
        ],
        "stack": ["HTML5", "CSS3", "JavaScript", "DOM Manipulation"],
        "live_url": "",
        "repo_url": "",
        "preview_variant": "sudoku",
        "sort_order": 1,
    },
    {
        "slug": "price-prediction",
        "title": "Price Prediction Using Python Libraries",
        "category": "python",
        "category_label": "Python & Data",
        "year_label": "Python / ML",
        "summary": (
            "Predictive pricing model developed using Python libraries to analyze "
            "historical features, preprocess datasets, and estimate target prices."
        ),
        "problem": (
            "Raw pricing datasets contain noisy or inconsistent features that make "
            "manual price estimation unreliable."
        ),
        "solution": (
            "Built a structured Python workflow to clean data, explore feature "
            "correlations, and train a predictive model using standard Python data science libraries."
        ),
        "highlights": [
            "Structured data preprocessing and feature selection pipeline in Python",
            "Evaluated predicted values against actual price trends for accuracy",
            "Applied concepts reinforced during the AI & ML course at Noida International University",
        ],
        "stack": ["Python", "Python Libraries", "Data Analysis", "Predictive Modeling"],
        "live_url": "",
        "repo_url": "",
        "preview_variant": "prediction",
        "sort_order": 2,
    },
    {
        "slug": "data-visualization",
        "title": "Data Visualization",
        "category": "python",
        "category_label": "Python & Data",
        "year_label": "Analytics",
        "summary": (
            "Exploratory data visualization project transforming structured datasets "
            "into clear charts, distributions, and comparative visual insights."
        ),
        "problem": (
            "Large tabular datasets hide patterns and outliers that are difficult to "
            "interpret directly from raw rows and columns."
        ),
        "solution": (
            "Designed visual summaries highlighting trends, distributions, and "
            "relationships to support clearer data-driven interpretation."
        ),
        "highlights": [
            "Clear visual representation of trends, distributions, and comparisons",
            "Structured data cleaning before plotting for accurate visual storytelling",
            "Focus on readable labels, clean scales, and actionable takeaways",
        ],
        "stack": ["Python", "Matplotlib", "NumPy", "Data Cleaning"],
        "live_url": "",
        "repo_url": "",
        "preview_variant": "dataviz",
        "sort_order": 3,
    },
    {
        "slug": "personal-portfolio",
        "title": "Personal Developer Portfolio",
        "category": "web",
        "category_label": "Web & Frontend",
        "year_label": "2026",
        "summary": (
            "Full-stack personal portfolio built with semantic HTML, modern CSS, "
            "vanilla JavaScript, and a Python + SQLite backend for projects and contact storage."
        ),
        "problem": (
            "Needed a fast, well-structured portfolio presenting resume credentials "
            "while storing project data and visitor inquiries persistently."
        ),
        "solution": (
            "Built a responsive monochrome interface backed by a zero-dependency Python "
            "HTTP API and SQLite database with clean print-ready resume export."
        ),
        "highlights": [
            "Python + SQLite persistence for portfolio projects and contact inquiries",
            "Accessible project overview modal with keyboard Escape support",
            "Built-in print-friendly stylesheet for instant Resume PDF export",
        ],
        "stack": ["HTML5", "CSS3", "JavaScript", "Python", "SQLite"],
        "live_url": "",
        "repo_url": "",
        "preview_variant": "portfolio",
        "sort_order": 4,
    },
]


@contextmanager
def get_connection(db_path: Path | str = DEFAULT_DB_PATH) -> Iterator[sqlite3.Connection]:
    """Yield a SQLite connection and always close it cleanly on exit."""
    conn = sqlite3.connect(str(db_path), timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "project"


def init_db(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Initialize all SQLite tables and seed defaults when empty."""
    with get_connection(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                data_json TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                group_tag TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                items_json TEXT NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS education (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                period TEXT NOT NULL,
                location TEXT NOT NULL,
                degree TEXT NOT NULL,
                institution TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                highlights_json TEXT NOT NULL DEFAULT '[]',
                sort_order INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT NOT NULL UNIQUE,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                category_label TEXT NOT NULL,
                year_label TEXT NOT NULL,
                summary TEXT NOT NULL,
                problem TEXT NOT NULL,
                solution TEXT NOT NULL,
                highlights_json TEXT NOT NULL,
                stack_json TEXT NOT NULL,
                live_url TEXT NOT NULL DEFAULT '',
                repo_url TEXT NOT NULL DEFAULT '',
                preview_variant TEXT NOT NULL DEFAULT 'portfolio',
                sort_order INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE INDEX IF NOT EXISTS idx_projects_category
                ON projects (category, sort_order);

            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                ip_address TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'new',
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE INDEX IF NOT EXISTS idx_contact_messages_created
                ON contact_messages (created_at DESC);
            """
        )

        if conn.execute("SELECT COUNT(*) FROM profile").fetchone()[0] == 0:
            conn.execute(
                "INSERT INTO profile (id, data_json) VALUES (1, ?)",
                (json.dumps(DEFAULT_PROFILE),),
            )

        if conn.execute("SELECT COUNT(*) FROM skills").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO skills (group_tag, title, description, items_json, sort_order)
                VALUES (?, ?, ?, ?, ?)
                """,
                [
                    (
                        item["group_tag"],
                        item["title"],
                        item["description"],
                        json.dumps(item["items"]),
                        item["sort_order"],
                    )
                    for item in DEFAULT_SKILLS
                ],
            )

        if conn.execute("SELECT COUNT(*) FROM education").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO education (
                    period, location, degree, institution, description, highlights_json, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        item["period"],
                        item["location"],
                        item["degree"],
                        item["institution"],
                        item["description"],
                        json.dumps(item["highlights"]),
                        item["sort_order"],
                    )
                    for item in DEFAULT_EDUCATION
                ],
            )

        if conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO projects (
                    slug, title, category, category_label, year_label,
                    summary, problem, solution, highlights_json, stack_json,
                    live_url, repo_url, preview_variant, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        item["slug"],
                        item["title"],
                        item["category"],
                        item["category_label"],
                        item["year_label"],
                        item["summary"],
                        item["problem"],
                        item["solution"],
                        json.dumps(item["highlights"]),
                        json.dumps(item["stack"]),
                        item["live_url"],
                        item["repo_url"],
                        item["preview_variant"],
                        item["sort_order"],
                    )
                    for item in DEFAULT_PROJECTS
                ],
            )


def get_profile(db_path: Path | str = DEFAULT_DB_PATH) -> dict[str, str]:
    """Fetch profile dictionary merged with defaults."""
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT data_json FROM profile WHERE id = 1").fetchone()
        if not row:
            return dict(DEFAULT_PROFILE)
        stored = json.loads(row["data_json"])
        merged = dict(DEFAULT_PROFILE)
        merged.update({k: str(v) for k, v in stored.items() if k in DEFAULT_PROFILE})
        return merged


def update_profile(updates: dict[str, Any], db_path: Path | str = DEFAULT_DB_PATH) -> dict[str, str]:
    """Update allowed profile fields in SQLite and return the updated profile."""
    current = get_profile(db_path)
    for key in DEFAULT_PROFILE:
        if key in updates:
            current[key] = str(updates[key]).strip()

    with get_connection(db_path) as conn:
        conn.execute(
            """
            INSERT INTO profile (id, data_json, updated_at)
            VALUES (1, ?, datetime('now'))
            ON CONFLICT(id) DO UPDATE SET
                data_json = excluded.data_json,
                updated_at = datetime('now')
            """,
            (json.dumps(current),),
        )
    return current


def list_skills(db_path: Path | str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return skill cards ordered by sort_order."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT id, group_tag, title, description, items_json, sort_order FROM skills ORDER BY sort_order ASC, id ASC"
        ).fetchall()
        return [
            {
                "id": row["id"],
                "groupTag": row["group_tag"],
                "title": row["title"],
                "description": row["description"],
                "items": json.loads(row["items_json"]),
                "sortOrder": row["sort_order"],
            }
            for row in rows
        ]


def add_skill(
    group_tag: str,
    title: str,
    description: str,
    items: list[str],
    db_path: Path | str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Insert a new skill category card."""
    with get_connection(db_path) as conn:
        max_order = conn.execute("SELECT COALESCE(MAX(sort_order), 0) FROM skills").fetchone()[0]
        cursor = conn.execute(
            """
            INSERT INTO skills (group_tag, title, description, items_json, sort_order)
            VALUES (?, ?, ?, ?, ?)
            """,
            (group_tag, title, description, json.dumps(items), max_order + 1),
        )
        row = conn.execute("SELECT * FROM skills WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return {
            "id": row["id"],
            "groupTag": row["group_tag"],
            "title": row["title"],
            "description": row["description"],
            "items": json.loads(row["items_json"]),
            "sortOrder": row["sort_order"],
        }


def delete_skill(skill_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete a skill category card by ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM skills WHERE id = ?", (skill_id,))
        return cursor.rowcount > 0


def list_education(db_path: Path | str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return education entries ordered by sort_order."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM education ORDER BY sort_order ASC, id ASC"
        ).fetchall()
        return [
            {
                "id": row["id"],
                "period": row["period"],
                "location": row["location"],
                "degree": row["degree"],
                "institution": row["institution"],
                "description": row["description"],
                "highlights": json.loads(row["highlights_json"]),
                "sortOrder": row["sort_order"],
            }
            for row in rows
        ]


def add_education(
    period: str,
    location: str,
    degree: str,
    institution: str,
    description: str = "",
    highlights: list[str] | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Insert a new education entry at the top of the timeline."""
    clean_highlights = highlights or []
    with get_connection(db_path) as conn:
        min_order = conn.execute("SELECT COALESCE(MIN(sort_order), 1) FROM education").fetchone()[0]
        cursor = conn.execute(
            """
            INSERT INTO education (period, location, degree, institution, description, highlights_json, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (period, location, degree, institution, description, json.dumps(clean_highlights), min_order - 1),
        )
        row = conn.execute("SELECT * FROM education WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return {
            "id": row["id"],
            "period": row["period"],
            "location": row["location"],
            "degree": row["degree"],
            "institution": row["institution"],
            "description": row["description"],
            "highlights": json.loads(row["highlights_json"]),
            "sortOrder": row["sort_order"],
        }


def delete_education(edu_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete an education entry by ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM education WHERE id = ?", (edu_id,))
        return cursor.rowcount > 0


def _row_to_project(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["slug"],
        "dbId": row["id"],
        "title": row["title"],
        "category": row["category"],
        "categoryLabel": row["category_label"],
        "year": row["year_label"],
        "summary": row["summary"],
        "problem": row["problem"],
        "solution": row["solution"],
        "highlights": json.loads(row["highlights_json"]),
        "stack": json.loads(row["stack_json"]),
        "liveUrl": row["live_url"],
        "repoUrl": row["repo_url"],
        "previewVariant": row["preview_variant"],
    }


def list_projects(
    category: str | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> list[dict[str, Any]]:
    """Return projects ordered by sort_order, optionally filtered by category."""
    with get_connection(db_path) as conn:
        if category and category != "all":
            rows = conn.execute(
                "SELECT * FROM projects WHERE category = ? ORDER BY sort_order ASC, id ASC",
                (category,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM projects ORDER BY sort_order ASC, id ASC"
            ).fetchall()
        return [_row_to_project(row) for row in rows]


def add_project(data: dict[str, Any], db_path: Path | str = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Create a new project with a unique slug."""
    base_slug = _slugify(data["title"])
    category = data["category"]
    category_label = data.get("categoryLabel") or (
        "Web & Frontend" if category == "web" else "Python & Data"
    )

    with get_connection(db_path) as conn:
        slug = base_slug
        counter = 2
        while conn.execute("SELECT 1 FROM projects WHERE slug = ?", (slug,)).fetchone():
            slug = f"{base_slug}-{counter}"
            counter += 1

        max_order = conn.execute("SELECT COALESCE(MAX(sort_order), 0) FROM projects").fetchone()[0]
        cursor = conn.execute(
            """
            INSERT INTO projects (
                slug, title, category, category_label, year_label,
                summary, problem, solution, highlights_json, stack_json,
                live_url, repo_url, preview_variant, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                slug,
                data["title"],
                category,
                category_label,
                data["year"],
                data["summary"],
                data["problem"],
                data["solution"],
                json.dumps(data["highlights"]),
                json.dumps(data["stack"]),
                data.get("liveUrl", ""),
                data.get("repoUrl", ""),
                data.get("previewVariant", "portfolio"),
                max_order + 1,
            ),
        )
        row = conn.execute("SELECT * FROM projects WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return _row_to_project(row)


def delete_project(slug: str, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete a project by slug."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM projects WHERE slug = ?", (slug,))
        return cursor.rowcount > 0


def save_contact_message(
    name: str,
    email: str,
    message: str,
    ip_address: str = "",
    db_path: Path | str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Persist a validated visitor inquiry into SQLite and return its metadata."""
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO contact_messages (name, email, message, ip_address)
            VALUES (?, ?, ?, ?)
            """,
            (name, email, message, ip_address),
        )
        row = conn.execute(
            "SELECT id, name, email, status, created_at FROM contact_messages WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
        return dict(row)


def list_contact_messages(
    limit: int = 50,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> list[dict[str, Any]]:
    """Return saved contact messages (most recent first) for local inspection."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, name, email, message, ip_address, status, created_at
            FROM contact_messages
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]


def delete_contact_message(msg_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete a saved contact message by ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM contact_messages WHERE id = ?", (msg_id,))
        return cursor.rowcount > 0


def get_full_portfolio(db_path: Path | str = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Return complete portfolio payload for dynamic rendering."""
    return {
        "profile": get_profile(db_path),
        "skills": list_skills(db_path),
        "education": list_education(db_path),
        "projects": list_projects(db_path=db_path),
    }


def get_stats(db_path: Path | str = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Return non-PII counts for health checks."""
    with get_connection(db_path) as conn:
        projects_count = conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
        skills_count = conn.execute("SELECT COUNT(*) FROM skills").fetchone()[0]
        education_count = conn.execute("SELECT COUNT(*) FROM education").fetchone()[0]
        messages_count = conn.execute("SELECT COUNT(*) FROM contact_messages").fetchone()[0]
        return {
            "database": "sqlite",
            "projectsCount": projects_count,
            "skillsCount": skills_count,
            "educationCount": education_count,
            "messagesCount": messages_count,
        }
