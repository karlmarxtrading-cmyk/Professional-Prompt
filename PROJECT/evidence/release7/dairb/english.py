"""Verify canonical page identities, compile the editorial notes and resolve the two language routes.

Usage: english.py <topic-review.csv> <extracted DAIR directory> <website> <output directory>
The raw MDX source is read only as text. No linked document, code snippet,
service, third-party prompt, or media asset is opened or executed.
"""

import argparse
import csv
import hashlib
import re
from collections import Counter
from html import unescape
from pathlib import Path

from align import HERE, check, positions, read, selected_hash, sha, write_table


SOURCE_SET = "d560e63f0512ea5546dca2a54adb4e92b121212f281b8beba7751fc888f171dd"
VARIANT_SET = "3980fb0756e018988b57ac7197f253356fb4bb8521183d50fc3ad57d1da21b4a"
SOURCE_PREFIX = "Prompt-Engineering-Guide-main/pages/"
LANGUAGES = {"id": "", "en": "en/"}
MODULES = {f"PA{i:02}": f"academy/pa{i:02}/index.html" for i in range(1, 41)}
ATLAS = {f"M{i}" for i in range(1, 37)}
FIELDWORK = {f"{letter}{i:02}" for letter, size in (("A", 18), ("B", 13), ("G", 16))
             for i in range(1, size + 1)}

# Explicitly reviewed parallels supporting the localized observations in these notes.
# Positions index the pinned canonical inventory. Locators count from line one.
VARIANTS = {
    10: {"es": "169,172", "jp": "158,161", "fi": "161,163,167", "kr": "157,160"},
    98: {"zh": "15"},
    108: {"zh": "39"},
    109: {"ar": "10", "de": "11", "ca": "8", "es": "9", "fi": "9", "fr": "9",
          "it": "9", "jp": "9", "kr": "9", "pt": "9", "ru": "9", "tr": "9", "zh": "9"},
    121: {"es": "53,58"},
    126: {"de": "74,76,107,113"},
}


def load_inventory(path, root):
    with path.open(encoding="utf-8-sig", newline="") as fp:
        rows = list(csv.DictReader(fp))
    declared = {r["en"] for r in rows}
    observed = {f.relative_to(root).as_posix() for f in root.rglob("*.en.mdx")}
    check(observed == declared and len(observed) == len(rows) == 134,
          "Canonical page inventory missing, repeated, or changed")
    signature = "\n".join(r["en"] + "\t" + r["sha"] for r in rows)
    check(sha(signature) == SOURCE_SET, "Canonical paths, order or SHA-256 identities changed")
    return rows


def load_source(root, name):
    file = (root / name).resolve()
    check(file.is_relative_to(root), "Invalid DAIR path")
    data = file.read_bytes()
    return data.decode("utf-8-sig").splitlines(), hashlib.sha256(data).hexdigest()


def variants(index, reference, root, signatures):
    anchors = []
    digests = []
    for locale, locator in VARIANTS.get(index, {}).items():
        path = reference.removesuffix(".en.mdx") + f".{locale}.mdx"
        if locale == "ar":
            path = path.replace("/pages/", "/ar-pages/")
        lines, digest = load_source(root, path)
        signatures.append(path + "\t" + digest)
        anchors.append(f"{path}#L{locator}")
        digests.append(selected_hash(lines, locator))
    return " ".join(anchors), " ".join(digests)


def inspect_routes(root, lang):
    """Read a trusted local static build. Only validated route IDs are used for links."""
    output = {}
    credits = {}
    for module, url in {**MODULES, "methods": "methods/index.html"}.items():
        relative = LANGUAGES[lang] + url
        file = (root / relative).resolve()
        check(file.is_relative_to(root), f"Route escapes build directory {relative}")
        document = read(file)
        header = re.search(r"<html\b[^>]*>", document)
        check(header and f'lang="{lang}"' in header[0] and f'data-page="{module}"' in header[0],
              f"Incorrect local language or module {relative}")
        ids = Counter(re.findall(r'\sid="([^"]+)"', document))
        if module == "methods":
            for key in ATLAS:
                anchor = "choice-" + key[1:]
                check(ids[anchor] == 1, f"Missing or ambiguous Atlas choice {anchor}")
                output[key] = relative + "#" + anchor
            continue
        output[module] = relative
        for anchor in ids:
            if not anchor.startswith("fieldwork-"):
                continue
            key = anchor.removeprefix("fieldwork-")
            check(key in FIELDWORK and ids[anchor] == 1 and key not in output,
                  f"Unknown or ambiguous exercise {anchor}")
            output[key] = relative + "#" + anchor
            block = document.split(f'id="{anchor}"', 1)[1].split("</small>", 1)[0]
            question = re.search(r"<summary>(.*?)</summary>\s*<p>(.*?)</p>", block, re.S)
            credit = re.search(r"<bdi>(.+?)</bdi>", block, re.S)
            paragraphs = re.findall(r"<p>(.+?)</p>", block, re.S)
            check(question and credit and len(paragraphs) == 2 and
                  all(s.strip() for s in (*question.groups(), *paragraphs)),
                  f"Missing title, question, answer or credit in {relative} {key}")
            credits[key] = unescape(credit[1]).strip()
    check(set(output) == set(MODULES) | ATLAS | FIELDWORK, "Incomplete route set")
    return output, credits


