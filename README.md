# parrot-nltk

A FastAPI service that provides access to NLTK WordNet synsets.

## Setup

Install the API and test dependencies:

```bash
pipenv install
./install-nltk-libraries.py
```

WordNet is a separate NLTK data corpus and must be downloaded once before using the endpoint. The API does not download corpus data automatically; it responds with `503 Service Unavailable` if the corpus is missing.

## Run

Start the development server from the project root:

```bash
uvicorn api.server:app --reload
```

## Endpoint

`GET /api/v1/synset/synsets?word=aardvark` returns each matching WordNet synset's name and definition, along with the total number of matches:

```json
{
  "word": "aardvark",
  "count": 1,
  "synsets": [
    {
      "name": "aardvark.n.01",
      "definition": "nocturnal burrowing mammal of the grasslands of Africa that feeds on termites; sole extant representative of the order Tubulidentata"
    }
  ]
}
```

The count and number of entries vary with the requested word. A word with no matches returns a count of `0` and an empty `synsets` array. The `word` query parameter is required and must not be empty.
