from typing import Annotated, Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from core.definitions import definitions

router = APIRouter(
    prefix="/synset",
    tags=["synset"],
)


class SynsetDetails(BaseModel):
    name: str
    definition: str
    pol: str


class SynsetsResponse(BaseModel):
    word: str
    count: int
    synsets: list[SynsetDetails]


@router.get("/synsets", response_model=SynsetsResponse)
def get_synsets(word: Annotated[str, Query(min_length=1)]) -> SynsetsResponse:
    if not word.strip():
        raise HTTPException(status_code=422, detail="word must not be empty")

    try:
        matches = definitions.find_synsets(word)
    except LookupError as error:
        raise HTTPException(
            status_code=503,
            detail="WordNet corpus is not installed. Download it with `python -m nltk.downloader wordnet`.",
        ) from error

    synsets = [
        SynsetDetails(
            name=synset.name(),
            definition=synset.definition(),
            pol=', '.join([l.name() for l in synset.lemmas(lang='pol')]),
        )
        for synset in matches
    ]
    return SynsetsResponse(word=word, count=len(synsets), synsets=synsets)


@router.get("/sentences")
def get_sentence_definition(
    word: Annotated[str, Query(min_length=1)],
    sentence: Annotated[str, Query(min_length=1)],
    declinations: Annotated[list[str] | None, Query()] = None,
) -> dict[str, Any]:
    if not word.strip():
        raise HTTPException(status_code=422, detail="word must not be empty")
    if not sentence.strip():
        raise HTTPException(status_code=422, detail="sentence must not be empty")

    try:
        return definitions.find_definition(word, sentence, declinations or [])
    except LookupError as error:
        raise HTTPException(
            status_code=503,
            detail="WordNet corpus is not installed. Download it with `python -m nltk.downloader wordnet`.",
        ) from error
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
