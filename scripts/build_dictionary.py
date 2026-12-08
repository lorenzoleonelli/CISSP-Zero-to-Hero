import argparse
import csv
import hashlib
import json
from os.path import relpath
from pathlib import Path
import re
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_DIR = Path(__file__).resolve().parent
RAW_DIR = SCRIPT_DIR / "raw_sources"
TERMS_DIR = REPO_ROOT / "terms"
OUT_DIR = SCRIPT_DIR / "output"

NOTES_DIRS = [REPO_ROOT / f"DOMAIN{i}" for i in range(1, 9)] + [
    p
    for p in [
        REPO_ROOT / "README.md",
        REPO_ROOT / "SUMMARY.md",
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "SUPPORT.md",
    ]
    if p.exists()
]

RFC_FLAG_MAP = {
    "N": "Normative / Defined term",
    "O": "Other / Non-security term",
    "D": "Deprecated usage",
    "I": "Informational / Cross-reference",
}


def clean_no_cissp(text: str) -> str:
    """Removes standalone/word occurrences of 'CISSP' and cleans extra whitespace."""
    cleaned = re.sub(r"\bCISSP\b", "", text, flags=re.IGNORECASE)
    cleaned = re.sub(r"\(\s*\)", "", cleaned)
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
    return cleaned.strip(" -–—\t\r\n")


def slugify(text: str) -> str:
    s = clean_no_cissp(text).lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def find_source_file(candidates: list[Path]) -> Path | None:
    for p in candidates:
        if p.exists() and p.is_file():
            return p
    return None


def extract_aliases_from_term(term: str) -> list[str]:
    """Extracts acronym/expansion variants like 'Abstract Syntax Notation One (ASN.1)'."""
    found: list[str] = []
    cleaned_term = clean_no_cissp(term)
    if not cleaned_term:
        return found

    # Pattern 1: Full Name (ACR)
    m1 = re.match(r"^(.+?)\s*\(([A-Za-z0-9.\-/_+]{1,20})\)\s*$", cleaned_term)
    if m1:
        base, acr = m1.group(1).strip(), m1.group(2).strip()
        if base and base.lower() != cleaned_term.lower():
            found.append(base)
        if acr and acr.lower() != cleaned_term.lower():
            found.append(acr)

    # Pattern 2: (ACR) Full Name
    m2 = re.match(r"^\(([A-Za-z0-9.\-/_+]{1,20})\)\s*(.+)$", cleaned_term)
    if m2:
        acr, base = m2.group(1).strip(), m2.group(2).strip()
        if base and base.lower() != cleaned_term.lower():
            found.append(base)
        if acr and acr.lower() != cleaned_term.lower():
            found.append(acr)

    return found


def is_rfc_header_or_footer(line: str) -> bool:
    """Filters out RFC 4949 running headers, page numbers, and form feeds."""
    s = line.strip()
    if not s or s == "\x0c":
        return True
    if re.match(r"^RFC\s+494[89]\b", s, flags=re.IGNORECASE):
        return True
    if re.match(r"^Shirey\s+Informational\s+\[Page\s+\d+\]$", s):
        return True
    if re.match(r"^4\.\s+Definitions\s*$", s):
        return True
    return False


def parse_rfc_text_block(block_text: str, default_term: str) -> tuple[str, list[str], str]:
    """Parses an RFC 4949 entry body into (clean_definition, related_hints, flag_note)."""
    lines: list[str] = []
    for raw_line in block_text.splitlines():
        if is_rfc_header_or_footer(raw_line):
            continue
        lines.append(raw_line.strip())

    joined = re.sub(r"\s+", " ", " ".join(lines)).strip()
    if not joined:
        return "", [], ""

    flag_note = ""
    flag_match = re.match(r"^\(([NODI])\)\s*(.*)$", joined)
    if flag_match:
        code = flag_match.group(1).upper()
        flag_note = RFC_FLAG_MAP.get(code, code)
        joined = flag_match.group(2).strip()

    related_hints: list[str] = []
    for ref_match in re.finditer(r"\b(?:See|Compare):\s*([^.;\n]+)", joined, flags=re.IGNORECASE):
        raw_refs = ref_match.group(1)
        for part in re.split(r",|\band\b|\bor\b", raw_refs):
            item = clean_no_cissp(part.strip().strip('"').strip("'"))
            if item and len(item) >= 2 and item.lower() != default_term.lower():
                related_hints.append(item)

    return clean_no_cissp(joined), related_hints, flag_note


