import cv2

camera = cv2.videoCapture(0)

while True:
    ret, frame = camera.read

    cv2.rectangle(frame(100,100),(300,300),(0,255,0),2)

    cv2.putText(frame,"object",(100,90),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0), 2)

    cv2.imshow("Object Detection", frame)

    if cv2.waitKey(1) == ord('q'):
        break
camera.release()
cv2.destroyAllWindows()