"""Rebuild the reviewed subset using only local text and pinned source documents.

The editorial decisions are explicit in alignments.txt. No repository code,
example prompt, API, or machine-translation service is invoked.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXCLUDED = frozenset({"techniques", "applications", "introduction"})
SOURCE_FIELDS = ("digest", "file", "line", "language", "topic", "reference")
EXPECTED_LEDGER = "2a4abf396b1dfc3b84327df6725f26b2e11e76bfa7e4becf278b3f462c9b75b5"
EXPECTED_CORPUS = "505b6513dbf4b14749d7b7721320d917c62bd844a14110267a869869339acb0d"
ACTIONS = {"e": "existing", "i": "irrelevant", "t": "technical", "r": "restricted"}
# Neighbouring lines for inspecting additions. These are never claimed as equivalents.
NEIGHBOURS = {
    "0-4": "1,5",
    "68,81,86,94,102,109,123,131,140,147": "10,12",
    "155": "1,7",
    "170": "13,15",
    "334,471,525,544,562": "14,16",
    "1018": "37,39,41",
    "1430": "181,183,185",
    "1688": "118,122",
    "1920,1921": "89,92",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(path):
    return path.read_text(encoding="utf-8-sig")


def write_table(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def positions(expression):
    for part in expression.split(","):
        check(re.fullmatch(r"\d+(?:-\d+)?", part), f"Bad position {part}")
        start, *end = map(int, part.split("-"))
        last = end[0] if end else start
        check(last >= start and last <= 10_000, f"Bad range {part}")
        yield from range(start, last + 1)


def read_queue(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if r["topic"].split("/")[0] not in EXCLUDED]
    rows.sort(key=lambda r: (r["topic"], r["file"], int(r["line"])))
    check(len(rows) == len({r["digest"] for r in rows}) == 1940,
          "Incomplete or duplicate source ledger")
    signed = "\n".join("\t".join(r[k] for k in SOURCE_FIELDS) for r in rows)
    check(sha(signed) == EXPECTED_LEDGER, "Source identity or position changed")
    return rows


def read_corpus(root, rows):
    root = root.resolve()
    documents = {}
    checksums = {}
    for key in sorted({r[k] for r in rows for k in ("file", "reference")}):
        path = (root / key).resolve()
        check(path.is_relative_to(root), f"Path outside source root {key}")
        data = path.read_bytes()
        documents[key] = data.decode("utf-8-sig").splitlines()
        checksums[key] = hashlib.sha256(data).hexdigest()
    signed = "\n".join(f"{k}\t{v}" for k, v in checksums.items())
    check(sha(signed) == EXPECTED_CORPUS, "A reference or localized document changed")
    return documents, checksums


@dataclass(frozen=True)
class Alignment:
    members: tuple
    reference: str
    decision: str
    target: str
    concept: str
    reason: str
    test: str


def parse_alignments(text, count):
    notes = collections.defaultdict(list)
    entries = {}
    for line, item in enumerate(text.splitlines(), 1):
        if item.startswith("#") or not item.strip():
            continue
        if item.startswith(">"):
            indices, note = item[1:].split("|")
            check(note.strip(), f"Empty note on line {line}")
            for i in positions(indices):
                notes[i].append(note)
            continue
        indices, ref, code, concept, reason, test = item.split("|")
        check(re.fullmatch(r"[eitr]\d\d", code) and 1 <= int(code[1:]) <= 40,
              f"Invalid decision or module on line {line}")
        check(all(s.strip() for s in (concept, reason, test)), f"Empty review on line {line}")
        group = tuple(positions(indices))
        entry = Alignment(group, ref, ACTIONS[code[0]], "PA" + code[1:], concept, reason, test)
        for i in group:
            check(i not in entries, f"Duplicate review for position {i}")
            entries[i] = entry
    check(set(entries) == set(range(count)), "Incomplete or extraneous decisions")
    check(set(notes) <= set(entries), "Note without a decision")
    return entries, notes


def index_lessons(text, rows, entries):
    by_digest = {r["digest"]: entries[i] for i, r in enumerate(rows)}
    index = {}
    items = json.loads(text)
    for lesson in items:
        check(lesson["refs"] and all(len(lesson[k]) == 3 and all(lesson[k])
              for k in ("id", "en")), "Incomplete bilingual scenario")
        for digest in lesson["refs"]:
            check(digest in by_digest and digest not in index, "Unknown or reused lesson reference")
            entry = by_digest[digest]
            check(entry.target == lesson["target"] and entry.decision == "existing",
                  f"Lesson conflicts with review for {digest}")
            index[digest] = lesson
    check(len(index) == 27 and len(items) == 12, "Scenario coverage changed")
    return index


def selected_hash(lines, expression):
    indices = list(positions(expression))
    check(all(0 < n <= len(lines) and lines[n - 1].strip() for n in indices),
          f"Empty or missing reference at {expression}")
    return sha("\n".join(lines[n - 1] for n in indices))


def compile_review(rows, documents, checksums, entries, notes, lessons):
    neighbours = {i: ref for group, ref in NEIGHBOURS.items() for i in positions(group)}
    check(set(neighbours) == {i for i, entry in entries.items() if entry.reference == "-"},
          "Every local addition needs a separate context record")
    reviews = []
    comparisons = []
    for i, row in enumerate(rows):
        entry = entries[i]
        digest = row["digest"]
        source = documents[row["file"]]
        number = int(row["line"])
        check(0 < number <= len(source) and sha(" ".join(source[number-1].split())) == digest,
              f"Source line mismatch at {i}")
        english = documents[row["reference"]]
        addition = i in neighbours
        ref = neighbours[i] if addition else entry.reference
        checksum = selected_hash(english, ref)
        check(all(row["reference"] == rows[n]["reference"] for n in entry.members),
              f"Comparison group spans different source documents at {i}")
        lesson = lessons.get(digest)
        label = "integrated" if lesson else entry.decision
        reason = entry.reason + (" Applied in “" + lesson["en"][0] + "”." if lesson else "")
        reviews.append(dict(
            digest=digest, file=row["file"], line=row["line"], decision=label,
            concept=entry.concept, reason=" ".join([reason] + notes[i]),
            reference=row["reference"], english_line="no-equivalent" if addition else ref,
            target=entry.target, verification=entry.test))
        comparisons.append(dict(
            position=i, digest=digest, locale=row["language"], topic=row["topic"],
            en_selected_sha256="" if addition else checksum, variant=" ".join(notes[i]),
            review_scope="Conceptual comparison. No human language certification or provider result inferred.",
            aligned_positions=" ".join(map(str, entry.members)),
            parallel_count=len(entry.members), source_file_sha256=checksums[row["file"]],
            en_file_sha256=checksums[row["reference"]],
            nearby_en_lines=ref if addition else "",
            nearby_en_sha256=checksum if addition else ""))
    return reviews, comparisons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queue", type=Path)
    parser.add_argument("dair", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = read_queue(args.queue)
    documents, checksums = read_corpus(args.dair, rows)
    entries, notes = parse_alignments(read(HERE / "alignments.txt"), len(rows))
    lessons = index_lessons(read(HERE / "lessons.json"), rows, entries)
    reviews, comparisons = compile_review(rows, documents, checksums, entries, notes, lessons)
    args.output.mkdir(parents=True, exist_ok=True)
    write_table(args.output / "review.csv", reviews)
    write_table(args.output / "comparison.csv", comparisons)
    print(len(reviews), "reviews", dict(collections.Counter(r["decision"] for r in reviews)))


if __name__ == "__main__":
    main()
