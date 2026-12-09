from unittest.mock import Mock

from fastapi.testclient import TestClient

import api.server as main
from core.definitions import definitions


client = TestClient(main.app)


def test_finds_definition_with_word_sentence_and_declinations(monkeypatch):
    result = {
        "found": 1,
        "word": "dog",
        "matched_synset": "dog.n.01",
        "synsets": [(True, "dog.n.01", "a domesticated canine")],
    }
    find_definition = Mock(return_value=result)
    monkeypatch.setattr(definitions, "find_definition", find_definition)

    response = client.get(
        "/api/v1/synset/sentences",
        params=[
            ("word", "dog"),
            ("sentence", "The dogs are friendly."),
            ("declinations", "dogs"),
            ("declinations", "dog's"),
        ],
    )

    assert response.status_code == 200
    assert response.json() == {
        "found": 1,
        "word": "dog",
        "matched_synset": "dog.n.01",
        "synsets": [[True, "dog.n.01", "a domesticated canine"]],
    }
    find_definition.assert_called_once_with(
        "dog", "The dogs are friendly.", ["dogs", "dog's"]
    )


def test_declinations_are_optional(monkeypatch):
    find_definition = Mock(return_value={"found": 0, "word": "dog", "synsets": []})
    monkeypatch.setattr(definitions, "find_definition", find_definition)

    response = client.get(
        "/api/v1/synset/sentences",
        params={"word": "dog", "sentence": "A dog."},
    )

    assert response.status_code == 200
    find_definition.assert_called_once_with("dog", "A dog.", [])


def test_requires_word_and_sentence():
    endpoint = "/api/v1/synset/sentences"
    assert client.get(endpoint).status_code == 422
    assert client.get(endpoint, params={"word": "dog"}).status_code == 422
    assert client.get(endpoint, params={"sentence": "A dog."}).status_code == 422