def read_routes(root):
    urls = {}
    urls["id"], credits = inspect_routes(root, "id")
    urls["en"], translated = inspect_routes(root, "en")
    check(credits == translated, "An attribution differs between language versions")
    check(all(urls["en"][k] == "en/" + path for k, path in urls["id"].items()),
          "Language versions link to different destinations")
    return urls, credits


def source_credit(reference, locator, credits):
    topic = reference.removeprefix(SOURCE_PREFIX).removesuffix(".en.mdx")
    titles = {"DAIR.AI · " + topic}
    if topic == "prompts/reasoning/indirect-reasoning" and 15 in positions(locator):
        titles.add("DAIR.AI · indirect-reasoning.en.mdx · L15")
    return sorted(key for key, credit in credits.items() if credit in titles)


def compile_review(inventory, root, urls, credits):
    signatures = []
    output = []
    credited = []
    notes = read(HERE / "english-notes.txt").splitlines()
    check(len(notes) == len(inventory), "Canonical decisions changed")
    for i, (source, note) in enumerate(zip(inventory, notes, strict=True)):
        index, lines, target, codes, topic, review, test = note.split("|")
        check(int(index) == i and target in MODULES, f"Invalid position or target at {i}")
        check(all(value.strip() for value in (topic, review, test)), f"Incomplete review at {i}")
        raw, digest = load_source(root, source["en"])
        check(digest == source["sha"], f"Raw document changed at {i}")
        selected = list(positions(lines))
        check(selected == sorted(set(selected)), f"Repeated or unordered locator at {i}")
        evidence = selected_hash(raw, lines)
        extra, hashes = variants(i, source["en"], root, signatures)
        related = [] if codes == "-" else codes.split(",")
        check(set(related) <= ATLAS | FIELDWORK and len(set(related)) == len(related),
              f"Invalid or repeated exercise at {i}")
        direct = source_credit(source["en"], lines, credits)
        check(set(direct) <= set(related), f"Missing direct credit {direct} at {i}")
        credited.extend(direct)
        row = dict(
            file=source["en"], sha256=digest, locator=lines, concept=topic, review=review,
            target=target, verification=test, selected_text_sha256=evidence,
            variant_locators=extra, variant_selected_sha256=hashes,
            credited_fieldwork=" ".join(direct), related_exercises=" ".join(related),
        )
        for lang, routes in urls.items():
            row[f"{lang}_route"] = routes[target]
            row[f"{lang}_exercise_routes"] = " ".join(routes[code] for code in related)
        check(not any(value.lstrip().startswith(("=", "+", "-", "@")) for value in row.values()),
              f"Unexpected spreadsheet formula prefix at {i}")
        output.append(row)
    check(len(signatures) == 21 and sha("\n".join(sorted(signatures))) == VARIANT_SET,
          "A local variant changed")
    expected = {key for key in FIELDWORK if key[0] in "AB"}
    check(set(credited) == expected and len(credited) == len(expected),
          "The 31 credited DAIR exercises must each have a unique canonical page")
    check(len({r["review"] for r in output}) == len(output), "Repeated review")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("inventory", "dair", "website", "output"):
        parser.add_argument(argument, type=Path)
    args = parser.parse_args()
    source_root = args.dair.resolve()
    inventory = load_inventory(args.inventory, source_root)
    links, credits = read_routes(args.website.resolve())
    output = compile_review(inventory, source_root, links, credits)
    args.output.mkdir(parents=True, exist_ok=True)
    destination = args.output / "english.csv"
    write_table(destination, output)
    mapped = [key for item in output for key in item["related_exercises"].split()]
    print("Canonical pages", len(output), "selected lines",
          sum(len(r["locator"].split(",")) for r in output), "variant checks", 21)
    print("Both languages verified for", len(MODULES), "modules,", len(FIELDWORK),
          "cases and", len(ATLAS), "Atlas exercises")
    print("Canonical links per language", len(mapped), "distinct references",
          dict(sorted(Counter(key[0] for key in set(mapped)).items())))
    print("english.csv SHA256", hashlib.sha256(destination.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
