import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from konlpy.tag import Okt

# ✅ 필수 다운로드 (예외 처리 추가)
try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet")
try:
    nltk.data.find("corpora/omw-1.4")
except LookupError:
    nltk.download("omw-1.4")

# 객체 생성
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()
okt = Okt()

def process_text(text: str):
    tokens = text.split()
    stemmed = [stemmer.stem(word) for word in tokens]
    lemmatized = [lemmatizer.lemmatize(word, pos="v") for word in tokens]
    korean_tokens = okt.morphs(text, stem=True)
    return {
        "원본": tokens,
        "어간 추출(Stemming)": stemmed,
        "표제어 추출(Lemmatization)": lemmatized,
        "한국어 어간 추출": korean_tokens
    }

if __name__ == "__main__":
    text = "running studies flies 달리는 사람이 뛰어난 성과를 냅니다."
    result = process_text(text)
    for key, value in result.items():
        print(f"{key}: {value}")
