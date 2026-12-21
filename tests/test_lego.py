"""bricks-data and lego.com's building-instructions page, as recorded in tests/data – no network."""
import json
from pathlib import Path

import pytest

from ovos_build_buddy_plugin_lego import LegoSource, instructions_in, locale, set_number

DATA = Path(__file__).resolve().parent / "data"


class Answer:
    def __init__(self, path):
        self.path = path

    def raise_for_status(self):
        if not self.path.exists():
            raise FileNotFoundError(self.path)

    def json(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    @property
    def text(self):
        return self.path.read_text(encoding="utf-8")


class Web:
    def __init__(self):
        self.asked = []

    def __call__(self, url, timeout=None, headers=None):
        self.asked.append(url)
        if "lego.com" in url:
            return Answer(DATA / f"page-{url.rsplit('/', 1)[1]}.html")
        return Answer(DATA / url.split("bricks-data/", 1)[1])


@pytest.fixture
def lego():
    return LegoSource(get=Web())


def test_locales():
    assert locale("da-DK") == "da-dk" and locale("eu-ES") == "es-es" and locale("nb-NO") == "nb-no"
    assert locale("xx-XX") == "en-us"


def test_set_numbers():
    assert set_number("set 10266") == "10266-1"
    assert set_number("31062-2") == "31062-2"
    assert set_number("31062 multzoa") == "31062-1"
    assert set_number("a billy") is None


def test_find_by_number(lego):
    assert lego.find("set 31062", "da-DK") == [
        {"id": "31062-1", "name": "31062 Robo Explorer", "image": "https://cdn.rebrickable.com/media/sets/31062-1/9935.jpg"}]
    assert lego.find("set 99999", "da-DK") == []


def test_find_by_name_newest_first(lego):
    assert [p["id"] for p in lego.find("lunar lander", "en-US")] == ["10266-1", "10029-1"]


def test_tiny_promo_sets_are_left_out(lego):
    assert lego.find("billy", "da-DK") == []


def test_index_fetched_once(lego):
    lego.find("set 31062", "da-DK")
    lego.find("lunar lander", "da-DK")
    assert lego._get.asked.count("https://emkay.ai/bricks-data/set-index.json") == 1


def test_instructions_in_order(lego):
    books = lego.instructions("31062-1", "da-DK")
    assert [b["url"].rsplit("/", 1)[1] for b in books] == ["6196074.pdf", "6188391.pdf", "6188397.pdf"]
    assert books[0]["title"] == "Robotudforsker (1/3)"
    assert lego._get.asked[-1] == "https://www.lego.com/da-dk/service/building-instructions/31062"


def test_instructions_fallback_to_links():
    html = '<a href="https://assets.prod.dbix.i.lego.com/pdf/1/2.pdf">x</a><a href="https://assets.prod.dbix.i.lego.com/pdf/1/2.pdf">'
    assert instructions_in(html) == [{"url": "https://assets.prod.dbix.i.lego.com/pdf/1/2.pdf", "title": ""}]


def test_get(lego):
    assert lego.get("10266-1", "en-US")["name"] == "10266 NASA Apollo 11 Lunar Lander"
    assert lego.get("1-1", "en-US") is None


def test_no_warnings(lego):
    assert lego.warnings("anything", "da-DK") == []
