import cv2

# (1) 이미지 읽기
img = cv2.imread('sample.jpg')
cv2.imshow("Original", img)
cv2.waitKey(500)

# (2) 이미지 변환
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
resized = cv2.resize(img, (200, 200))
cropped = img[50:250, 50:250]

# (3) 필터링
blurred = cv2.GaussianBlur(img, (5, 5), 0)
edges = cv2.Canny(gray, 100, 200)

# (4) 도형 그리기
cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), 2)
cv2.circle(img, (300, 300), 50, (255, 0, 0), 3)
cv2.line(img, (0, 0), (400, 400), (0, 0, 255), 5)

# (5) 비디오 처리 (실시간 웹캠, 'q' 종료)
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret: break
    cv2.imshow("Video Stream", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

# (6) 얼굴 인식
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
faces = face_cascade.detectMultiScale(gray, 1.1, 5)
for (x,y,w,h) in faces:
    cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)

# (7) 저장
cv2.imwrite("processed.jpg", img)

# (8) 핸즈 온 실시간 작업 - 움직임 감지
cap = cv2.VideoCapture(0)
fgbg = cv2.createBackgroundSubtractorMOG2()
while True:
    ret, frame = cap.read()
    if not ret: break
    fgmask = fgbg.apply(frame)
    cv2.imshow("Motion Detection", fgmask)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

# (9) 텍스트 삽입
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(img, "Hello OpenCV", (50, 50), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
cv2.imshow("Text", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
