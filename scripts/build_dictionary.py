import argparse
import csv
import hashlib
import json
from os.path import relpath
from pathlib import Path
import re
import yaml

# .../CISSP-Zero-to-Hero/scripts/build_dictionary.py -> parent.parent is repo root
REPO_ROOT = Path(__file__).resolve().parent.parent
TERMS_DIR = REPO_ROOT / "terms"
OUT_DIR = Path(__file__).resolve().parent / "output"

# Scan DOMAIN1..DOMAIN8 (and any nested DICTIONARY.md files)
SOURCE_GLOBS = ["DOMAIN*/**/DICTIONARY.md", "**/DICTIONARY.md"]
NOTES_DIRS = [REPO_ROOT / f"DOMAIN{i}" for i in range(1, 9)] + [
    p for p in [
        REPO_ROOT / "README.md",
        REPO_ROOT / "SUMMARY.md",
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "SUPPORT.md",
    ] if p.exists()
]


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def parse_dictionary_files() -> dict[str, dict]:
    """Parses 'Term: Definition' lines from DICTIONARY.md files and deduplicates by slug."""
    entries: dict[str, dict] = {}
    seen_files: set[Path] = set()
    line_pattern = re.compile(r"^\*?\*?([^:*\n]{2,100})\*?\*?:\s+(.+)$")

    for pattern in SOURCE_GLOBS:
        for dict_path in REPO_ROOT.glob(pattern):
            resolved = dict_path.resolve()
            if resolved in seen_files:
                continue
            if "terms" in dict_path.parts or ".git" in dict_path.parts or ".obsidian" in dict_path.parts:
                continue
            seen_files.add(resolved)

            domain_label = dict_path.parent.name
            for raw_line in dict_path.read_text(encoding="utf-8").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                match = line_pattern.match(line)
                if not match:
                    continue

                term_name = match.group(1).strip().strip("*").strip()
                definition = match.group(2).strip()
                slug = slugify(term_name)
                if not slug:
                    continue

                rel_ref = str(dict_path.relative_to(REPO_ROOT)).replace("\\", "/")
                source_rec = {
                    "name": f"CISSP Domain Dictionary ({domain_label})",
                    "ref": rel_ref,
                    "url": "",
                    "excerpt": definition,
                }

                if slug not in entries:
                    entries[slug] = {
                        "term": term_name,
                        "slug": slug,
                        "aliases": [],
                        "domains": [domain_label],
                        "sources": [source_rec],
                        "needs_review": False,
                        "review_reasons": [],
                    }
                else:
                    rec = entries[slug]
                    if term_name != rec["term"] and term_name not in rec["aliases"]:
                        rec["aliases"].append(term_name)
                    if domain_label not in rec["domains"]:
                        rec["domains"].append(domain_label)
                    rec["sources"].append(source_rec)

    for slug, rec in entries.items():
        unique_defs = {s["excerpt"].strip().lower() for s in rec["sources"]}
        if len(rec["domains"]) > 1:
            rec["needs_review"] = True
            rec["review_reasons"].append("appears_in_multiple_domains")
        if len(unique_defs) > 1:
            rec["needs_review"] = True
            rec["review_reasons"].append("conflicting_definitions")
        if len(rec["sources"][0]["excerpt"]) < 35:
            rec["needs_review"] = True
            rec["review_reasons"].append("short_definition")

    return entries


def write_term_markdown(entries: dict[str, dict]) -> tuple[int, int]:
    """Creates terms/<slug>.md without overwriting already existing files."""
    TERMS_DIR.mkdir(parents=True, exist_ok=True)
    created = 0
    skipped = 0

    for slug, rec in sorted(entries.items()):
        md_path = TERMS_DIR / f"{slug}.md"
        if md_path.exists():
            skipped += 1
            continue

        status = "needs_review" if rec["needs_review"] else "draft_auto"
        frontmatter = {
            "term": rec["term"],
            "slug": rec["slug"],
            "aliases": rec["aliases"],
            "domains": rec["domains"],
            "review_status": status,
            "review_reasons": rec["review_reasons"],
            "sources": [
                {
                    "name": s["name"],
                    "ref": s["ref"],
                    "url": s["url"],
                }
                for s in rec["sources"]
            ],
        }

        source_blocks = [
            f"### {s['name']} (`{s['ref']}`)\n"
            f"> \"{s['excerpt']}\"\n"
            f"> Source: `{s['ref']}`"
            for s in rec["sources"]
        ]

        body = (
            "## Summary\n"
            "<!-- Write a concise, original summary and cite authoritative external standards (NIST, MITRE, ENISA). -->\n\n"
            "## Cited Definitions & Excerpts\n"
            + "\n\n".join(source_blocks)
            + "\n\n## Practical & CISSP Context\n"
            "<!-- Add governance, risk, IAM/IGA, OT/IT, or exam relevance here. -->\n"
        )

        yaml_str = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip()
        md_path.write_text(f"---\n{yaml_str}\n---\n\n{body}", encoding="utf-8")
        created += 1

    return created, skipped


