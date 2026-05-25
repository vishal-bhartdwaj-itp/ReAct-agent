import wikipedia


def wikipedia_search(query: str):
    try:
        result = wikipedia.summary(query, sentences=2)
        return result

    except Exception as e:
        return f"Wikipedia Error: {str(e)}"