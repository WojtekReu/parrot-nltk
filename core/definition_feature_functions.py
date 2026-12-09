from nltk.tokenize import word_tokenize
SPACE = 5

def neighbour_words(tokens: list, word: str, declinations: list[str], space=3):
    features = {}
    keyword = word
    tokens_lower = [t.lower() for t in tokens]
    try:
        index = tokens_lower.index(keyword)
    except ValueError:
        index = None
        for keyword in declinations:
            try:
                index = tokens_lower.index(keyword)
                break
            except ValueError:
                pass
        if not index:
            raise ValueError(f"No {keyword} in tokens: {tokens}")

    for i in range(1, space + 1):
        before = index - i
        after = index + i
        if 0 <= before:
            features[f"before_{i}"] = tokens[before]
        if after < len(tokens):
            features[f"after_{i}"] = tokens[after]

    return features


def word_definition_features(sentence: str, keyword: str, declinations: list[str]):
    tokens = word_tokenize(sentence)
    features = neighbour_words(tokens, keyword, declinations, space=SPACE)

    return features
