import re
from collections import Counter
from typing import List

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

try:
    stopwords.words("english")
except LookupError:
    nltk.download("stopwords", quiet=True)

try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet", quiet=True)
    try:
        nltk.download("omw-1.4", quiet=True)
    except Exception:
        pass

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


def preprocess_text(text: str) -> str:
    """Clean complaint text for NLP processing."""
    text = str(text or "").lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""

    tokens = [token for token in text.split() if token not in STOP_WORDS]
    tokens = [token for token in tokens if len(token) > 1]
    tokens = [token for token in tokens if not re.fullmatch(r"x+", token)]
    tokens = [LEMMATIZER.lemmatize(token) for token in tokens]
    return " ".join(tokens)


def extract_keywords(text: str, top_n: int = 8) -> List[str]:
    """Return the most relevant terms from a processed complaint."""
    cleaned = preprocess_text(text)
    if not cleaned:
        return []

    tokens = [token for token in cleaned.split() if len(token) > 2]
    counts = Counter(tokens)
    return [term for term, _ in counts.most_common(top_n)]
