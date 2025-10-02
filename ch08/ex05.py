import nltk
import pandas as pd
from nltk.tokenize import word_tokenize
from nltk import pos_tag
from konlpy.tag import Okt, Kkma, Komoran

# -----------------------------------
# NLTK 리소스 자동 다운로드 (최신 버전 대응)
# -----------------------------------
resources = [
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("taggers/averaged_perceptron_tagger", "averaged_perceptron_tagger"),
    ("taggers/averaged_perceptron_tagger_eng", "averaged_perceptron_tagger_eng"),
    ("corpora/wordnet", "wordnet")
]

for path, name in resources:
    try:
        nltk.data.find(path)
    except LookupError:
        print(f"{name} 다운로드 중...")
        nltk.download(name)

# -----------------------------
# 1. 영어 품사 태깅 (NLTK 활용)
# -----------------------------
text_en = "The quick brown fox jumps over the lazy dog."
tokens_en = word_tokenize(text_en)
pos_tags_en = pos_tag(tokens_en)

print("영어 문장:", text_en)
print("영어 품사 태깅 결과:", pos_tags_en)

# 명사 / 동사만 추출
nouns_en = [word for word, pos in pos_tags_en if pos.startswith("NN")]
verbs_en = [word for word, pos in pos_tags_en if pos.startswith("VB")]
print("영어 명사:", nouns_en)
print("영어 동사:", verbs_en)

# -----------------------------
# 2. 한국어 품사 태깅 (Okt, Kkma, Komoran)
# -----------------------------
text_ko = "자연어 처리는 정말 재미있는 분야입니다."
okt = Okt()
kkma = Kkma()
komoran = Komoran()

print("\n한국어 문장:", text_ko)
print("Okt 품사 태깅:", okt.pos(text_ko))
print("Kkma 품사 태깅:", kkma.pos(text_ko))
print("Komoran 품사 태깅:", komoran.pos(text_ko))

# 명사만 추출
print("Okt 명사:", okt.nouns(text_ko))

# -----------------------------
# 3. 품사 태깅 결과 DataFrame으로 정리
# -----------------------------
df_okt = pd.DataFrame(okt.pos(text_ko), columns=["단어", "품사"])
print("\nOkt 품사 태깅 결과 (DataFrame):\n", df_okt)

# -----------------------------
# 4. 특정 품사만 추출 (명사, 형용사)
# -----------------------------
important_words = [word for word, pos in okt.pos(text_ko) if pos in ["Noun", "Adjective"]]
print("\nOkt 중요 단어(명사+형용사):", important_words)
