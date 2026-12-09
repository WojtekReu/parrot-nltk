from types import SimpleNamespace
from unittest.mock import Mock

import nltk
import pytest
from fastapi.testclient import TestClient

import api.server as main


client = TestClient(main.app)


@pytest.fixture
def mock_wordnet(monkeypatch):
    synset = Mock()
    synset.name.return_value = "dog.n.01"
    synset.definition.return_value = "a domesticated canine"
    synset.lemmas.return_value = [SimpleNamespace(name=lambda: "pies")]
    wordnet = SimpleNamespace(
        synsets=Mock(side_effect=lambda word: [synset] if word == "dog" else [])
    )
    monkeypatch.setattr(nltk.corpus, "wordnet", wordnet)
    return wordnet


def test_returns_synsets_for_known_word(mock_wordnet):
    response = client.get("/api/v1/synset/synsets", params={"word": "dog"})

    assert response.status_code == 200
    result = response.json()
    assert result["word"] == "dog"
    assert result["count"] == 1
    assert result["synsets"] == [
        {
            "name": "dog.n.01",
            "definition": "a domesticated canine",
            "pol": "pies",
        }
    ]


def test_returns_empty_synsets_for_unknown_word(mock_wordnet):
    response = client.get(
        "/api/v1/synset/synsets", params={"word": "notawordthatshouldexist"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "word": "notawordthatshouldexist",
        "count": 0,
        "synsets": [],
    }


def test_requires_a_nonempty_word():
    endpoint = "/api/v1/synset/synsets"
    assert client.get(endpoint).status_code == 422
    assert client.get(endpoint, params={"word": ""}).status_code == 422


def test_reports_missing_wordnet_corpus(monkeypatch):
    wordnet = SimpleNamespace(
        synsets=Mock(side_effect=LookupError("Resource wordnet not found."))
    )
    monkeypatch.setattr(nltk.corpus, "wordnet", wordnet)

    response = client.get("/api/v1/synset/synsets", params={"word": "dog"})

    assert response.status_code == 503
    assert "WordNet corpus is not installed" in response.json()["detail"]