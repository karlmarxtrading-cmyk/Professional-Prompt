"""Cross-check GEN notes against the archived member ledger, disk and bilingual module anchors.

Run with python -B test_review.py PATH_TO_RAW PATH_TO_EXTRACTED_SITE_BUNDLE.
Never runs code from the reviewed archive. Only non-source metadata is written.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import csv
import json
import re
import sys


HERE = Path(__file__).resolve().parent


def require(ok, *why):
    if not ok:
        raise ValueError(why)


def csv_records(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha(data):
    return sha256(data).hexdigest()


class FragmentInventory(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids[value] += 1


def main(raw, package):
    source = (raw / "GEN").resolve()
    baseline = package / "evidence/revision"
    public = package / "website"
    fiches = csv_records(HERE / "review.csv")
    lessons = read_json(HERE / "lessons.json")
    modules = read_json(public / "data/pro/modules.json")
    pins = (HERE / "pin.txt").read_text(encoding="utf-8-sig").splitlines()
    backlog = [r for r in csv_records(baseline / "member-remaining.csv") if r["corpus"] == "GEN"]
    members = [r for r in csv_records(baseline / "members.csv") if r["corpus"] == "GEN"]
    review = {r["path"]: r for r in fiches}
    expected = {r["path"]: r["sha256"] for r in backlog}
    all_digests = {r["path"]: r["sha256"] for r in members}
    require(len(review) == len(fiches) == len(backlog) == len(expected) == len(pins) == 640, "cardinality")
    require(len(all_digests) == len(members) == 1410, "GEN member inventory")
    require({p["path"]: p["sha256"] for p in fiches} == expected, "baseline queue mismatch")
    require(pins == [r["sha256"] + "  " + r["path"] for r in fiches], "pin mismatch")
    require(list(review) == sorted(review), "pin order")
    require({r["path"]: r["sha256"] for r in members if r["status"] == "OPEN"} == expected, "open baseline")
    require(len({r["archive_sha256"] for r in members}) == 1, "mixed archives")
    require(len({r["reason"] for r in fiches}) == len({r["verification"] for r in fiches}) == 640, "duplicate disposition")
    require(all(r["decision"] in {"technical","existing","integrated","irrelevant","restricted","duplicate"} for r in fiches), "open or invalid")
    require(all(all(v and v.strip() for v in r.values()) for r in fiches), "blank field")
    require(all(r["target"] in modules for r in fiches), "bad module")
    targets = sorted({r["target"] for r in fiches})
    for language in ("id", "en"):
        parser = FragmentInventory()
        page = public / ("en" if language == "en" else "") / "methods/index.html"
        parser.feed(page.read_text(encoding="utf-8-sig"))
        parser.close()
        for code in targets:
            require(parser.ids[code] == 1 and modules[code]["goal"][language].strip(), language, code)

    by_file = defaultdict(list)
    for item in lessons:
        require(item["target"] in modules and item["refs"], item["target"])
        for key in ("id", "en"):
            require(len(item[key]) == 3 and all(s.strip() for s in item[key]), item["target"], key)
        require(item["id"] != item["en"], item["target"], "language")
        require(any(review[r]["target"] == item["target"] for r in item["refs"]), "missing primary source", item["target"])
        for reference in item["refs"]:
            require(reference in review, "unknown source", reference)
            by_file[reference].append(item["target"])
    require(set(by_file) == {r["path"] for r in fiches if r["decision"] == "integrated"}, "exercise references")
    for name, targets_here in by_file.items():
        require(review[name]["target"] in targets_here, "primary not in exercise crosswalk", name)
        require(len(targets_here) == len(set(targets_here)), "repeat within same exercise", name)

    path_to_file = {}
    for name, digest in all_digests.items():
        path = (source / name).resolve()
        require(path.is_relative_to(source) and path.is_file(), "missing file", name)
        require(sha(path.read_bytes()) == digest, "member digest", name)
        path_to_file[name] = path

    index = {}
    for x in csv_records(HERE / "anchors.csv"):
        k = x["path"], int(x["start"]), int(x["end"])
        require(k not in index, "duplicate span", k)
        index[k] = x
    span_count = len(index)
    for sequence, row in enumerate(fiches):
        n = row["path"]
        lines = path_to_file[n].read_bytes().decode("utf-8-sig").splitlines()
        for citation in row["locator"].split(", "):
            match = re.fullmatch(r"L([0-9]+)(?:-([0-9]+))?", citation)
            require(match, "bad citation", n)
            low, high = int(match[1]), int(match[2] or match[1])
            require(1 <= low <= high <= len(lines), n, low, high)
            evidence = index.pop((n, low, high))
            excerpt = chr(10).join(lines[low-1:high]).encode("utf-8")
            require(sha(excerpt) == evidence["span_sha256"] and excerpt.strip(), n, "excerpt")
            require(evidence["sha256"] == row["sha256"] and int(evidence["id"]) == sequence, n, "join")
            require(int(evidence["file_lines"]) == len(lines), n, "line count")
            require(evidence["lesson"] == " ".join(by_file.get(n, [])), n, "exercise")
    require(not index, "orphan span")

    # Verify aliases by comparing bytes, without converting a reviewed canonical into another alias.
    duplicates = []
    for row in members:
        original = row["alias"]
        if original not in review:
            continue
        name = row["path"]
        require(name != original and name not in review, "circular alias", name)
        require(path_to_file[original].read_bytes() == path_to_file[name].read_bytes(), "alias content", name)
        duplicates.append(dict(alias=name, reviewed_canonical=original, sha256=row["sha256"],
                               decision=review[original]["decision"], target=review[original]["target"]))
    same_hash_outside = {r["path"] for r in members if r["path"] not in review and r["sha256"] in set(expected.values())}
    require({r["alias"] for r in duplicates} == same_hash_outside, "unmatched alias")
    with (HERE / "alias-evidence.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["alias", "reviewed_canonical", "sha256", "decision", "target"])
        writer.writeheader()
        writer.writerows(sorted(duplicates, key=lambda row: row["alias"]))

    summary = dict(
        scope="Structural checks on GEN source review metadata. No product gate, browser, remote call, asset permission or model performance is certified here.",
        source_archive_sha256_from_revision=members[0]["archive_sha256"],
        checked_extracted_source_sha256=len(members),
        backlog_exactly_matched=len(backlog), decisions=dict(Counter(r["decision"] for r in fiches)),
        checked_spans=span_count, checked_target_codes_each_language=targets,
        alias_pairs_checked_by_bytes=len(duplicates), distinct_canonicals_with_aliases=len({d["reviewed_canonical"] for d in duplicates}),
        bilingual_exercises=len(lessons), distinct_source_files=len(by_file),
        exercise_source_pairs=sum(len(v) for v in by_file.values()),
        generated_tables_sha256={n: sha((HERE / n).read_bytes()) for n in ("anchors.csv","review.csv","alias-evidence.csv","lessons.json")},
    )
    (HERE / "review-qa.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
