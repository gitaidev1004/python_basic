import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from konlpy.tag import Okt
import re

# ===== NLTK 리소스 체크 =====
def ensure_nltk_resources():
    resources = ["stopwords", "punkt"]
    for r in resources:
        try:
            nltk.data.find(f"corpora/{r}" if r=="stopwords" else f"tokenizers/{r}")
        except LookupError:
            print(f"[INFO] NLTK resource '{r}' not found. Downloading...")
            nltk.download(r)

ensure_nltk_resources()

# (1) 영어 불용어 제거
def english_stopword_demo():
    print("=== 영어 불용어 제거 (NLTK) ===")
    stop_words = set(stopwords.words("english"))
    text = "This is an example of text preprocessing in NLP."
    tokens = word_tokenize(text)
    filtered = [w for w in tokens if w.lower() not in stop_words]
    print("Before:", tokens)
    print("After :", filtered)

# (2) 한국어 불용어 제거
def korean_stopword_demo():
    print("\n=== 한국어 불용어 제거 (KoNLPy) ===")
    stop_words = ["이","가","은","는","을","를","에","의","도","로","그리고","하지만","그런데"]
    okt = Okt()
    text = "자연어 처리는 정말 재미있다. 하지만 데이터 전처리는 어렵다."
    tokens = okt.morphs(text)
    filtered = [w for w in tokens if w not in stop_words]
    print("Before:", tokens)
    print("After :", filtered)

# (3) 정규 표현식 기반 제거
def regex_stopword_demo():
    print("\n=== 정규 표현식 기반 불용어 제거 ===")
    text = "자연어 처리는 정말 재미있다. 하지만 데이터 전처리는 어렵다."
    text_clean = re.sub(r"\b(하지만|그리고|그런데)\b", "", text)
    text_clean = " ".join(text_clean.split())
    print("Before:", text)
    print("After :", text_clean)

# (4) 불용어 제거 함수화
def remove_stopwords(text, stop_words=None):
    if stop_words is None:
        stop_words = ["이","가","은","는","을","를","에","의","도","로","그리고","하지만","그런데"]
    okt = Okt()
    text = re.sub(r"[^가-힣\s]", "", text)  # 한글만 유지
    tokens = okt.morphs(text)
    filtered = [w for w in tokens if w not in stop_words]
    return " ".join(filtered)

if __name__ == "__main__":
    english_stopword_demo()
    korean_stopword_demo()
    regex_stopword_demo()
    print("\n=== 불용어 제거 함수 활용 ===")
    sample = "자연어 처리는 정말 재미있다. 하지만 데이터 전처리는 어렵다."
    print("Result:", remove_stopwords(sample))