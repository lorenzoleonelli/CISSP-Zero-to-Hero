import argparse
from datetime import datetime
import hashlib
import json
import os
from os.path import relpath
from pathlib import Path
import re
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_DIR = Path(__file__).resolve().parent
TERMS_DIR = REPO_ROOT / "terms"
BACKUP_ROOT = SCRIPT_DIR / "output" / "backups"

NOTES_DIRS = sorted(
    [p for p in REPO_ROOT.iterdir() if p.is_dir() and p.name.upper().startswith("DOMAIN")]
) + [
    p
    for p in [
        REPO_ROOT / "README.md",
        REPO_ROOT / "SUMMARY.md",
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "SUPPORT.md",
    ]
    if p.exists()
]

# Skip fenced/inline code, existing Markdown/wiki links, and ATX headings
PROTECTED_REGEX = re.compile(
    r"(```[\s\S]*?```|`[^`\n]+`|\[[^\]]*\]\([^\)]*\)|\[\[[^\]]*\]\]|^#.*$)",
    re.MULTILINE,
)

# Common single words that make inline prose dense in Obsidian and GitHub
NOISE_SINGLE_WORDS = {
    "access",
    "account",
    "action",
    "activity",
    "address",
    "agent",
    "analysis",
    "application",
    "architecture",
    "asset",
    "attack",
    "audit",
    "authentication",
    "authorization",
    "availability",
    "backup",
    "baseline",
    "boundary",
    "certificate",
    "channel",
    "client",
    "compliance",
    "component",
    "confidentiality",
    "configuration",
    "consent",
    "control",
    "credentials",
    "data",
    "detection",
    "device",
    "domain",
    "encryption",
    "endpoint",
    "entity",
    "environment",
    "error",
    "event",
    "evidence",
    "exposure",
    "feature",
    "firewall",
    "governance",
    "hash",
    "identity",
    "incident",
    "information",
    "integrity",
    "interface",
    "key",
    "label",
    "level",
    "license",
    "lifecycle",
    "log",
    "logging",
    "management",
    "mechanism",
    "method",
    "model",
    "monitoring",
    "network",
    "node",
    "object",
    "operation",
    "organization",
    "owner",
    "password",
    "patch",
    "permission",
    "policy",
    "privilege",
    "procedure",
    "process",
    "protocol",
    "record",
    "recovery",
    "request",
    "resource",
    "response",
    "review",
    "risk",
    "role",
    "rule",
    "scope",
    "secret",
    "security",
    "server",
    "service",
    "session",
    "signature",
    "standard",
    "state",
    "subject",
    "system",
    "target",
    "threat",
    "token",
    "traffic",
    "trust",
    "user",
    "validation",
    "value",
    "vendor",
    "verification",
    "vulnerability",
}


def _win_long_path(path: Path) -> str:
    resolved = str(path.resolve())
    if os.name == "nt" and not resolved.startswith("\\\\?\\"):
        return "\\\\?\\" + resolved
    return resolved


def load_term_lookup(
    min_length: int = 6,
    multi_word_only: bool = True,
    skip_unreviewed: bool = True,
) -> list[tuple[str, str]]:
    """Reads terms/*.md frontmatter and builds (term_or_alias, 'terms/<slug>.md') pairs."""
    pairs: list[tuple[str, str]] = []
    seen_pairs: set[tuple[str, str]] = set()
    if not TERMS_DIR.exists():
        return pairs

    for md_path in sorted(TERMS_DIR.glob("*.md")):
        content = md_path.read_text(encoding="utf-8", errors="replace")
        fm_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
        if not fm_match:
            continue
        try:
            fm = yaml.safe_load(fm_match.group(1)) or {}
        except yaml.YAMLError:
            continue

        if skip_unreviewed and str(fm.get("review_status", "")).strip().lower() == "needs_review":
            continue

        slug = str(fm.get("slug") or md_path.stem).strip()
        rel_target = f"terms/{slug}.md"
        term = str(fm.get("term") or "").strip()

        candidates: list[str] = []
        if term:
            candidates.append(term)
        for alias in fm.get("aliases") or []:
            if isinstance(alias, str) and alias.strip():
                candidates.append(alias.strip())

        for label in candidates:
            s = label.strip()
            if len(s) < min_length:
                continue
            if multi_word_only and len(s.split()) < 2:
                continue
            if len(s.split()) == 1 and s.lower() in NOISE_SINGLE_WORDS:
                continue
            key = (s.lower(), rel_target)
            if key not in seen_pairs:
                seen_pairs.add(key)
                pairs.append((s, rel_target))

    # Match longer phrases first so multi-word terms win over substrings
    pairs.sort(key=lambda item: len(item[0]), reverse=True)
    return pairs


def collect_notes(only_file: str | None = None) -> list[Path]:
    """Collects target Markdown notes outside terms/, scripts/, .git/, and .obsidian/."""
    if only_file:
        target = (REPO_ROOT / only_file).resolve()
        if not target.exists():
            raise FileNotFoundError(f"Target file not found: {target}")
        return [target]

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


