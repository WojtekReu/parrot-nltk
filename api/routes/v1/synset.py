from typing import Annotated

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
