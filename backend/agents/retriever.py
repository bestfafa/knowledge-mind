from knowledge.vector_store import search_vector

def retrieve_knowledge(query: str):
    results = search_vector(query)
    return results
