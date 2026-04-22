# processing/text_processor.py
import re
from collections import OrderedDict
from sklearn.feature_extraction.text import TfidfVectorizer

# -------------------------
# CLEAN TEXT
# -------------------------
def clean_text(text):
    # remove references like [1]
    text = re.sub(r"\[\d+\]", "", text)
    # remove URLs
    text = re.sub(r"http\S+", "", text)
    # remove extra spaces
    text = re.sub(r"\s+", " ", text)
    return text.strip()

# -------------------------
# SPLIT SENTENCES
# -------------------------
def split_sentences(text):
    # split by punctuation (. ! ?)
    sentences = re.split(r'[.!?]+', text)
    # remove empty sentences and strip spaces
    return [s.strip() for s in sentences if s.strip()]

# -------------------------
# REMOVE DUPLICATE SENTENCES
# -------------------------

# -------------------------
# FILTER NOISY SENTENCES
# -------------------------
def filter_sentences(sentences):

    blacklist = [
        "cookie",
        "subscribe",
        "sign up",
        "privacy",
        "terms",
        "course",
        "copyright",
        "advertisement"
    ]

    clean = []

    for s in sentences:
        s_lower = s.lower()

        if len(s) < 40:
            continue

        if any(word in s_lower for word in blacklist):
            continue

        clean.append(s)

    return clean    

def remove_duplicates(sentences):
    # preserve order while removing duplicates
    return list(OrderedDict.fromkeys(sentences))

# -------------------------
# EXTRACT KEYWORDS (TF-IDF)
# -------------------------
def extract_keywords(text, top_n=10):
    vectorizer = TfidfVectorizer(
        stop_words='english',
        max_features=1000
    )
    tfidf_matrix = vectorizer.fit_transform([text])
    scores = zip(vectorizer.get_feature_names_out(), tfidf_matrix.toarray()[0])
    sorted_keywords = sorted(scores, key=lambda x: x[1], reverse=True)
    return sorted_keywords[:top_n]

# -------------------------
# MAIN PROCESSING FUNCTION
def process_text(texts):
    print("Processing text...")
    # Filter out empty texts first
    texts = [t for t in texts if t and t.strip()]
    if not texts:
        return {"processed_text": "", "keywords": []}

    combined_text = " ".join(texts)
    cleaned = clean_text(combined_text)
    sentences = split_sentences(cleaned)
    sentences = filter_sentences(sentences)
    
    if not sentences:
        return {"processed_text": "", "keywords": []}

    unique_sentences = remove_duplicates(sentences)
    processed_text = ". ".join(unique_sentences)

    # Only extract keywords if text is long enough
    keywords = []
    if len(processed_text.strip()) > 20:
        try:
            keywords = extract_keywords(processed_text)
        except ValueError:
            keywords = []

    keywords = [(word, float(score)) for word, score in keywords]

    return {"processed_text": processed_text, "keywords": keywords}