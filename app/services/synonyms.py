def replace_synonyms(words, repository):
    normalized_words = set()

    for word in words:
        normalized_words.add(repository.get_synonym(word))

    return normalized_words
