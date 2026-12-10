"""Tests de validation du site statique de galerie photo."""
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(REPO_ROOT, "index.html")


def _read_index():
    with open(INDEX, encoding="utf-8") as f:
        return f.read()


def test_index_exists():
    assert os.path.exists(INDEX), "index.html manquant"


def test_index_is_html5():
    assert _read_index().lstrip().lower().startswith("<!doctype html>")


def test_index_has_title():
    html = _read_index()
    assert re.search(r"<title>.+</title>", html, re.IGNORECASE), "balise <title> manquante"


def test_index_has_viewport():
    assert 'name="viewport"' in _read_index(), "meta viewport manquante"


def test_no_personal_name_in_public_files():
    """Le site public ne doit contenir aucun nom propre."""
    forbidden = ["ruaudel", "emmanuel"]
    for fname in os.listdir(REPO_ROOT):
        if fname.endswith((".html", ".md", ".json")):
            with open(os.path.join(REPO_ROOT, fname), encoding="utf-8") as f:
                content = f.read().lower()
            for word in forbidden:
                assert word not in content, f"nom propre '{word}' dans {fname}"


def test_no_photos_dir_committed():
    """Le dossier Photos/ (contenu prive) ne doit pas etre versionne."""
    assert not os.path.exists(os.path.join(REPO_ROOT, "Photos")), \
        "le dossier Photos/ ne doit pas etre pousse (donnees personnelles)"
