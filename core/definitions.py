import logging
from typing import Any

import nltk
import pickle
from core.definition_feature_functions import word_definition_features
from config.settings import settings

logging.basicConfig(encoding='utf-8', level=logging.INFO)
logger = logging.getLogger(__name__)


class Definitions:
    vocabulary = {}
    def __init__(self, vocabulary_path: str):
        self.vocabulary_path = vocabulary_path

    def load(self):
        try:
            with open(self.vocabulary_path, "rb") as f:
                self.vocabulary = pickle.load(f)
        except FileNotFoundError:
            logger.warning(f"Vocabulary file not found, skipping.")
            pass

    def find_definition(self, word: str, sentence: str, declinations: list[str]) -> dict[str, Any]:
        response = {
            "found": 0,
            "word": word,
            "synsets": [],
        }
        synset_name = ""
        if word in self.vocabulary:
            classifier = self.vocabulary[word]
            if isinstance(classifier, str):
                synset_name = classifier
            else:
                synset_name = classifier.classify(word_definition_features(sentence, word, declinations))
            response["matched_synset"] = synset_name
            response["found"] = 1
        for synset in nltk.corpus.wordnet.synsets(word):
            response["synsets"].append(
                (
                    synset.name() == synset_name,
                    synset.name(),
                    synset.definition(),
                )
            )
        return response

    @staticmethod
    def find_synsets(word: str) -> list[nltk.corpus.reader.wordnet.Synset]:
        synsets = []
        for synset in nltk.corpus.wordnet.synsets(word):
            synsets.append(synset)

        return synsets

definitions = Definitions(settings.VOCABULARY_BASE)
definitions.load()