def load_rfc4949() -> dict[str, list[dict]]:
    """Loads RFC 4949 (or rfc4948.txt) definitions keyed by normalized term."""
    rfc_path = find_source_file(
        [
            RAW_DIR / "rfc4949.txt",
            RAW_DIR / "rfc4948.txt",
            RAW_DIR / "RFC4949.txt",
            RAW_DIR / "RFC4948.txt",
            SCRIPT_DIR / "rfc4949.txt",
            SCRIPT_DIR / "rfc4948.txt",
        ]
    )
    by_key: dict[str, list[dict]] = {}
    if not rfc_path:
        print("Info: RFC 4949/4948 text file not found in scripts/raw_sources/ (skipping).")
        return by_key

    raw_text = rfc_path.read_text(encoding="utf-8-sig", errors="replace")
    # Isolate Section 4 (Definitions) if present
    sec4 = re.search(r"(?m)^4\.\s+Definitions\s*$", raw_text)
    body_slice = raw_text[sec4.end() :] if sec4 else raw_text

    # RFC 4949 entries begin with '$ ' at column 0 (or indented by spaces)
    matches = list(re.finditer(r"(?m)^[ \t]*\$\s+(.+)$", body_slice))
    total_defs = 0

    for idx, m in enumerate(matches):
        raw_term = m.group(1).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body_slice)
        block = body_slice[start:end]

        term = clean_no_cissp(raw_term)
        if not term:
            continue

        definition, rel_hints, flag_note = parse_rfc_text_block(block, term)
        if not definition:
            continue

        rfc_num = "4948" if "4948" in rfc_path.name.lower() else "4949"
        ref_label = f"IETF RFC {rfc_num}" + (f" ({flag_note})" if flag_note else "")
        entry = {
            "source_name": f"IETF RFC {rfc_num}",
            "term": term,
            "acronym": "",
            "definition": definition,
            "related_terms": rel_hints,
            "synonyms": [],
            "from_ref": f"RFC {rfc_num}",
            "ref": ref_label,
            "url": f"https://datatracker.ietf.org/doc/html/rfc{rfc_num}",
        }

        keys = {term.lower()}
        for alias in extract_aliases_from_term(term):
            keys.add(alias.lower())

        for k in keys:
            if k:
                by_key.setdefault(k, []).append(entry)
        total_defs += 1

    print(f"Loaded {rfc_path.name}: {total_defs} definitions")
    return by_key


def load_cisa_csv() -> dict[str, list[dict]]:
    """Loads CISA glossary CSV rows keyed by normalized term/acronym."""
    csv_path = find_source_file(
        [
            RAW_DIR / "cisa_glossary.csv",
            RAW_DIR / "cisa.csv",
            SCRIPT_DIR / "cisa_glossary.csv",
            SCRIPT_DIR / "cisa.csv",
        ]
    )
    by_key: dict[str, list[dict]] = {}
    if not csv_path:
        print("Warning: CISA CSV not found in scripts/raw_sources/ or scripts/.")
        return by_key

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_term = (row.get("Term") or "").strip()
            term = clean_no_cissp(raw_term)
            if not term:
                continue

            acronym = clean_no_cissp((row.get("Acronym Expansion") or "").strip())
            defn = clean_no_cissp((row.get("Definition") or "").strip())
            ext_defn = clean_no_cissp((row.get("Extended Definition") or "").strip())
            related = clean_no_cissp((row.get("Related Term(s)") or "").strip())
            synonyms = clean_no_cissp((row.get("Synonym(s)") or "").strip())
            from_src = clean_no_cissp((row.get("From") or "").strip())

            combined_def = defn
            if ext_defn and ext_defn.lower() != defn.lower():
                combined_def = f"{defn} {ext_defn}".strip()

            entry = {
                "source_name": "CISA",
                "term": term,
                "acronym": acronym,
                "definition": combined_def,
                "related_terms": [x.strip() for x in re.split(r"[;,]", related) if x.strip()],
                "synonyms": [x.strip() for x in re.split(r"[;,]", synonyms) if x.strip()],
                "from_ref": from_src,
                "ref": f"CISA Glossary{f' ({from_src})' if from_src else ''}",
                "url": "https://www.cisa.gov/",
            }

            keys = {term.lower()}
            if acronym:
                keys.add(acronym.lower())
            for alias in extract_aliases_from_term(term):
                keys.add(alias.lower())

            for k in keys:
                if k:
                    by_key.setdefault(k, []).append(entry)

    print(f"Loaded CISA CSV from {csv_path.name}: {sum(len(v) for v in by_key.values())} entries")
    return by_key


