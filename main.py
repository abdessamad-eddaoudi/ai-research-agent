
import streamlit as st
import os

from search.search_engine import search_google
from scraping.scraper import scrape_articles
from processing.summarizer import summarize_articles, prepare_for_llm
from llm.llm_writer import call_llm
from report.report_generator import generate_pdf_report
from delivery.email_sender import send_email
from utils.utils import get_existing_report

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.title("🤖 AI Research Agent")

    st.markdown("""
    **Automated Research Pipeline**

    1️⃣ Search web sources  
    2️⃣ Scrape articles  
    3️⃣ Summarize content  
    4️⃣ Generate AI report  
    5️⃣ Create PDF  
    6️⃣ Deliver by email  
    """)

    st.markdown("---")

    st.markdown("### Settings")

    num_sources = st.slider(
        "Number of sources",
        min_value=1,
        max_value=5,
        value=2
    )

    st.markdown("---")

    st.markdown("Built with:")
    st.markdown("""
    - Python  
    - Streamlit  
    - Web Scraping  
    - LLM API  
    """)

# -----------------------------
# Main Page
# -----------------------------

st.title("AI Research Report Generator")

st.info(
"""
Generate professional research reports automatically.

Example topics:
• AI in healthcare  
• Quantum computing  
• Renewable energy  
"""
)

topic = st.text_input(
    "Enter research topic",
    placeholder="Example: AI in healthcare"
)

email = st.text_input(
    "Email to receive the report (optional)"
)

generate = st.button("Generate Report")

# -----------------------------
# Pipeline Visualization
# -----------------------------

st.subheader("System Pipeline")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Search", "Google")
c2.metric("Scrape", "Articles")
c3.metric("Summarize", "Text")
c4.metric("Generate", "LLM")
c5.metric("Output", "PDF")

# -----------------------------
# Generation Logic
# -----------------------------

if generate:

    if not topic:
        st.error("Please enter a topic.")
        st.stop()

    with st.spinner("Checking existing reports..."):

        existing_report = get_existing_report(topic)

    # -----------------------------
    # Cached Report
    # -----------------------------

    if existing_report:

        st.success("Report already exists. Using cached version.")
        pdf_path = existing_report

    else:

        progress = st.progress(0)

        # Search
        st.write("🔎 Searching sources...")
        urls = search_google(topic, num_sources)
        progress.progress(20)

        # Scrape
        st.write("📄 Scraping articles...")
        articles = scrape_articles(urls)
        progress.progress(40)

        texts = [
            a["text"]
            for a in articles
            if a.get("text") and a["text"].strip()
        ]

        # Summarize
        st.write("✂️ Summarizing content...")
        summarized_articles = summarize_articles(
            texts,
            max_sentences_per_article=3
        )
        progress.progress(60)

        # LLM
        st.write("🧠 Generating AI report...")
        llm_input = prepare_for_llm(topic, summarized_articles)

        report = call_llm(llm_input)
        progress.progress(80)

        # PDF
        st.write("📑 Creating PDF report...")
        pdf_path = generate_pdf_report(topic, report, urls)

        progress.progress(100)

        st.success("Report generated successfully!")

        # -----------------------------
        # Show Sources
        # -----------------------------

        st.subheader("Sources Used")

        for u in urls:
            st.write(u)

        # -----------------------------
        # Report Preview
        # -----------------------------

        st.subheader("Report Preview")

        st.write(report[:1500])

    # -----------------------------
    # Download PDF
    # -----------------------------

    with open(pdf_path, "rb") as f:

        st.download_button(
            label="📥 Download Report",
            data=f,
            file_name=os.path.basename(pdf_path),
            mime="application/pdf"
        )

    # -----------------------------
    # Email Delivery
    # -----------------------------

    if email:

        with st.spinner("Sending email..."):

            send_email(pdf_path, email)

        st.success("Report sent successfully!")

    st.balloons()

