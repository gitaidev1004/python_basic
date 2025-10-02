def write_file():
    try:
        with open("example.txt", "w") as file:
            file.write("첫 번째 줄 작성\n")
            file.writelines(["두 번째 줄\n", "세 번째 줄\n"])
        print("파일 쓰기 완료")
    except Exception as e:
        print("파일 쓰기 중 오류:", e)

def append_file():
    try:
        with open("example.txt", "a") as file:
            file.write("추가된 내용입니다.\n")
        print("파일에 추가 완료")
    except Exception as e:
        print("파일 추가 중 오류:", e)

def read_file_all():
    try:
        with open("example.txt", "r") as file:
            content = file.read()
            print("전체 읽기:\n", content)
    except FileNotFoundError:
        print("파일이 존재하지 않습니다.")

def read_file_line():
    try:
        with open("example.txt", "r") as file:
            print("한 줄씩 읽기:")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("파일이 존재하지 않습니다.")

def read_file_list():
    try:
        with open("example.txt", "r") as file:
            lines = file.readlines()
            print("리스트로 읽기:", lines)
    except FileNotFoundError:
        print("파일이 존재하지 않습니다.")

# 실행 예시
write_file()
append_file()
read_file_all()
read_file_line()
read_file_list()