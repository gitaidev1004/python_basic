# 문자열 인덱싱
text = "Hello"
print(text[0])                                    # 'H' (앞에서 첫 번째 문자)
print(text[-1])                                   # 'o' (뒤에서 첫 번째 문자)

# 문자열 슬라이싱
text = "Hello, World!"
print(text[0:5])                                   # 'Hello' (0~4번째 문자)
print(text[:5])                                    # 'Hello' (처음부터 5번째 문자까지)
print(text[7:])                                    # 'World!' (7번째부터 끝까지)
print(text[::2])                                   # 'Hlo ol!' (2칸씩 건너뛰기)
print(text[::-1])                                  # '!dlroW ,olleH' (문자열 뒤집기)