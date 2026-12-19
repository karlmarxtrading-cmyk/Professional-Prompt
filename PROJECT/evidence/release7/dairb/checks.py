"""Independent text and arithmetic checks on selected claims in the DAIR review.

Uses only inert data from pinned files. No source snippets or SQL are
evaluated. A verified discrepancy is evidence about the source example.
These results do not stand in for browser QA, human review or a model run.
"""
import argparse
import json
import re
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from math import isqrt
from pathlib import Path

from align import check, positions, selected_hash, sha, write_table
from english import VARIANTS, VARIANT_SET, load_inventory, load_source


class Evidence:
    def __init__(self, inventory, root):
        self.index = load_inventory(inventory, root)
        self.archive = {}
        self.results = []
        localized = []
        for i, page in enumerate(self.index):
            for language in ["en", *VARIANTS.get(i, {})]:
                name = page["en"].replace(".en.", f".{language}.")
                if language == "ar":
                    name = name.replace("/pages/", "/ar-pages/")
                lines, digest = load_source(root, name)
                if language == "en":
                    check(page["sha"] == digest, f"Changed English source {name}")
                else:
                    localized.append(name + "\t" + digest)
                self.archive[i, language] = (name, lines, digest)
        check(sha("\n".join(sorted(localized))) == VARIANT_SET, "Changed comparison set")

    def take(self, i, locator, language="en"):
        document = self.archive[i, language][1]
        return [document[n-1].strip() for n in positions(locator)]

    def record(self, i, locator, method, expected, observed, meaning, language="en"):
        file, lines, digest = self.archive[i, language]
        check(expected == observed, f"Unexpected finding on {file} {locator} {observed}")
        self.results.append(dict(
            file=file, locator=locator, sha256=digest, selected_sha256=selected_hash(lines, locator),
            local_check=method, expected=json.dumps(expected, sort_keys=True),
            observed=json.dumps(observed, sort_keys=True), interpretation=meaning,
        ))


def compare_examples(e):
    # Compare fixture literals with the narrative result without executing database commands.
    for locale, locator, expected_matches in (
        ("en", "157,160", 2), ("es", "169,172", 0), ("jp", "158,161", 1),
        ("fi", "161-164,167", 2), ("kr", "157,160", 2),
    ):
        *fixtures, prose = e.take(10, locator, locale)
        matches = re.findall(r"\(1,\s*(\d+),\s*'([^']+)'\)", " ".join(fixtures))
        e.record(10, locator, "Count department 1 records and their exact names in the expected result.",
                 [2, expected_matches], [len(matches), sum(name in prose for _, name in matches)],
                 "Both names agree in this fixture." if expected_matches == 2 else
                 "The described result changes at least one stored name.", locale)

    distributions = [(14, "17,20,23,26,29,32,35,38,41,44", [8, 2]),
                     (111, "11,14,17,20,23,26,29,32,35,38", [8, 2]),
                     (111, "54,57,60,63,66,69,72,75,78,81", [2, 8])]
    for i, locator, expected in distributions:
        labels = Counter(line.split(":")[-1].strip() for line in e.take(i, locator))
        e.record(i, locator, "Count positive and negative example labels in that order.",
                 expected, [labels["Positive"], labels["Negative"]],
                 "The count describes the examples. It provides no estimate of label correctness.")

    labels = [line.rsplit("//", 1)[-1].strip() for line in e.take(63, "10-12")]
    reference = ["Positive", "Negative", "Positive"]
    e.record(63, "10-12", "Compare each label against the ordinary readings positive, negative, positive.",
             [1, 2], [n for n, (a, b) in enumerate(zip(reference, labels), 1) if a != b],
             "Two reversed labels are useful as an error condition. The reference is an editorial judgment.")
    first, second = e.take(63, "32,62")
    e.record(63, "32,62", "Read the two request temperatures from the text.",
             [1.0, 0.9], [float(t.split("=")[1].rstrip(",")) for t in (first, second)],
             "The wrappers differ in sampling conditions.")
    for language, locator, leaked in [("en", "61,66", False), ("es", "53,58", True)]:
        item, answer = e.take(121, locator, language)
        e.record(121, locator, "Check whether the target already ends with the displayed answer.",
                 leaked, item.endswith(answer), "Exclude an answer-bearing input from a blind test.", language)

    source = e.take(127, "48-59")
    destination = e.take(127, "94-105")
    matched = sum(a.removeprefix("- ") == re.sub(r"^\d+\. ", "", b)
                  for a, b in zip(source, destination))
    e.record(127, "48-59,94-105", "Compare each label and citation after removing only list prefixes.",
             12, matched, "All twelve identifiers survive this handoff. Quality of the citations is a separate check.")


