#!/usr/bin/env python3
"""Check a three-round curriculum's declared structure, not its academic accuracy."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


ROUNDS = ("R1", "R2", "R3")
FILE_KINDS = ("text_files", "exercise_files", "answer_files")
MARKER_KINDS = ("module", "question", "answer")
TIME_KINDS = ("read", "exercises", "review", "projects")
SOURCE_STATES = ("verified", "unverified", "restricted")
MAX_MINUTES = 525_600
STANDARD_FILES = (
    "README.md", "AGENTS.md", "resources/README.md",
    "study/mastery-rubric.md", "study/transfer-exam.md",
    "study/transfer-exam-answers.md", "study/progress.md",
    "study/glossary.md", "study/review-report.md",
)
MODULE_ID = re.compile(r"M\d{2,}", re.ASCII)
SOURCE_ID = re.compile(r"S\d{2,}", re.ASCII)
QUESTION_ID = re.compile(r"(R[123])-(M\d{2,})-\d{2,}", re.ASCII)
MARKER = re.compile(r"<!--\s*(module|question|answer)\s*:\s*([^<>]+?)\s*-->")
INLINE_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()]+))(?=\s|\))")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def unique_json_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def without_code(text):
    """Drop fenced code and simple inline code for structural/link checks."""
    lines, fence = [], None
    for line in text.splitlines(keepends=True):
        match = FENCE.match(line)
        if fence is None:
            if match:
                fence = match.group(1)
            else:
                lines.append(line)
        elif (
            match
            and match.group(1)[0] == fence[0]
            and len(match.group(1)) >= len(fence)
            and not line[match.end():].strip()
        ):
            fence = None
        # Preserve newlines for readable line boundaries.
        else:
            lines.append("\n")
    return re.sub(r"(`+)[^`\n]*\1", "", "".join(lines))


def audit(root):
    """Return (statistics, errors). Never write to the curriculum repository."""
    root = Path(root).resolve()
    errors = []
    statistics = {
        "rounds": {}, "characters": 0, "questions": 0,
        "sources_by_status": dict.fromkeys(SOURCE_STATES, 0),
        "sources_by_module": {}, "links_checked": 0,
        "markdown_files_checked": 0,
    }
    cache = {}

    def error(label, explanation):
        errors.append(f"{label}: {explanation}")

    def secure_path(value, label):
        if not nonblank(value) or "\\" in value or "\x00" in value:
            error(label, "expected a nonempty relative POSIX path")
            return None
        relative = PurePosixPath(value)
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            error(label, "manifest path must stay under the curriculum root")
            return None
        try:
            path = (root / relative).resolve()
            path.relative_to(root)
            if not path.is_file():
                error(label, f"missing file {value!r}")
                return None
            return path
        except (OSError, RuntimeError, ValueError):
            error(label, f"invalid or escaping path: {value!r}")
            return None

    def read(path):
        if path not in cache:
            try:
                cache[path] = path.read_bytes().decode("utf-8")
            except (OSError, UnicodeError) as exc:
                error(path.relative_to(root).as_posix(), f"cannot read UTF-8 text: {exc.__class__.__name__}")
                cache[path] = None
        return cache[path]

    manifest_path = secure_path("curriculum.json", "curriculum.json")
    if manifest_path is None:
        return statistics, errors
    text = read(manifest_path)
    if text is None:
        return statistics, errors
    try:
        manifest = json.loads(text, object_pairs_hook=unique_json_keys)
    except ValueError as exc:
        error("curriculum.json", f"invalid JSON: {exc}")
        return statistics, errors
    if not isinstance(manifest, dict):
        error("curriculum.json", "must be a JSON object")
        return statistics, errors
    if type(manifest.get("schema_version")) is not int or manifest.get("schema_version") != 1:
        error("schema_version", "must equal integer 1")
    if not nonblank(manifest.get("subject")):
        error("subject", "must be a nonempty string")

    for name in STANDARD_FILES:
        secure_path(name, "required file")

    # Registered module inventory (required modules are the coverage contract).
    modules = {}
    raw_modules = manifest.get("modules")
    if not isinstance(raw_modules, list) or not raw_modules:
        error("modules", "must be a nonempty array")
        raw_modules = []
    for index, entry in enumerate(raw_modules):
        label = f"modules[{index}]"
        if not isinstance(entry, dict):
            error(label, "must be an object")
            continue
        identifier = entry.get("id")
        if not isinstance(identifier, str) or not MODULE_ID.fullmatch(identifier):
            error(label, "id must look like M01")
            continue
        if identifier in modules:
            error(label, f"duplicate module ID {identifier}")
            continue
        if not nonblank(entry.get("title")):
            error(label, "title must be a nonempty string")
        if type(entry.get("required")) is not bool:
            error(label, "required must be a JSON boolean")
        modules[identifier] = entry.get("required") is True
    required = {identifier for identifier, is_required in modules.items() if is_required}
    if not required:
        error("modules", "at least one required module is needed")

    # Each listed physical file is owned by exactly one round/role.
    ownership = {}
    raw_rounds = manifest.get("rounds")
    if not isinstance(raw_rounds, dict):
        error("rounds", "must be an object containing R1, R2, R3")
        raw_rounds = {}
    for extra in set(raw_rounds) - set(ROUNDS):
        error("rounds", f"unregistered round {extra!r}")

    all_time = {kind: [0, 0] for kind in TIME_KINDS}
    for round_id in ROUNDS:
        data = raw_rounds.get(round_id)
        if not isinstance(data, dict):
            error(round_id, "missing or invalid round object")
            data = {}
        stats = {
            "characters": 0, "required_modules_covered": 0, "questions": 0,
            "answers": 0, "matched_questions": 0, "time_minutes": {},
            "total_minutes": None,
        }
        statistics["rounds"][round_id] = stats
        seen = {kind: set() for kind in MARKER_KINDS}
        for file_kind, expected in zip(FILE_KINDS, MARKER_KINDS):
            label = f"{round_id}.{file_kind}"
            files = data.get(file_kind)
            if not isinstance(files, list) or not files:
                error(label, "must be a nonempty file list")
                continue
            for filename in files:
                path = secure_path(filename, label)
                if path is None:
                    continue
                if path.suffix.lower() != ".md":
                    error(label, f"expected a Markdown file, got {filename!r}")
                    continue
                if path in ownership:
                    error(label, f"duplicate physical file {filename!r}; already listed in {ownership[path]}")
                    continue
                ownership[path] = label
                body = read(path)
                if body is None:
                    continue
                if expected == "module":
                    # Decoded Unicode code points, including Markdown, spaces and all newlines.
                    stats["characters"] += len(body)
                for match in MARKER.finditer(without_code(body)):
                    kind, identifier = match.groups()
                    if match.group() != f"<!-- {kind}:{identifier} -->":
                        error(filename, f"marker must use exact syntax: <!-- {kind}:{identifier} -->")
                        continue
                    if kind != expected:
                        error(filename, f"unexpected {kind} marker {identifier}; expected {expected}")
                        continue
                    if kind == "module":
                        if not MODULE_ID.fullmatch(identifier) or identifier not in modules:
                            error(filename, f"unregistered or invalid module {identifier!r}")
                            continue
                    else:
                        parsed = QUESTION_ID.fullmatch(identifier)
                        if parsed is None:
                            error(filename, f"invalid {kind} ID {identifier!r}; expected {round_id}-M01-01")
                            continue
                        question_round, module_id = parsed.groups()
                        if question_round != round_id:
                            error(filename, f"{kind} marker {identifier} belongs to a different round")
                            continue
                        if module_id not in modules:
                            error(filename, f"unregistered module {module_id} in {identifier}")
                            continue
                    if kind != "module" and identifier in seen[kind]:
                        error(filename, f"duplicate {kind} ID {identifier} within {round_id}")
                    seen[kind].add(identifier)
        for missing in sorted(required - seen["module"]):
            error(round_id, f"missing required module marker {missing}")
        for missing in sorted(seen["question"] - seen["answer"]):
            error(round_id, f"question without answer: {missing}")
        for orphan in sorted(seen["answer"] - seen["question"]):
            error(round_id, f"answer without question: {orphan}")
        matched = seen["question"] & seen["answer"]
        matched_modules = {QUESTION_ID.fullmatch(identifier).group(2) for identifier in matched}
        for missing in sorted(required - matched_modules):
            error(round_id, f"no matched question/answer for required module {missing}")
        for question in sorted(seen["question"] | seen["answer"]):
            module_id = QUESTION_ID.fullmatch(question).group(2)
            if module_id not in seen["module"]:
                error(round_id, f"{question} refers to a module absent from this round's main text")
        stats["required_modules_covered"] = len(required & seen["module"])
        stats["questions"] = len(seen["question"])
        stats["answers"] = len(seen["answer"])
        stats["matched_questions"] = len(matched)
        statistics["characters"] += stats["characters"]
        statistics["questions"] += len(matched)

        times = data.get("time_minutes")
        if not isinstance(times, dict):
            error(f"{round_id}.time_minutes", "must be an object")
            times = {}
        for extra in set(times) - set(TIME_KINDS):
            error(f"{round_id}.time_minutes", f"unknown time category {extra!r}")
        for kind in TIME_KINDS:
            pair = times.get(kind)
            if (
                not isinstance(pair, list)
                or len(pair) != 2
                or any(type(endpoint) is not int or not 0 <= endpoint <= MAX_MINUTES for endpoint in pair)
                or pair[0] > pair[1]
            ):
                error(f"{round_id}.time_minutes.{kind}",
                      f"expected [min,max] integer minutes with 0 <= min <= max <= {MAX_MINUTES}")
                continue
            stats["time_minutes"][kind] = pair
            for i in (0, 1):
                all_time[kind][i] += pair[i]
        if len(stats["time_minutes"]) == len(TIME_KINDS):
            stats["total_minutes"] = [
                sum(stats["time_minutes"][kind][i] for kind in TIME_KINDS) for i in (0, 1)
            ]
    if all(statistics["rounds"][r]["total_minutes"] is not None for r in ROUNDS):
        statistics["time_minutes"] = all_time
        statistics["total_minutes"] = [
            sum(all_time[kind][i] for kind in TIME_KINDS) for i in (0, 1)
        ]

    # Source records are declarations of access status, not independent fact verification.
    inventory = manifest.get("sources")
    if not isinstance(inventory, list) or not inventory:
        error("sources", "must be a nonempty array")
        inventory = []
    seen_sources = set()
    by_module = {identifier: dict.fromkeys(SOURCE_STATES, 0) for identifier in modules}
    for index, entry in enumerate(inventory):
        label = f"sources[{index}]"
        if not isinstance(entry, dict):
            error(label, "must be an object")
            continue
        identifier = entry.get("id")
        if not isinstance(identifier, str) or not SOURCE_ID.fullmatch(identifier):
            error(label, "id must look like S01")
            continue
        if identifier in seen_sources:
            error(label, f"duplicate source ID {identifier}")
            continue
        seen_sources.add(identifier)
        for field in ("title", "author", "type"):
            if not nonblank(entry.get(field)):
                error(label, f"{field} must be a nonempty string")
        url = entry.get("url")
        try:
            parsed = urlsplit(url) if nonblank(url) else None
            valid_url = (
                parsed is not None and parsed.scheme in ("http", "https")
                and parsed.hostname is not None and not any(char.isspace() for char in url)
                and parsed.username is None and parsed.password is None
            )
        except ValueError:
            valid_url = False
        if not valid_url:
            error(label, "url must be an HTTP(S) link without embedded credentials or whitespace")
        checked = entry.get("checked_date")
        try:
            if not isinstance(checked, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked, re.ASCII):
                raise ValueError
            datetime.date.fromisoformat(checked)
        except ValueError:
            error(label, "checked_date must be a real date in YYYY-MM-DD format")
        state = entry.get("verified")
        valid_state = state in SOURCE_STATES
        if not valid_state:
            error(label, f"verified must be one of {', '.join(SOURCE_STATES)}")
        else:
            statistics["sources_by_status"][state] += 1
        mapping = entry.get("modules")
        if not isinstance(mapping, list) or not mapping:
            error(label, "modules must be a nonempty list of known module IDs")
            continue
        seen_mapping = set()
        for module_id in mapping:
            if not isinstance(module_id, str) or module_id not in modules:
                error(label, f"unregistered source module {module_id!r}")
                continue
            if module_id in seen_mapping:
                error(label, f"duplicate module mapping {module_id}")
                continue
            seen_mapping.add(module_id)
            if valid_state:
                by_module[module_id][state] += 1
    statistics["sources_by_module"] = by_module
    for module_id in sorted(required):
        if not sum(by_module[module_id].values()):
            error("sources", f"no declared source mapped to required module {module_id}")

    # Basic inline relative-link targets in Markdown, ignoring hidden paths, anchors,
    # external URLs, fenced code, and Markdown reference-style link definitions.
    scanned = set()
    for filename in sorted(p for p in root.rglob("*") if p.suffix.lower() == ".md"):
        relative = filename.relative_to(root)
        if any(part.startswith(".") for part in relative.parts):
            continue
        try:
            canonical = filename.resolve()
            canonical.relative_to(root)
        except (OSError, RuntimeError, ValueError):
            error(relative.as_posix(), "Markdown path escapes curriculum root")
            continue
        if canonical in scanned or not canonical.is_file():
            continue
        scanned.add(canonical)
        body = read(canonical)
        if body is None:
            continue
        statistics["markdown_files_checked"] += 1
        for match in INLINE_LINK.finditer(without_code(body)):
            target = match.group(1) or match.group(2)
            try:
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                path_part = unquote(parsed.path)
                if path_part.startswith(("/", "\\")):
                    raise ValueError("absolute path")
                destination = (canonical.parent / path_part).resolve()
                destination.relative_to(root)
            except (OSError, RuntimeError, ValueError):
                error(relative.as_posix(), f"invalid or escaping internal link {target!r}")
                continue
            statistics["links_checked"] += 1
            if not destination.exists():
                error(relative.as_posix(), f"broken internal link {target!r}")

    return statistics, errors


def display_range(pair):
    return f"{pair[0]}–{pair[1]} min ({pair[0]/60:.1f}–{pair[1]/60:.1f} h)"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."),
                        help="curriculum repository root (default: current directory)")
    parser.add_argument("--json", action="store_true", help="write structured statistics and errors")
    args = parser.parse_args(argv)
    stats, errors = audit(args.root)
    if args.json:
        print(json.dumps({"statistics": stats, "errors": errors}, ensure_ascii=False, indent=2))
    else:
        for round_id, row in stats["rounds"].items():
            print(f"{round_id}: {row['characters']:,} main-text Unicode characters; "
                  f"{row['required_modules_covered']} required modules; "
                  f"{row['questions']} questions/{row['answers']} answers; "
                  f"{row['matched_questions']} matched")
            for kind in TIME_KINDS:
                if kind in row["time_minutes"]:
                    print(f"  {kind}: {display_range(row['time_minutes'][kind])}")
            if row["total_minutes"] is not None:
                print(f"  total: {display_range(row['total_minutes'])}")
        print(f"Total: {stats['characters']:,} main-text Unicode characters; "
              f"{stats['questions']} matched questions")
        if "total_minutes" in stats:
            print(f"Declared total budget: {display_range(stats['total_minutes'])}")
        print(f"Declared source-status counts: {stats['sources_by_status']}")
        for module_id, counts in stats["sources_by_module"].items():
            print(f"  {module_id}: {counts}")
        print(f"Markdown files scanned: {stats['markdown_files_checked']}; "
              f"relative inline link targets checked: {stats['links_checked']}")
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Structure check: {'FAIL' if errors else 'PASS'} ({len(errors)} errors)")
        print("Limits: does not check prose quality, academic claims, mathematics, "
              "answer correctness, external URLs, link anchors, or declared time-budget accuracy.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