def write_review_queue_and_wp_export(entries: dict[str, dict]) -> None:
    """Generates review_queue.csv and dictionary_wp.json under scripts/output/."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue_rows = []
    wp_items = []

    for slug, rec in sorted(entries.items()):
        primary_excerpt = rec["sources"][0]["excerpt"]
        sources_summary = "; ".join(f"{s['name']} [{s['ref']}]" for s in rec["sources"])
        payload_str = json.dumps(
            {"term": rec["term"], "excerpt": primary_excerpt, "sources": sources_summary},
            ensure_ascii=False,
        )
        content_hash = hashlib.sha256(payload_str.encode("utf-8")).hexdigest()[:16]

        wp_items.append(
            {
                "slug": slug,
                "term": rec["term"],
                "summary": primary_excerpt,
                "domains": rec["domains"],
                "sources": sources_summary,
                "review_status": "needs_review" if rec["needs_review"] else "draft_auto",
                "content_hash": content_hash,
            }
        )

        if rec["needs_review"]:
            queue_rows.append(
                {
                    "slug": slug,
                    "term": rec["term"],
                    "domains": ", ".join(rec["domains"]),
                    "reasons": ", ".join(rec["review_reasons"]),
                    "file": f"terms/{slug}.md",
                }
            )

    with (OUT_DIR / "review_queue.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["slug", "term", "domains", "reasons", "file"])
        writer.writeheader()
        writer.writerows(queue_rows)

    (OUT_DIR / "dictionary_wp.json").write_text(
        json.dumps(wp_items, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def collect_target_markdown_files() -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for item in NOTES_DIRS:
        if not item.exists():
            continue
        candidates = [item] if item.is_file() else list(item.rglob("*.md"))
        for f in candidates:
            rf = f.resolve()
            if rf in seen:
                continue
            if TERMS_DIR in f.parents or f.parent == TERMS_DIR:
                continue
            if "scripts" in f.parts or ".git" in f.parts or ".obsidian" in f.parts:
                continue
            seen.add(rf)
            files.append(f)
    return files


def link_terms_in_notes(entries: dict[str, dict], apply_changes: bool = False) -> int:
    """Links first occurrence of known terms in Markdown notes outside code/links/headings."""
    lookup: list[tuple[str, str]] = []
    for slug, rec in entries.items():
        rel_target = f"terms/{slug}.md"
        lookup.append((rec["term"], rel_target))
        for alias in rec["aliases"]:
            lookup.append((alias, rel_target))

    lookup.sort(key=lambda pair: len(pair[0]), reverse=True)
    if not lookup:
        return 0

    escaped_terms = "|".join(re.escape(name) for name, _ in lookup)
    term_regex = re.compile(rf"(?<!\w)({escaped_terms})(?!\w)", re.IGNORECASE)
    label_to_target = {name.lower(): target for name, target in lookup}

    protected_regex = re.compile(
        r"(```[\s\S]*?```|`[^`\n]+`|\[[^\]]*\]\([^\)]*\)|\[\[[^\]]*\]\]|^#.*$)",
        re.MULTILINE,
    )

    updated_files = 0
    for md_file in collect_target_markdown_files():
        original = md_file.read_text(encoding="utf-8")
        linked_once: set[str] = set()

        def replace_outside_protected(segment: str) -> str:
            def sub_term(m: re.Match) -> str:
                matched_text = m.group(1)
                key = matched_text.lower()
                target = label_to_target.get(key)
                if not target or target in linked_once:
                    return matched_text
                linked_once.add(target)
                href = relpath(REPO_ROOT / target, start=md_file.parent).replace("\\", "/")
                return f"[{matched_text}]({href})"

            return term_regex.sub(sub_term, segment)

        parts = []
        last_idx = 0
        for pm in protected_regex.finditer(original):
            parts.append(replace_outside_protected(original[last_idx : pm.start()]))
            parts.append(pm.group(0))
            last_idx = pm.end()
        parts.append(replace_outside_protected(original[last_idx:]))
        new_text = "".join(parts)

        if new_text != original:
            updated_files += 1
            if apply_changes:
                md_file.write_text(new_text, encoding="utf-8")

    return updated_files


def main() -> None:
    parser = argparse.ArgumentParser(description="Build CISSP dictionary files and link notes.")
    parser.add_argument(
        "--apply-links",
        action="store_true",
        help="Write Markdown links into domain/summary notes (default is dry-run).",
    )
    args = parser.parse_args()

    all_entries = parse_dictionary_files()
    created, skipped = write_term_markdown(all_entries)
    write_review_queue_and_wp_export(all_entries)
    changed_notes = link_terms_in_notes(all_entries, apply_changes=args.apply_links)

    print(f"Total unique terms parsed: {len(all_entries)}")
    print(f"Term Markdown files created: {created} (skipped existing: {skipped})")
    print(f"Review queue: {OUT_DIR / 'review_queue.csv'}")
    print(f"WordPress payload: {OUT_DIR / 'dictionary_wp.json'}")
    mode_label = "applied" if args.apply_links else "dry-run"
    print(f"Notes linked ({mode_label}): {changed_notes}")


if __name__ == "__main__":
    main()