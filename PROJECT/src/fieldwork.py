"""Compact transfer exercises. Render as native disclosures, no client state or network."""
from functools import lru_cache
from html import escape
from pathlib import Path
import json
import re


@lru_cache(maxsize=1)
def collection():
    data = json.loads((Path(__file__).parent / "curriculum/fieldwork.json").read_text(encoding="utf-8"))
    keys = set()
    modules = {}
    for row in data:
        key = row["key"]
        if key in keys or not re.fullmatch(r"fieldwork-[ABG]\d\d", key):
            raise ValueError(f"Invalid or repeated exercise ID {key}")
        if not re.fullmatch(r"PA(?:0[1-9]|[1-3]\d|40)", row["target"]):
            raise ValueError(f"Invalid destination for {key}")
        keys.add(key)
        for language in ("id", "en"):
            fields = row[language]
            if len(fields) != 3 or not all(isinstance(x, str) and x.strip() for x in fields):
                raise ValueError(f"Unpaired field for {key}")
        if not row["refs"] or not row["credit"].strip():
            raise ValueError(f"Missing attribution for {key}")
        modules.setdefault(row["target"], []).append(row)
    return modules


def render(module, localize):
    items = collection().get(module, ())
    if not items:
        return ""
    heading = localize("Uji keputusan Anda", "Test your judgment")
    instruction = localize(
        "Pilih satu situasi. Tentukan tindakan dan bukti yang Anda perlukan, lalu periksa alasan di balik jawaban.",
        "Choose a situation. Decide what to do and what evidence you need, then compare your reasoning.",
    )
    reveal = localize("Bandingkan jawaban", "Compare your answer")
    source = localize("Latihan orisinal. Rujukan konsep", "Original exercise. Concept source")
    body = [f'<section aria-labelledby="fieldwork"><h2 id="fieldwork">{heading}</h2><p>{instruction}</p>']
    for case in items:
        key = case["key"]
        title, question, answer = (escape(localize(i, e)) for i, e in zip(case["id"], case["en"]))
        credit = escape(case["credit"])
        body.append(
            f'<details id="{key}" class="fold inline-details fieldwork-case"><summary>{title}</summary>'
            f'<p>{question}</p>'
            f'<details class="fold inline-details"><summary>{reveal}<span class="sr-only"> · {title}</span></summary>'
            f'<p>{answer}</p><small>{source} · <bdi>{credit}</bdi></small></details></details>'
        )
    body.append("</section>")
    return "".join(body)
