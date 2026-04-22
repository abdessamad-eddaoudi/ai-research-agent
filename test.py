from search.search_engine import search_google
from scraping.scraper import scrape_articles
from processing.summarizer import summarize_articles
from processing.summarizer import prepare_for_llm
from llm.llm_writer import call_llm
from report.report_generator import generate_pdf_report
from delivery.email_sender import send_email
from utils.utils import get_existing_report
import os
api_key = os.environ.get("OPENAI_API_KEY")



topic = "AI in healthcare"

# Check cache
existing_report = get_existing_report(topic)

if existing_report:
    print("Report already exists. Skipping generation.")
    pdf_path = existing_report

else:

    urls = search_google(topic, 1)

    articles = scrape_articles(urls)

    texts = [a["text"] for a in articles if a.get("text") and a["text"].strip()]

    summarized_articles = summarize_articles(texts, max_sentences_per_article=3)

    llm_input = prepare_for_llm(topic, summarized_articles)

    report = call_llm(llm_input)

    pdf_path = generate_pdf_report(topic, report, urls)
    

send_email(pdf_path, "abdessamad6336@gmail.com")