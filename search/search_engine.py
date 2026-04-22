from ddgs import DDGS

def search_google(query, max_results=5):
    results = []
    with DDGS() as ddgs:
       for r in ddgs.text(query, max_results=max_results):
         results.append(r["href"])

    return results   