def create_backup(files_and_originals: list[tuple[Path, str]]) -> Path:
    """Saves exact pre-edit contents under scripts/output/backups/<timestamp>/."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    snap_dir = BACKUP_ROOT / stamp
    blobs_dir = snap_dir / "blobs"
    blobs_dir.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, str]] = []

    for file_path, original_text in files_and_originals:
        rel_str = str(file_path.relative_to(REPO_ROOT)).replace("\\", "/")
        digest = hashlib.sha1(rel_str.encode("utf-8")).hexdigest()[:16]
        blob_rel = f"blobs/{digest}.md"
        backup_file = snap_dir / blob_rel

        with open(_win_long_path(backup_file), "w", encoding="utf-8") as out_f:
            out_f.write(original_text)

        manifest.append({"rel_path": rel_str, "backup_rel": blob_rel})

    manifest_path = snap_dir / "manifest.json"
    with open(_win_long_path(manifest_path), "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2)
    return snap_dir


def rollback_backup(timestamp: str) -> int:
    """Restores all files from a given backup snapshot timestamp."""
    snap_dir = BACKUP_ROOT / timestamp
    manifest_path = snap_dir / "manifest.json"
    if not manifest_path.exists():
        available = [p.name for p in BACKUP_ROOT.iterdir() if p.is_dir()] if BACKUP_ROOT.exists() else []
        raise FileNotFoundError(f"Backup '{timestamp}' not found. Available: {available}")

    with open(_win_long_path(manifest_path), "r", encoding="utf-8") as mf:
        manifest = json.load(mf)

    restored = 0
    for item in manifest:
        src = snap_dir / item["backup_rel"]
        dst = REPO_ROOT / item["rel_path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        with open(_win_long_path(src), "r", encoding="utf-8") as sf, open(
            _win_long_path(dst), "w", encoding="utf-8"
        ) as df:
            df.write(sf.read())
        restored += 1
    return restored


def link_file(content: str, md_file: Path, lookup: list[tuple[str, str]]) -> tuple[str, int]:
    """Links every matching term once per note outside protected Markdown constructs."""
    if not lookup:
        return content, 0

    escaped = "|".join(re.escape(name) for name, _ in lookup)
    term_regex = re.compile(rf"(?<!\w)({escaped})(?!\w)", re.IGNORECASE)
    target_by_lower = {name.lower(): target for name, target in lookup}

    linked_targets: set[str] = set()
    link_count = 0

    def replace_segment(segment: str) -> str:
        nonlocal link_count

        def sub_match(m: re.Match) -> str:
            nonlocal link_count
            matched_text = m.group(1)
            target = target_by_lower.get(matched_text.lower())
            if not target or target in linked_targets:
                return matched_text
            linked_targets.add(target)
            link_count += 1
            href = relpath(REPO_ROOT / target, start=md_file.parent).replace("\\", "/")
            return f"[{matched_text}]({href})"

        return term_regex.sub(sub_match, segment)

    parts: list[str] = []
    last_idx = 0
    for pm in PROTECTED_REGEX.finditer(content):
        parts.append(replace_segment(content[last_idx : pm.start()]))
        parts.append(pm.group(0))
        last_idx = pm.end()
    parts.append(replace_segment(content[last_idx:]))
    return "".join(parts), link_count


def main() -> None:
    parser = argparse.ArgumentParser(description="KB term linker with backup & rollback.")
    parser.add_argument("--apply", action="store_true", help="Write changes (default is dry-run).")
    parser.add_argument("--only-file", type=str, default=None, help="Test on one relative .md path.")
    parser.add_argument("--min-len", type=int, default=6, help="Minimum term/alias length (default: 6).")
    parser.add_argument("--allow-singles", action="store_true", help="Also allow single-word terms.")
    parser.add_argument("--include-unreviewed", action="store_true", help="Include needs_review terms.")
    parser.add_argument("--rollback", type=str, default=None, help="Restore from backup timestamp.")
    args = parser.parse_args()

    if args.rollback:
        restored = rollback_backup(args.rollback)
        print(f"Rolled back {restored} file(s) from backup '{args.rollback}'.")
        return

    lookup = load_term_lookup(
        min_length=args.min_len,
        multi_word_only=not args.allow_singles,
        skip_unreviewed=not args.include_unreviewed,
    )
    notes = collect_notes(only_file=args.only_file)

    changed: list[tuple[Path, str, str, int]] = []
    total_links = 0

    for md_file in notes:
        original = md_file.read_text(encoding="utf-8", errors="replace")
        updated, count = link_file(original, md_file, lookup)
        if updated != original:
            changed.append((md_file, original, updated, count))
            total_links += count

    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"[{mode}] Candidate terms loaded: {len(lookup)} | Files scanned: {len(notes)}")
    print(f"[{mode}] Files with new links: {len(changed)} | Total links added: {total_links}")

    for md_file, _, _, count in changed[:20]:
        print(f"  - {md_file.relative_to(REPO_ROOT)} (+{count} links)")
    if len(changed) > 20:
        print(f"  ... and {len(changed) - 20} more file(s)")

    if args.apply and changed:
        snap_dir = create_backup([(f, orig) for f, orig, _, _ in changed])
        for md_file, _, updated, _ in changed:
            with open(_win_long_path(md_file), "w", encoding="utf-8") as out_note:
                out_note.write(updated)
        print(f"Backup saved to: {snap_dir}")
        print(f"To roll back anytime: python scripts/link_kb_terms.py --rollback {snap_dir.name}")


if __name__ == "__main__":
    main()