#!/usr/bin/env python3
"""Render a training website from structured TOML metadata."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from collections.abc import Mapping
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - exercised on Python 3.10
    try:
        import tomli as tomllib
    except ModuleNotFoundError as exc:  # pragma: no cover
        raise SystemExit(
            "Python 3.11 or newer is required, or install the maintenance "
            "dependencies to provide tomli."
        ) from exc

try:
    from jinja2 import (
        Environment,
        FileSystemLoader,
        StrictUndefined,
        TemplateError,
    )
except ModuleNotFoundError as exc:  # pragma: no cover
    raise SystemExit(
        "Jinja2 is required; install the dependencies from "
        "maintenance-requirements.txt."
    ) from exc


SCRIPT_DIR = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPT_DIR.parent
TEMPLATE_DIR = REPOSITORY_ROOT / "templates"
DEFAULT_REPOSITORY_TEMPLATE = TEMPLATE_DIR / "repository-readme.md.jinja"
DEFAULT_PAGE_TEMPLATE = TEMPLATE_DIR / "training-page.md.jinja"
DEFAULT_CONFIG_TEMPLATE = TEMPLATE_DIR / "jekyll-config.yml.jinja"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Render README.md, docs/README.md, and docs/_config.yml from "
            "training.toml."
        )
    )
    parser.add_argument("metadata", type=Path, help="Path to training.toml.")
    parser.add_argument(
        "--repository-template",
        type=Path,
        default=DEFAULT_REPOSITORY_TEMPLATE,
        help="Repository-README template. Defaults to the bundled template.",
    )
    parser.add_argument(
        "--page-template",
        type=Path,
        default=DEFAULT_PAGE_TEMPLATE,
        help="Landing-page template. Defaults to the bundled template.",
    )
    parser.add_argument(
        "--config-template",
        type=Path,
        default=DEFAULT_CONFIG_TEMPLATE,
        help="Jekyll-config template. Defaults to the bundled template.",
    )
    parser.add_argument(
        "--repository-output",
        type=Path,
        help="Repository output. Defaults to README.md beside training.toml.",
    )
    parser.add_argument(
        "--page-output",
        type=Path,
        help="Page output. Defaults to docs/README.md beside training.toml.",
    )
    parser.add_argument(
        "--config-output",
        type=Path,
        help="Config output. Defaults to docs/_config.yml beside training.toml.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if any output is missing or differs; do not write files.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat metadata consistency warnings as errors.",
    )
    return parser.parse_args()


def require_mapping(value: Any, field: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError(f"{field} must be a table")
    return value


def require_non_empty_string(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value


def require_positive_integer(value: Any, field: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise ValueError(f"{field} must be a positive integer")
    return value


def require_non_negative_integer(value: Any, field: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{field} must be a non-negative integer")
    return value


def validate(metadata: Mapping[str, Any]) -> list[str]:
    required_fields = (
        "schema_version",
        "id",
        "title",
        "summary",
        "learning_outcomes",
        "source",
        "delivery",
        "audience",
        "prerequisites",
        "materials",
    )
    missing = [field for field in required_fields if field not in metadata]
    if missing:
        raise ValueError("missing required field(s): " + ", ".join(missing))

    schema_version = metadata["schema_version"]
    if schema_version not in (1, 2):
        raise ValueError("only schema_version = 1 or 2 is supported")
    if schema_version == 1 and "sessions" not in metadata:
        raise ValueError("schema_version = 1 requires sessions")
    require_non_empty_string(metadata["id"], "id")
    require_non_empty_string(metadata["title"], "title")
    require_non_empty_string(metadata["summary"], "summary")

    learning_outcomes = metadata["learning_outcomes"]
    if not isinstance(learning_outcomes, list) or not learning_outcomes:
        raise ValueError("learning_outcomes must be a non-empty array")
    for index, outcome in enumerate(learning_outcomes, start=1):
        field = f"learning_outcomes[{index}]"
        if schema_version == 1:
            require_non_empty_string(outcome, field)
            continue
        outcome = require_mapping(outcome, field)
        require_non_empty_string(outcome.get("statement"), f"{field}.statement")
        competencies = outcome.get("competencies", [])
        if not isinstance(competencies, list):
            raise ValueError(f"{field}.competencies must be an array")
        for competency_index, competency in enumerate(competencies, start=1):
            require_non_empty_string(
                competency, f"{field}.competencies[{competency_index}]"
            )

    delivery = require_mapping(metadata["delivery"], "delivery")
    course_minutes = require_positive_integer(
        delivery.get("duration_minutes"), "delivery.duration_minutes"
    )
    session_count = require_positive_integer(
        delivery.get("session_count"), "delivery.session_count"
    )
    duration_kind = delivery.get("duration_kind", "fixed")
    if duration_kind not in ("fixed", "minimum"):
        raise ValueError("delivery.duration_kind must be 'fixed' or 'minimum'")
    schedule_complete = delivery.get("schedule_complete", True)
    if not isinstance(schedule_complete, bool):
        raise ValueError("delivery.schedule_complete must be a boolean")
    if "session_duration_minutes" in delivery:
        raise ValueError(
            "delivery.session_duration_minutes was renamed to "
            "delivery.target_session_duration_minutes"
        )
    target_session_minutes = None
    if "target_session_duration_minutes" in delivery:
        target_session_minutes = require_positive_integer(
            delivery["target_session_duration_minutes"],
            "delivery.target_session_duration_minutes",
        )

    sessions = metadata.get("sessions", [])
    if not isinstance(sessions, list):
        raise ValueError("sessions must be an array of tables")
    if schedule_complete and not sessions:
        raise ValueError("a complete schedule must define at least one session")

    declared_session_minutes = 0
    warnings: list[str] = []
    if len(sessions) != session_count:
        message = (
            f"delivery.session_count is {session_count}, but {len(sessions)} "
            "sessions are defined"
        )
        if schedule_complete:
            raise ValueError(message)
        warnings.append(message)
    for index, raw_session in enumerate(sessions, start=1):
        session = require_mapping(raw_session, f"sessions[{index}]")
        session_minutes = require_positive_integer(
            session.get("duration_minutes"),
            f"sessions[{index}].duration_minutes",
        )
        declared_session_minutes += session_minutes
        if (
            target_session_minutes is not None
            and session_minutes != target_session_minutes
        ):
            warnings.append(
                f"{session.get('title', f'session {index}')} declares "
                f"{session_minutes} minutes but the delivery target is "
                f"{target_session_minutes}"
            )
        items = session.get("items")
        if not isinstance(items, list):
            raise ValueError(f"sessions[{index}].items must be an array")
        if schedule_complete and not items:
            raise ValueError(f"sessions[{index}].items must not be empty")
        listed_minutes = 0
        for item_index, raw_item in enumerate(items, start=1):
            item = require_mapping(
                raw_item, f"sessions[{index}].items[{item_index}]"
            )
            require_non_empty_string(
                item.get("subject"),
                f"sessions[{index}].items[{item_index}].subject",
            )
            listed_minutes += require_positive_integer(
                item.get("duration_minutes"),
                f"sessions[{index}].items[{item_index}].duration_minutes",
            )
        if listed_minutes != session_minutes:
            warnings.append(
                f"{session.get('title', f'session {index}')} declares "
                f"{session_minutes} minutes but its items total {listed_minutes}"
            )

    if sessions and declared_session_minutes != course_minutes:
        message = (
            f"course duration is {course_minutes} minutes, but the sessions "
            f"declare {declared_session_minutes}"
        )
        if schedule_complete:
            raise ValueError(message)
        warnings.append(message)

    materials = metadata["materials"]
    if schema_version == 1:
        require_mapping(materials, "materials")
    else:
        if not isinstance(materials, list) or not materials:
            raise ValueError("materials must be a non-empty array of tables")
        for index, raw_material in enumerate(materials, start=1):
            material = require_mapping(raw_material, f"materials[{index}]")
            require_non_empty_string(
                material.get("kind"), f"materials[{index}].kind"
            )
            require_non_empty_string(
                material.get("path"), f"materials[{index}].path"
            )

    if "level" in metadata:
        level = require_mapping(metadata["level"], "level")
        level_total = sum(
            require_non_negative_integer(level.get(field), f"level.{field}")
            for field in (
                "introductory_percent",
                "intermediate_percent",
                "advanced_percent",
            )
        )
        if level_total != 100:
            raise ValueError(f"level percentages total {level_total}, not 100")

    return warnings


def format_duration(minutes: Any) -> str:
    value = require_positive_integer(minutes, "duration")
    hours, remainder = divmod(value, 60)
    parts: list[str] = []
    if hours:
        parts.append(f"{hours} hour" + ("s" if hours != 1 else ""))
    if remainder:
        parts.append(f"{remainder} minute" + ("s" if remainder != 1 else ""))
    return " ".join(parts)


def competency_label(identifier: Any) -> str:
    if not isinstance(identifier, str) or not identifier:
        raise ValueError("competency identifiers must be non-empty strings")
    groups = identifier.split(".")
    return ": ".join(group.replace("-", " ").capitalize() for group in groups)


def yaml_string(value: Any) -> str:
    text = require_non_empty_string(value, "YAML string")
    return json.dumps(text, ensure_ascii=False)


def render_template(
    metadata: Mapping[str, Any], template_path: Path
) -> str:
    template_path = template_path.resolve()
    loader_paths = [template_path.parent]
    default_parent = TEMPLATE_DIR.resolve()
    if default_parent not in loader_paths:
        loader_paths.append(default_parent)
    environment = Environment(
        loader=FileSystemLoader(loader_paths),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    environment.filters["duration"] = format_duration
    environment.filters["competency_label"] = competency_label
    environment.filters["yaml_string"] = yaml_string
    template = environment.get_template(template_path.name)
    return template.render(**metadata).rstrip() + "\n"


def write_atomically(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp", text=True
    )
    temporary_path = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as file:
            file.write(content)
        os.replace(temporary_path, path)
    except BaseException:
        temporary_path.unlink(missing_ok=True)
        raise


def check_outputs(outputs: list[tuple[Path, str]]) -> int:
    stale = False
    for path, expected in outputs:
        try:
            current = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            print(f"outdated: {path} does not exist", file=sys.stderr)
            stale = True
            continue
        if current != expected:
            print(f"outdated: regenerate {path}", file=sys.stderr)
            stale = True
        else:
            print(f"current: {path}")
    return 1 if stale else 0


def main() -> int:
    args = parse_args()
    metadata_path = args.metadata.resolve()
    course_root = metadata_path.parent
    repository_output = (
        args.repository_output.resolve()
        if args.repository_output
        else course_root / "README.md"
    )
    page_output = (
        args.page_output.resolve()
        if args.page_output
        else course_root / "docs" / "README.md"
    )
    config_output = (
        args.config_output.resolve()
        if args.config_output
        else course_root / "docs" / "_config.yml"
    )
    output_paths = {repository_output, page_output, config_output}
    if len(output_paths) != 3:
        print("error: all output paths must differ", file=sys.stderr)
        return 2

    try:
        with metadata_path.open("rb") as file:
            metadata = tomllib.load(file)
        warnings = validate(metadata)
        outputs = [
            (
                repository_output,
                render_template(metadata, args.repository_template),
            ),
            (page_output, render_template(metadata, args.page_template)),
            (config_output, render_template(metadata, args.config_template)),
        ]
    except (OSError, TemplateError, ValueError, tomllib.TOMLDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    if warnings and args.strict:
        return 2

    if args.check:
        return check_outputs(outputs)

    for path, content in outputs:
        write_atomically(path, content)
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
