from newspaper import Article

def scrape_articles(urls):

    print("Scraping articles...")
    articles = []

    for url in urls:
        try:
            article = Article(url)
            article.download()
            article.parse()

            title = article.title if article.title else "No Title found"

            text = article.text if article.text else "No text found"

            articles.append({
                "url": url,
                "title": title,
                "text": text
            })

        except Exception as e:
            print("Failed:", url, "| Error:", e)   

    return articles        