def load_nist_json() -> dict[str, list[dict]]:
    """Loads NIST CSRC glossary JSON ('parentTerms') keyed by normalized term."""
    json_path = find_source_file(
        [
            RAW_DIR / "nist_glossary.json",
            RAW_DIR / "nist.json",
            RAW_DIR / "glossary.json",
            SCRIPT_DIR / "nist_glossary.json",
            SCRIPT_DIR / "nist.json",
        ]
    )
    by_key: dict[str, list[dict]] = {}
    if not json_path:
        print("Warning: NIST JSON not found in scripts/raw_sources/ or scripts/.")
        return by_key

    data = json.loads(json_path.read_text(encoding="utf-8-sig"))
    parent_terms = data.get("parentTerms", []) if isinstance(data, dict) else []

    for item in parent_terms:
        raw_term = (item.get("term") or "").strip()
        term = clean_no_cissp(raw_term)
        if not term:
            continue

        term_link = (item.get("link") or "https://csrc.nist.gov/glossary").strip()
        definitions = item.get("definitions") or []

        for d in definitions:
            def_text = clean_no_cissp((d.get("text") or "").strip())
            if not def_text:
                continue

            pub_refs = []
            for src in d.get("sources") or []:
                s_txt = clean_no_cissp((src.get("text") or "").strip())
                if s_txt:
                    pub_refs.append(s_txt)

            ref_label = "NIST CSRC" + (f" ({', '.join(pub_refs)})" if pub_refs else "")
            entry = {
                "source_name": "NIST CSRC",
                "term": term,
                "acronym": "",
                "definition": def_text,
                "related_terms": [],
                "synonyms": [],
                "from_ref": ", ".join(pub_refs),
                "ref": ref_label,
                "url": term_link,
            }

            keys = {term.lower()}
            for alias in extract_aliases_from_term(term):
                keys.add(alias.lower())

            for k in keys:
                if k:
                    by_key.setdefault(k, []).append(entry)

    print(f"Loaded NIST JSON from {json_path.name}: {sum(len(v) for v in by_key.values())} definitions")
    return by_key


def _format_clause(defn: str) -> str:
    s = defn.strip().rstrip(".")
    if not s:
        return ""
    return s[0].lower() + s[1:] if len(s) > 1 else s.lower()


def build_summary(
    term: str,
    cisa_matches: list[dict],
    nist_matches: list[dict],
    rfc_matches: list[dict],
) -> str:
    """Synthesizes a concise summary from matched CISA, NIST, and RFC definitions."""
    clauses: list[str] = []

    if cisa_matches and cisa_matches[0]["definition"]:
        c_clause = _format_clause(cisa_matches[0]["definition"])
        if c_clause:
            clauses.append(f"Per CISA, {c_clause}.")

    if nist_matches and nist_matches[0]["definition"]:
        n_clause = _format_clause(nist_matches[0]["definition"])
        n_ref = nist_matches[0]["ref"]
        if n_clause:
            clauses.append(f"Per {n_ref}, {n_clause}.")

    if rfc_matches and rfc_matches[0]["definition"]:
        r_clause = _format_clause(rfc_matches[0]["definition"])
        r_ref = rfc_matches[0]["ref"]
        if r_clause:
            clauses.append(f"Per {r_ref}, {r_clause}.")

    if not clauses:
        return f"Reference entry for {term}."

    return clean_no_cissp(" ".join(clauses))


def _add_unique(target_list: list[str], candidate: str, canonical_term: str) -> None:
    c = clean_no_cissp(candidate)
    if not c:
        return
    if c.lower() == canonical_term.lower():
        return
    if not any(existing.lower() == c.lower() for existing in target_list):
        target_list.append(c)


