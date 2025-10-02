import nltk
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec, FastText
import gensim.downloader as api

# 예외 처리: NLTK 리소스 자동 다운로드
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

# 1. 예제 문장 (토큰화 수행)
sentences = [
    word_tokenize("나는 강아지를 좋아해"),
    word_tokenize("나는 고양이를 좋아해"),
    word_tokenize("강아지는 귀엽다"),
    word_tokenize("고양이는 도도하다")
]

# 2. Word2Vec 학습
print("\n[Word2Vec 결과]")
w2v_model = Word2Vec(sentences, vector_size=5, window=2, min_count=1, workers=4)
print("강아지 벡터:", w2v_model.wv["강아지를"])
print("강아지 vs 고양이 유사도:", w2v_model.wv.similarity("강아지를", "고양이를"))

# 3. FastText 학습
print("\n[FastText 결과]")
ft_model = FastText(sentences, vector_size=5, window=2, min_count=1, workers=4)
print("강아지 벡터:", ft_model.wv["강아지를"])
print("강아지들 벡터:", ft_model.wv["강아지들"])  # 학습 데이터에 없는 단어

# 4. GloVe 불러오기 (사전 학습 모델)
print("\n[GloVe 결과]")
glove_model = api.load("glove-wiki-gigaword-100")
print("dog 벡터:", glove_model["dog"][:5])  # 앞 5차원만 출력
print("dog vs cat 유사도:", glove_model.similarity("dog", "cat"))