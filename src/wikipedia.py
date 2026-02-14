import wikipedia

def search_wikipedia(query, sentences=2):
    try:
        result = wikipedia.summary(query, sentences=sentences)
        return result
    except Exception as e:
        return str(e)
