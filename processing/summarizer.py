from processing.text_processor import process_text, split_sentences, filter_sentences
def simple_summary(text, max_sentences=5):

    sentences = split_sentences(text)
    sentences = filter_sentences(sentences)

    summary = ". ".join(sentences[:max_sentences])

    return summary

def summarize_articles(texts, max_sentences_per_article=5):

    summaries = []
    all_texts_combined = []

    for text in texts:
        result = process_text([text])
        processed_text = result["processed_text"]
        keywords = result["keywords"]

        summary = simple_summary(processed_text, max_sentences=max_sentences_per_article)
        
        # avoid duplicate summaries
        if summary not in [s["summary"] for s in summaries]:

            summaries.append({
               "processed_text": processed_text,
               "summary": summary,
                "keywords": keywords
            })

        all_texts_combined.append(processed_text)

    combined_result = process_text(all_texts_combined)  
    overall_keywords = combined_result["keywords"] 

    return{
        "summaries": summaries,
        "overall_keywords": overall_keywords
    } 

def prepare_for_llm(topic, summarized_articles):

    output = f"Topic: {topic}\n\n"

    # Add keywords
    output += "Keywords:\n"
    for kw, score in summarized_articles["overall_keywords"]:
        output += f"- {kw}\n"

    # Add individual summaries
    output += "\nSummaries:\n" 
    for idx, art in enumerate(summarized_articles["summaries"]):
        output += f"{idx+1}. {art['summary']}\n"  

    # Task instructions for the LLM
    output += "\nTask:\nWrite a professional research report about this topic.\n"

    # Rules including Executive Summary
    output += (
        "Rules:\n"
        "- Include an Executive Summary at the top (3–5 sentences).\n"
        "- Include the following sections: Introduction, Applications, Challenges, Future Outlook.\n"
        "- Use clear headings for each section.\n"
        "- Paragraphs of 2–4 sentences.\n"
        "- Total length 400–600 words.\n"
        "- Avoid long paragraphs.\n"
    )

    return output


