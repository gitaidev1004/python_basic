import requests

# 다운로드 함수
def download_file(url, filename):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        print(f"{filename} 다운로드 완료!")
    else:
        print(f"{filename} 다운로드 실패, 상태 코드: {response.status_code}")

# 샘플 이미지 URL
image_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
image_file = "sample.jpg"

# 샘플 비디오 URL
video_url = "https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4"
video_file = "video.mp4"

# 다운로드 실행
download_file(image_url, image_file)
download_file(video_url, video_file)