def verify_arithmetic(e):
    tolerance = Decimal(e.take(15, "128")[0].split("<")[1].strip())
    determinant = Decimal("1e-10")
    e.record(15, "120,128", "Compare a diagonal matrix with entries 1 and 0.0000000001 to the given threshold.",
             [True, False], [abs(determinant) < tolerance, determinant == 0],
             "A tolerance intended for numerical work and exact singularity can differ.")

    def extract_decimals(line):
        return [Decimal(n) for n in re.findall(r"\d+(?:\.\d+)?", line)]

    before, after = map(extract_decimals, e.take(18, "48,49"))
    e.record(18, "48,49", "Subtract the original F1 and template adherence from the strict row, in points.",
             {"F1": -3.0, "format": 23.0},
             {"F1": float(after[2] - before[2]), "format": float(after[3] - before[3])},
             "The metrics move in opposite directions. Joint success requires per-item results.")
    count = int(re.search(r"first (\d+)", e.take(25, "34")[0])[1])
    primes = [n for n in range(2, 300) if all(n % divisor for divisor in range(2, isqrt(n)+1))][:count]
    e.record(25, "34", "Independently enumerate primes by trial division and report count, last term and sum.",
             [50, 229, 5117], [len(primes), primes[-1], sum(primes)],
             "This gives a local answer key for a mathematical question.")
    for i, line in ((30, "271"), (82, "11"), (119, "32"), (121, "105")):
        terms = [int(n) for n in re.findall(r"\d+", e.take(i, line)[0])]
        odd = [n for n in terms if n % 2]
        e.record(i, line, "Read the numbers and count the odd terms, compute their sum and test even parity.",
                 [5, 41, False], [len(odd), sum(odd), sum(odd) % 2 == 0],
                 "The correct parity alone can conceal a wrong sum.")

    # Static reading of the illustrated boundary, without interpreting or executing any source code.
    body = e.take(36, "130,131,133,145")
    check("n <= 0" in body[0] and body[1] == "return n" and "fib(n-1) + fib(n-2)" in body[2],
          "Fibonacci case differs")
    stated = int(re.search(r"return (\d+) instead", body[3])[1])
    e.record(36, "130,131,133,145", "At input one, add the two boundary arguments 0 and negative one. Compare with the prose.",
             {"derived": -1, "printed_claim": 0}, {"derived": 0 + (-1), "printed_claim": stated},
             "The explanation misses the actual output. The missing base case still needs the value one.")
    a, b, stated = extract_decimals(e.take(43, "71")[0])
    e.record(43, "71", "Sum both displayed values in decimal arithmetic and compare with the stated sum.",
             [149.46, True], [float(a+b), a+b == stated],
             "The arithmetic holds. A pooled average requires appropriate group sizes and population definitions.")
    first, second = e.take(45, "49,65")
    combined = Decimal(re.search(r"achieves ([\d.]+)%", first)[1])
    baseline, alternative = map(Decimal, re.findall(r"([\d.]+)%", second)[:2])
    e.record(45, "49,65", "Compare the combined result to both reported baselines in percentage points.",
             [17.8, 3.5], [float(combined-baseline), float(combined-alternative)],
             "The comparison changes with the stated context policy. No independent benchmark was run.")

    mappings = re.findall(r"g\((\d+)\) = (\d+)", e.take(81, "10")[0])
    inverse = {int(output): int(key) for key, output in mappings}
    check(len(inverse) == len(mappings), "Ambiguous inverse")
    path = [6]
    for _ in range(3):
        path.append(inverse[path[-1]])
    e.record(81, "10", "Invert the explicit pairs, then apply the resulting map three times starting at six.",
             [6, 9, 7, 4], path, "Substitution back through the supplied inverse verifies the result.")
    inputs = [-2, -1, 0, 1, 2]
    e.record(88, "15", "Find small integers satisfying the premise and violating strict negativity.",
             [0], [a for a in inputs if a + abs(a) == 0 and not a < 0],
             "One counterexample disproves the claim. For positive inputs the left side is twice the input. For all other real inputs it is zero.")

    english = [int(x) for x in re.findall(r"(\d+)B\b", e.take(98, "23")[0])]
    translated = [int(x) for x in re.findall(r"(\d+)亿", e.take(98, "15", "zh")[0])]
    ratios = [actual * 100_000_000 / (source * 1_000_000_000)
              for actual, source in zip(translated, english, strict=True)]
    e.record(98, "15", "Convert Chinese model sizes in units of one hundred million and divide by English line 23.",
             [10, 10], ratios, "Both translated model sizes are too large by a factor of ten.", "zh")

    then, now = [int(t) for t in re.findall(r"\d+", e.take(118, "59")[0])]
    votes = [int(re.search(r"answer is (\d+)", s)[1]) for s in e.take(118, "65,70,75")]
    derived = now - (then - then // 2)
    e.record(118, "59,65,70,75", "Use the age difference, then count supporting votes.",
             [67, 2, 3], [derived, votes.count(derived), len(votes)],
             "The independent arithmetic supports the majority in this example.")
    start, given_a, given_b, added, eaten = map(int, re.findall(r"\d+", e.take(119, "69")[0]))
    e.record(119, "69,74,91", "Subtract the two gifts, add the purchase and deduct the final item eaten.",
             10, start-given_a-given_b+added-eaten, "The first answer omits the final change.")
    dates = e.take(126, "49,71")
    year, offset = map(int, re.search(r"February (\d+).+exactly (\d+) years", dates[0]).groups())
    month, day, initial_year = map(int, re.search(r"(\d+)/(\d+)/(\d+)", dates[1]).groups())
    later = date(initial_year, month, day) + timedelta(days=1)
    birthday = date(year-offset, 2, 27)
    e.record(126, "49,71,75,77,106,108,114,117", "Use independent calendar arithmetic with US month/day/year formatting.",
             ["04/20/1969", "02/27/1998"], [d.strftime("%m/%d/%Y") for d in (later, birthday)],
             "The first demonstration formats the initial date. The birth date example discards the formatting result.")
    for language, line, expected in [("en", "77", "today"), ("de", "76", "later")]:
        name = e.take(126, line, language)[0].split(".")[0]
        e.record(126, line, "Read the date variable selected for formatting.",
                 expected, name, "The German demonstration uses the corrected next-day variable.", language)


def verify_references(e):
    locators = "24,39,159,193,228,231,232"
    refs = e.take(56, locators)
    id_counts = Counter(re.search(r"/abs/([\d.]+)", s)[1] for s in refs)
    e.record(56, locators, "Count repeated paper identifiers within the selected references.",
             {"2204.13988": 2, "2309.04269": 3, "2309.02772": 2}, dict(id_counts),
             "The last identifier appears under two different titles. Resolve the discrepancy before reliance.")
    for i, line, path in ((72, "74", "techniques/fewshot"), (82, "72", "introduction/examples#reasoning")):
        route = re.search(r"promptingguide\.ai/([^)]+)", e.take(i, line)[0])[1]
        e.record(i, line, "Read the internal guide path used by a paper citation.",
                 path, route, "The URL points to the guide. This local audit did not open the external destination.")
    outlined = list(map(int, re.findall(r"(\d+) dimensions", e.take(108, "13")[0])))
    headings = [r for r in e.take(108, "35,37,39,41,43,45") if r.startswith("- **")]
    e.record(108, "13,35,37,39,41,43,45", "Compare dimensions proposed, dimensions measured and reported section count.",
             [8, 6, 6], outlined + [len(headings)], "The evaluation covers a subset of proposed dimensions.")
    links = sum(bool(re.match(r"- \[[^]]+\]\(https?://", line)) for line in e.take(133, "5-68"))
    e.record(133, "5-68", "Count listed link records without opening any destination.",
             64, links, "A directory count gives no evidence of service availability or reuse permission.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("inventory", "dair", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    evidence = Evidence(args.inventory, args.dair.resolve())
    compare_examples(evidence)
    verify_arithmetic(evidence)
    verify_references(evidence)
    args.output.mkdir(parents=True, exist_ok=True)
    write_table(args.output / "checks.csv", evidence.results)
    print(len(evidence.results), "verified observations across",
          len({r["file"] for r in evidence.results}), "source documents")


if __name__ == "__main__":
    main()
