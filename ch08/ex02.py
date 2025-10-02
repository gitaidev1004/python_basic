# ch08/ex02.py
import nltk

# ===== NLTK 리소스 체크 및 다운로드 =====
def ensure_nltk_resources():
    resources = ["punkt", "punkt_tab"]
    for r in resources:
        try:
            nltk.data.find(f"tokenizers/{r}")
        except LookupError:
            print(f"[INFO] NLTK resource '{r}' not found. Downloading...")
            nltk.download(r)

# 실행 시점에 자동 실행
ensure_nltk_resources()

# ===== 본문 코드 =====
import re
from konlpy.tag import Okt
from nltk.tokenize import word_tokenize, sent_tokenize
from transformers import BertTokenizer

def tokenize_examples():
    print("===== (1) 영어 단어 토큰화 (NLTK) =====")
    text_en = "Natural Language Processing with Python is fun!"
    tokens_en = word_tokenize(text_en)
    print(tokens_en)

    print("\n===== (2) 영어 문장 분리 (NLTK) =====")
    text_en2 = "Hello world. This is a test. Let's tokenize sentences."
    sentences = sent_tokenize(text_en2)
    print(sentences)

    print("\n===== (3) 한국어 형태소 분석 (Okt) =====")
    text_ko = "자연어 처리는 재미있는 분야입니다."
    okt = Okt()
    tokens_ko = okt.morphs(text_ko)
    print(tokens_ko)

    print("\n===== (4) BERT 토크나이저 =====")
    tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
    text = "Transformers are amazing for NLP tasks!"
    tokens_bert = tokenizer.tokenize(text)
    print(tokens_bert)

if __name__ == "__main__":
    tokenize_examples()
