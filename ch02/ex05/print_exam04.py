# end 옵션
print("안녕하세요", end=" ")
print("반갑습니다!")                                # 출력: 안녕하세요 반갑습니다!
print("1", end="-")
print("2", end="-")
print("3")                                          # 출력: 1-2-3

# sep 옵션
print("2025", "03", "20", sep="-")                  # 출력: 2025-03-20
print("apple", "banana", "cherry", sep=", ")        # 출력: apple, banana, cherry