def build_entries(
    cisa_map: dict[str, list[dict]],
    nist_map: dict[str, list[dict]],
    rfc_map: dict[str, list[dict]],
) -> dict[str, dict]:
    """Builds deduplicated term records from CISA CSV, NIST JSON, and RFC text."""
    all_keys = sorted(set(cisa_map.keys()) | set(nist_map.keys()) | set(rfc_map.keys()))
    entries: dict[str, dict] = {}

    for key in all_keys:
        cisa_hits = cisa_map.get(key, [])
        nist_hits = nist_map.get(key, [])
        rfc_hits = rfc_map.get(key, [])

        canonical_term = ""
        for pool in (cisa_hits, nist_hits, rfc_hits):
            if pool and pool[0]["term"]:
                canonical_term = clean_no_cissp(pool[0]["term"])
                if canonical_term:
                    break
        if not canonical_term:
            continue

        slug = slugify(canonical_term)
        if not slug:
            continue

        aliases: list[str] = []
        related_terms: list[str] = []
        sources: list[dict] = []

        for alias in extract_aliases_from_term(canonical_term):
            _add_unique(aliases, alias, canonical_term)

        for pool in (cisa_hits, nist_hits, rfc_hits):
            for h in pool:
                _add_unique(aliases, h.get("term", ""), canonical_term)
                _add_unique(aliases, h.get("acronym", ""), canonical_term)
                for a in extract_aliases_from_term(h.get("term", "")):
                    _add_unique(aliases, a, canonical_term)
                for syn in h.get("synonyms", []):
                    _add_unique(aliases, syn, canonical_term)
                for rel in h.get("related_terms", []):
                    _add_unique(related_terms, rel, canonical_term)

                sources.append(
                    {
                        "name": h["source_name"],
                        "ref": h["ref"],
                        "url": h["url"],
                        "excerpt": clean_no_cissp(h["definition"]),
                    }
                )

        summary = build_summary(canonical_term, cisa_hits, nist_hits, rfc_hits)

        needs_review = False
        review_reasons: list[str] = []
        if not sources:
            needs_review = True
            review_reasons.append("missing_source")
        elif len(cisa_hits) > 1 or len(nist_hits) > 1 or len(rfc_hits) > 1:
            needs_review = True
            review_reasons.append("multiple_source_definitions")

        if slug not in entries:
            entries[slug] = {
                "term": canonical_term,
                "slug": slug,
                "summary": summary,
                "aliases": aliases,
                "related_terms": related_terms,
                "sources": sources,
                "needs_review": needs_review,
                "review_reasons": review_reasons,
            }
        else:
            existing = entries[slug]
            for a in aliases:
                _add_unique(existing["aliases"], a, existing["term"])
            for r in related_terms:
                _add_unique(existing["related_terms"], r, existing["term"])
            existing["sources"].extend(sources)

    return entries


def populate_related_terms(entries: dict[str, dict], max_related: int = 8) -> None:
    """Resolves explicit related terms to slugs and links referenced dictionary terms."""
    name_to_slug: dict[str, str] = {}
    for slug, rec in entries.items():
        name_to_slug[rec["term"].lower()] = slug
        for alias in rec["aliases"]:
            if len(alias) >= 4:
                name_to_slug.setdefault(alias.lower(), slug)

    candidate_names = sorted(
        [k for k in name_to_slug.keys() if len(k) >= 5],
        key=len,
        reverse=True,
    )
    rel_regex = (
        re.compile(rf"(?<!\w)({'|'.join(re.escape(n) for n in candidate_names)})(?!\w)", re.IGNORECASE)
        if candidate_names
        else None
    )

    for slug, rec in entries.items():
        resolved_slugs: list[str] = []

        # 1. Resolve explicit related terms / cross-references first
        for raw_rel in rec["related_terms"]:
            target_slug = name_to_slug.get(raw_rel.lower()) or slugify(raw_rel)
            if target_slug in entries and target_slug != slug and target_slug not in resolved_slugs:
                resolved_slugs.append(target_slug)

        # 2. Match known terms mentioned inside summary or source definitions
        if rel_regex:
            combined_text = rec["summary"] + " " + " ".join(s["excerpt"] for s in rec["sources"])
            for m in rel_regex.finditer(combined_text):
                target_slug = name_to_slug.get(m.group(1).lower())
                if target_slug and target_slug != slug and target_slug not in resolved_slugs:
                    resolved_slugs.append(target_slug)
                if len(resolved_slugs) >= max_related:
                    break

        rec["related_terms"] = resolved_slugs


def is_manually_locked(md_path: Path) -> bool:
    """Checks YAML frontmatter for manual_locked: true or review_status: verified."""
    if not md_path.exists():
        return False
    content = md_path.read_text(encoding="utf-8", errors="replace")
    fm_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
    if not fm_match:
        return False
    try:
        data = yaml.safe_load(fm_match.group(1)) or {}
    except yaml.YAMLError:
        return False
    if bool(data.get("manual_locked", False)):
        return True
    if str(data.get("review_status", "")).strip().lower() == "verified":
        return True
    return False


