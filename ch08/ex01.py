import re
from konlpy.tag import Okt

# 형태소 분석기 초기화
okt = Okt()

# 불용어 사전
stop_words = ["이", "가", "는", "을", "를", "에", "의", "도", "로"]

# 전처리 함수 정의
def preprocess_text(text):
    # 1. 소문자 변환
    text = text.lower()

    # 2. 특수문자 및 숫자 제거
    text = re.sub(r"[^가-힣a-zA-Z\s]", "", text)

    # 3. 공백 정리
    text = " ".join(text.split())

    # 4. 형태소 분석
    words = okt.morphs(text)

    # 5. 불용어 제거
    words = [word for word in words if word not in stop_words]

    # 6. 정규화 (동의어 통일)
    synonyms = {"자연어 처리": "NLP", "기계 학습": "ML"}
    for key, value in synonyms.items():
        text = text.replace(key, value)

    return " ".join(words)


if __name__ == "__main__":
    sample_text = "자연어 처리는 NLP의 핵심 기술이며, 2025년에도 중요합니다! 파이썬은 정말 강력하죠 ^^"
    print("원문:", sample_text)
    cleaned = preprocess_text(sample_text)
    print("전처리 결과:", cleaned)
