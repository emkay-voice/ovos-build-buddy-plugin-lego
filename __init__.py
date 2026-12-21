# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""LEGO® building instructions for Build Buddy (ovos-skill-build-buddy).

Sets are found in bricks-data (emkay.ai/bricks-data, built weekly from
Rebrickable), by set number or by name. The instructions are LEGO's own
PDFs, listed on lego.com's building-instructions page for the set, in order.
"""
import json
import re

DATA_URL = "https://emkay.ai/bricks-data/"
PAGE = "https://www.lego.com/{locale}/service/building-instructions/{set}"
HEADERS = {"User-Agent": "Mozilla/5.0 (OpenVoiceOS Build Buddy)"}

#: lego.com's locale for each Emkay language.
LOCALES = {
    "ca-ES": "es-es", "da-DK": "da-dk", "de-DE": "de-de", "en-US": "en-us", "es-ES": "es-es",
    "eu-ES": "es-es", "fr-FR": "fr-fr", "gl-ES": "es-es", "it-IT": "it-it", "nb-NO": "nb-no",
    "nl-NL": "nl-nl", "pt-BR": "pt-br", "pt-PT": "pt-pt", "sv-SE": "sv-se",
}


def locale(lang):
    return LOCALES.get(lang) or LOCALES.get(next((k for k in LOCALES if k[:2] == (lang or "")[:2]), ""), "en-us")


def set_number(text):
    """The set number in what was said ("set 10266", "31062-1"), as bricks-data writes it, or None."""
    m = re.search(r"(?<!\d)(\d{3,7})(?:-(\d+))?(?!\d)", text or "")
    return f"{m.group(1)}-{m.group(2) or 1}" if m else None


def instructions_in(html):
    """The booklets on a lego.com building-instructions page, in order: [{"url", "title"}]."""
    at = html.find('"buildingInstructions":')
    if at >= 0:
        try:
            items, _ = json.JSONDecoder().raw_decode(html[html.index("[", at):])
            books = []
            for b in items:
                pdf = (b.get("pdf") or {}).get("pdfUrl", "")
                if not pdf.endswith(".pdf") or b.get("isAdditionalInfoBooklet"):
                    continue
                seq = b.get("sequence") or {}
                title = ((b.get("pdf") or {}).get("coverImage") or {}).get("alt", "")
                if seq.get("total") and seq.get("total") != "1":
                    title = f"{title} ({seq.get('element')}/{seq.get('total')})".strip()
                books.append((int(seq.get("element") or 0), {"url": pdf, "title": title}))
            if books:
                seen, out = set(), []
                for _, book in sorted(books, key=lambda x: x[0]):
                    if book["url"] not in seen:
                        seen.add(book["url"])
                        out.append(book)
                return out
        except ValueError:
            pass
    urls = re.findall(r"https://assets\.prod\.dbix\.i\.lego\.com/pdf/[^\"\s]+\.pdf", html)
    return [{"url": u, "title": ""} for u in dict.fromkeys(urls)]


class LegoSource:
    name = "lego"
    browser_can_fetch = False     # lego.com's pages and PDFs can't be read from a web page

    def __init__(self, get=None, data_url=DATA_URL):
        if get is None:
            import requests
            get = requests.get
        self._get = get
        self.data_url = data_url
        self._index = None

    def _json(self, path):
        r = self._get(self.data_url + path, timeout=30)
        r.raise_for_status()
        return r.json()

    def index(self):
        """bricks-data's set-index: [[num, name, year, theme, parts]]."""
        if self._index is None:
            self._index = self._json("set-index.json")
        return self._index

    def _product(self, row):
        product = {"id": row[0], "name": f"{row[0].split('-')[0]} {row[1]}", "image": ""}
        try:
            product["image"] = self._json(f"sets/{row[0]}.json").get("img", "")
        except Exception:
            pass
        return product

    def find(self, query, lang):
        number = set_number(query)
        if number:
            row = next((r for r in self.index() if r[0] == number), None)
            return [self._product(row)] if row else []
        words = [w for w in re.findall(r"\w+", (query or "").lower()) if w not in ("lego", "set", "sæt", "the")]
        if not words:
            return []
        hits = [r for r in self.index()
                if (len(r) < 5 or r[4] >= 20) and all(w in re.findall(r"\w+", r[1].lower()) for w in words)]
        hits.sort(key=lambda r: (-r[2], -(r[4] if len(r) > 4 else 0)))
        return [self._product(r) for r in hits[:3]]

    def get(self, product_id, lang):
        row = next((r for r in self.index() if r[0] == product_id), None)
        return self._product(row) if row else None

    def instructions(self, product_id, lang):
        r = self._get(PAGE.format(locale=locale(lang), set=product_id.split("-")[0]), timeout=30, headers=HEADERS)
        r.raise_for_status()
        return instructions_in(r.text)

    def warnings(self, text, lang):
        return []