def write_term_markdown(entries: dict[str, dict], overwrite: bool = True) -> tuple[int, int, int]:
    """Writes terms/<slug>.md while protecting files marked manual_locked: true or verified."""
    TERMS_DIR.mkdir(parents=True, exist_ok=True)
    created = 0
    skipped = 0
    locked_preserved = 0

    for slug, rec in sorted(entries.items()):
        md_path = TERMS_DIR / f"{slug}.md"
        if md_path.exists():
            if is_manually_locked(md_path):
                locked_preserved += 1
                continue
            if not overwrite:
                skipped += 1
                continue

        status = "needs_review" if rec["needs_review"] else "sourced_draft"
        frontmatter = {
            "term": rec["term"],
            "slug": rec["slug"],
            "manual_locked": False,
            "summary": rec["summary"],
            "aliases": rec["aliases"],
            "related_terms": rec["related_terms"],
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

        source_blocks = []
        for s in rec["sources"]:
            link_line = f"\n> Link: {s['url']}" if s["url"] else ""
            source_blocks.append(
                f"### {s['name']} — {s['ref']}\n"
                f"> \"{s['excerpt']}\"{link_line}"
            )

        related_section = ""
        if rec["related_terms"]:
            rel_links = "\n".join(f"- [{r}]({r}.md)" for r in rec["related_terms"])
            related_section = f"\n\n## Related Terms\n{rel_links}"

        body = (
            "## Summary\n"
            f"{rec['summary']}\n\n"
            "## Authoritative Sources\n"
            + ("\n\n".join(source_blocks) if source_blocks else "No source definitions available.")
            + related_section
        )

        yaml_str = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip()
        md_path.write_text(f"---\n{yaml_str}\n---\n\n{body}\n", encoding="utf-8")
        created += 1

    return created, skipped, locked_preserved


def write_review_queue_and_wp_export(entries: dict[str, dict]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue_rows = []
    wp_items = []

    for slug, rec in sorted(entries.items()):
        sources_summary = "; ".join(f"{s['name']} [{s['ref']}]" for s in rec["sources"])
        payload_str = json.dumps(
            {
                "term": rec["term"],
                "summary": rec["summary"],
                "aliases": rec["aliases"],
                "related_terms": rec["related_terms"],
                "sources": sources_summary,
            },
            ensure_ascii=False,
        )
        content_hash = hashlib.sha256(payload_str.encode("utf-8")).hexdigest()[:16]

        wp_items.append(
            {
                "slug": slug,
                "term": rec["term"],
                "summary": rec["summary"],
                "aliases": rec["aliases"],
                "related_terms": rec["related_terms"],
                "sources": sources_summary,
                "review_status": "needs_review" if rec["needs_review"] else "sourced_draft",
                "content_hash": content_hash,
            }
        )

        if rec["needs_review"]:
            queue_rows.append(
                {
                    "slug": slug,
                    "term": rec["term"],
                    "reasons": ", ".join(rec["review_reasons"]),
                    "sources": sources_summary,
                    "file": f"terms/{slug}.md",
                }
            )

    with (OUT_DIR / "review_queue.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["slug", "term", "reasons", "sources", "file"])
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
    parser = argparse.ArgumentParser(description="Rebuild dictionary terms from CISA, NIST, and RFC sources.")
    parser.add_argument(
        "--no-overwrite",
        action="store_true",
        help="Do not overwrite existing unlocked files in terms/.",
    )
    parser.add_argument(
        "--apply-links",
        action="store_true",
        help="Write Markdown links into notes (default is dry-run).",
    )
    args = parser.parse_args()

    cisa_map = load_cisa_csv()
    nist_map = load_nist_json()
    rfc_map = load_rfc4949()

    entries = build_entries(cisa_map, nist_map, rfc_map)
    populate_related_terms(entries)

    created, skipped, locked_preserved = write_term_markdown(entries, overwrite=not args.no_overwrite)
    write_review_queue_and_wp_export(entries)
    changed_notes = link_terms_in_notes(entries, apply_changes=args.apply_links)

    print(f"Total dictionary entries built: {len(entries)}")
    print(
        f"Term Markdown files written: {created} "
        f"(locked preserved: {locked_preserved}, skipped: {skipped})"
    )
    print(f"Review queue: {OUT_DIR / 'review_queue.csv'}")
    print(f"WordPress payload: {OUT_DIR / 'dictionary_wp.json'}")
    mode_label = "applied" if args.apply_links else "dry-run"
    print(f"Notes linked ({mode_label}): {changed_notes}")


if __name__ == "__main__":
    main()