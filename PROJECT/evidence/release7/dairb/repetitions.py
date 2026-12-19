"""Audit the secondary occurrences of the reviewed source identities.

The primary review has one row per unique normalized source line. This report
covers each repeated position without counting it as a new knowledge unit.
"""
import argparse
import collections
import csv
import re
from pathlib import Path

from align import check, read_queue, sha, write_table


EXPECTED_LINKS = "2994652938b2d9cb5111ba83d886798d01ee5998c6c3f26a3bc266594016891e"
WORK_NOTICES = {68, 81, 86, 94, 102, 123, 147, 185}
GPT_HEADINGS = {345, 364, 431, 448, 464, 483, 501, 519, 555}
PAPER_LINES = {
    "infinite-primes": 71, "interdisciplinary": 71, "rhymes": 70,
    "alphabet-person": 83, "composite-functions": 69, "closed-domain": 80,
    "open-domain": 78, "physical-reasoning": 70, "identify-hallucination": 88,
}
CHARTS = {
    25: (27, "workflow"), 40: (49, "paradigms"), 109: (121, "taxonomy"),
    125: (138, "augmentation"), 131: (145, "optimization"),
    136: (150, "comparison with tuning"), 147: (162, "metrics"),
}


def read_lines(root, file):
    path = (root / file).resolve()
    check(path.is_relative_to(root), f"Outside DAIR {file}")
    return path.read_text(encoding="utf-8-sig").splitlines()


def collect(rows, ledger):
    where = {r["digest"]: i for i, r in enumerate(rows)}
    found = collections.defaultdict(set)
    with ledger.open(encoding="utf-8-sig", newline="") as stream:
        for item in csv.DictReader(stream):
            if item["digest"] in where:
                i = where[item["digest"]]
                key = (item["file"], int(item["line"]))
                check(key not in found[i], f"Repeated position in ledger {key}")
                found[i].add(key)
    extras = []
    for i, row in enumerate(rows):
        primary = (row["file"], int(row["line"]))
        check(primary in found[i] and len(found[i]) == int(row["occurrences"]),
              f"Primary occurrence or count mismatch at {i}")
        extras.extend((i, f, n) for f, n in sorted(found[i] - {primary}))
    signature = "\n".join("\t".join((str(i), f, str(n), rows[i]["digest"]))
                          for i, f, n in extras)
    check(sha(signature) == EXPECTED_LINKS, "Repeated positions changed")
    return extras


def assess(i, topic, n, local, english):
    if i in WORK_NOTICES:
        if topic == "collection":
            return 104, "The same editorial notice appears above the table. English places it below."
        if topic == "llama":
            return 4, "The same editorial notice has a direct counterpart in this model page."
        if topic == "gpt-4":
            return None, "Localized work notice between the introduction and the main discussion. English lines 14 and 16 have no such notice."
    if i == 155:
        check(len(local) == 3 and n == 3 and len(english) > 3,
              "Translator request no longer occurs on a three-line page")
        check(all("needs a translation" not in s.lower() for s in english),
              "The English chapter also needs translation")
        return None, "Same English invitation to translate on a localized three-line page. The matching English chapter contains the material. This notice supplies no additional lesson."
    if i == 137:
        return 96, "Second label for an input example in the same conversation lesson."
    if i in (160, 175):
        return 475, "A second incomplete output is flagged. A truncated response cannot prove executable behavior."
    if i in GPT_HEADINGS:
        return 125, "Second response heading in the same structured-output discussion."
    if i == 635:
        return 94, "The same Russian lead-in introduces a separate Mixtral example requesting a structured object. Validate the schema independently."
    if i == 728:
        return 11, "The warning fragment now precedes a disclosure example. Preserve the same educational restriction and omit operational content."
    if i == 755:
        return 72, "The general code-generation citation now supports a database-query example. It gives no execution permission."
    if i == 758:
        ref = PAPER_LINES[topic]
        check("2303.12712" in english[ref-1], "Different paper identifier")
        return ref, "The paper credit recurs across different tasks. Only the attribution is duplicated. The surrounding tasks retain their own reviews."
    if i == 787:
        return 10, "This warning fragment also applies when the answer requires external knowledge. Retain the option to declare insufficient evidence."
    if i == 1169:
        ref, chart = CHARTS[n]
        check(local[n-2].split("/")[-1] == english[ref-2].split("/")[-1],
              f"Chart source differs at {n}")
        return ref, f"The same survey credit accompanies the {chart} figure. No reproduction permission inferred."
    if i == 1615:
        return 220, "The repeated Catalan label now introduces a mitigation example. Keep the label separate from excluded operational text."
    if i == 1874:
        return {54: 55, 70: 71}[n], "The Turkish response heading repeats in a different example. A heading alone supplies no test result."
    raise ValueError(f"No review of repeated position {i} {topic} {n}")


def evaluate(rows, extras, root):
    root = root.resolve()
    report = []
    for i, file, n in extras:
        row = rows[i]
        topic = file.rsplit("/", 1)[1].rsplit(".", 2)[0]
        ref = re.sub(r"\.[a-z]{2}\.mdx$", ".en.mdx", file)
        check(ref != file, f"Cannot locate comparison document for {file}")
        original = read_lines(root, row["file"])[int(row["line"]) - 1]
        local, english = read_lines(root, file), read_lines(root, ref)
        original_text = " ".join(original.split())
        check(original_text == " ".join(local[n-1].split()) and sha(original_text) == row["digest"],
              f"Text differs from primary at {file} {n}")
        en, comment = assess(i, topic, n, local, english)
        check(en is None or english[en-1].strip(), "Missing English position")
        report.append(dict(
            digest=row["digest"], position=i, file=file, line=n, decision="duplicate",
            primary_file=row["file"], primary_line=row["line"], reference=ref,
            english_line=en if en is not None else "no-equivalent",
            en_selected_sha256=sha(english[en-1]) if en is not None else "",
            context_review=comment,
        ))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queue", type=Path)
    parser.add_argument("occurrences", type=Path)
    parser.add_argument("dair", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = read_queue(args.queue)
    extras = collect(rows, args.occurrences)
    report = evaluate(rows, extras, args.dair)
    args.output.mkdir(parents=True, exist_ok=True)
    write_table(args.output / "repetitions.csv", report)
    print(len(rows), "primary positions,", len(report), "secondary positions,",
          len(rows) + len(report), "total")


if __name__ == "__main__":
    main()
