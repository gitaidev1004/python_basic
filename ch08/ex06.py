import nltk
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from gensim.models import Word2Vec

# -----------------------------
# (0) NLTK 리소스 다운로드
# -----------------------------
for resource in ["punkt", "punkt_tab"]:
    try:
        nltk.data.find(f"tokenizers/{resource}")
    except LookupError:
        print(f"{resource} 다운로드 중...")
        nltk.download(resource)

# -----------------------------
# (1) 텍스트 데이터 준비
# -----------------------------
corpus = ["나는 강아지를 좋아해", "나는 고양이를 좋아해"]
print("원본 문장:", corpus)

# -----------------------------
# (2) Bag of Words (BoW)
# -----------------------------
vectorizer_bow = CountVectorizer()
X_bow = vectorizer_bow.fit_transform(corpus)
print("\n[Bag of Words 결과]")
print("단어 목록:", vectorizer_bow.get_feature_names_out())
print("벡터화 결과:\n", X_bow.toarray())

# -----------------------------
# (3) TF-IDF
# -----------------------------
vectorizer_tfidf = TfidfVectorizer()
X_tfidf = vectorizer_tfidf.fit_transform(corpus)
print("\n[TF-IDF 결과]")
print("단어 목록:", vectorizer_tfidf.get_feature_names_out())
print("TF-IDF 결과:\n", X_tfidf.toarray())

# -----------------------------
# (4) Word2Vec
# -----------------------------
sentences = [
    word_tokenize("나는 강아지를 좋아해"),
    word_tokenize("나는 고양이를 좋아해"),
    word_tokenize("강아지는 귀엽다"),
    word_tokenize("고양이는 도도하다")
]
model = Word2Vec(sentences, vector_size=5, window=2, min_count=1, workers=4)
print("\n[Word2Vec 결과]")
print("강아지를 벡터 값:", model.wv["강아지를"])
print("고양이를 벡터 값:", model.wv["고양이를"])
print("유사도 (강아지를 vs 고양이를):", model.wv.similarity("강아지를", "고양이를"))