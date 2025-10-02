text = "안녕하세요"
encoded = text.encode("utf-8")                    # UTF-8로 인코딩
decoded = encoded.decode("utf-8")                 # 다시 디코딩

print(encoded)                                    # b'\xec\x95\x88\xeb\x85\x95...'
print(decoded)                                    # '안녕하세요'