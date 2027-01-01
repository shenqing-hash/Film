#!/usr/bin/env python3
"""Split SRT files into translation batches and validate/merge translated batches."""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path

TIME_RE = re.compile(r"^(\d{2}:\d{2}:\d{2}[,.]\d{3})\s+-->\s+(\d{2}:\d{2}:\d{2}[,.]\d{3})(?:\s+.*)?$")

def parse_srt(path):
    raw = path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\s*\r?\n", raw.strip())
    cues = []
    for n, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].strip().isdigit():
            raise ValueError(f"Block {n}: invalid SRT cue.")
        if not TIME_RE.match(lines[1].strip()):
            raise ValueError(f"Block {n}: invalid timestamp.")
        cue_id = lines[0].strip()
        if int(cue_id) != len(cues) + 1:
            raise ValueError(f"Cue IDs must be sequential from 1; expected {len(cues)+1}, got {cue_id}.")
        cues.append({"id": cue_id, "timing": lines[1].strip(), "text": "\n".join(lines[2:]).strip()})
    if not cues:
        raise ValueError("No subtitle cues found.")
    return cues

def render(cues):
    return "\n\n".join(f'{c["id"]}\n{c["timing"]}\n{c["text"]}' for c in cues) + "\n"

def split_srt(args):
    cues = parse_srt(Path(args.input))
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    count = (len(cues) + args.size - 1) // args.size
    fence = chr(96) * 3
    for i in range(count):
        start, end = i * args.size, min((i + 1) * args.size, len(cues))
        target = cues[start:end]
        before = cues[max(0, start-args.context):start]
        after = cues[end:min(len(cues), end+args.context)]
        parts = [
            f"# Translation batch {i+1:03d} of {count:03d}", "",
            "Translate only TARGET CUES. CONTEXT CUES are read-only.",
            "Return only valid SRT for target cues. Preserve every cue ID and timestamp exactly.",
            "Do not add, delete, renumber, merge, or split cues.", "",
            "## Translation rules",
            "- Translate Russian into restrained, literary-faithful Chinese.",
            "- Preserve ambiguity, repetitions, pauses, tone, and concrete imagery.",
            "- Do not add philosophical explanations or embellishments absent from the Russian.",
            "- If Russian is unclear, do not guess; flag it separately and retain the source wording.", "",
            "## Read-only context before", "", fence + "srt",
            render(before).rstrip() if before else "(none)", fence, "",
            "## TARGET CUES — translate these", "", fence + "srt",
            render(target).rstrip(), fence, "",
            "## Read-only context after", "", fence + "srt",
            render(after).rstrip() if after else "(none)", fence, ""
        ]
        (out / f"batch_{i+1:03d}.md").write_text("\n".join(parts), encoding="utf-8")
    print(f"Created {count} batches from {len(cues)} cues in {out.resolve()}")

def merge_srt(args):
    source = parse_srt(Path(args.source))
    folder = Path(args.translated)
    merged, errors = [], []
    for start in range(0, len(source), args.size):
        number = start // args.size + 1
        expected = source[start:min(start+args.size, len(source))]
        path = folder / f"batch_{number:03d}.srt"
        if not path.exists():
            errors.append(f"Missing {path}")
            continue
        try:
            actual = parse_srt(path)
        except Exception as exc:
            errors.append(f"{path}: {exc}")
            continue
        if len(actual) != len(expected):
            errors.append(f"{path}: expected {len(expected)} cues, found {len(actual)}.")
            continue
        valid = True
        for src, dst in zip(expected, actual):
            if src["id"] != dst["id"]:
                errors.append(f"{path}: cue ID mismatch; expected {src['id']}, got {dst['id']}.")
                valid = False
            if src["timing"] != dst["timing"]:
                errors.append(f"{path}: cue {src['id']} timestamp changed.")
                valid = False
        if valid:
            merged.extend(actual)
    if errors:
        print("Merge stopped; fix these issues first:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        raise SystemExit(2)
    dest = Path(args.output)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render(merged), encoding="utf-8")
    print(f"Merged and validated {len(merged)} cues into {dest.resolve()}")

def main():
    parser = argparse.ArgumentParser(description="Split SRT for ChatGPT translation and merge with timestamp validation.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("split")
    p.add_argument("input")
    p.add_argument("-o", "--output", default="translation_batches")
    p.add_argument("-s", "--size", type=int, default=40)
    p.add_argument("-c", "--context", type=int, default=2)
    p.set_defaults(func=split_srt)
    p = sub.add_parser("merge")
    p.add_argument("source")
    p.add_argument("translated")
    p.add_argument("-o", "--output", default="dialogue_zh-ru_draft.srt")
    p.add_argument("-s", "--size", type=int, default=40)
    p.set_defaults(func=merge_srt)
    args = parser.parse_args()
    if args.size < 1:
        parser.error("--size must be at least 1")
    if getattr(args, "context", 0) < 0:
        parser.error("--context cannot be negative")
    args.func(args)

if __name__ == "__main__":
    main()
