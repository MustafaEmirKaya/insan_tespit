import cv2
import mediapipe as mp
import time

mpPose = mp.tasks.vision
pose = mpPose.PoseLandmarker.create_from_options(mpPose.PoseLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path="pose_landmarker_lite.task")))

mpDraw = mp.tasks.vision.drawing_utils

cap = cv2.VideoCapture("video3.mp4")
# cap = cv2.VideoCapture(0)

pTime = 0

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = pose.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB))
    print(results.pose_landmarks)
    
    if results.pose_landmarks:
        mpDraw.draw_landmarks(img, results.pose_landmarks[0], mpPose.PoseLandmarksConnections.POSE_LANDMARKS)
        
        for id, lm in enumerate(results.pose_landmarks[0]):
            h, w, _ = img.shape
            cx, cy = int(lm.x*w), int(lm.y*h)
            
            if id == 13:
                cv2.circle(img, (cx, cy), 5, (255,0,0),cv2.FILLED)
    
    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime    
    
    cv2.putText(img, "FPS: "+str(int(fps)), (10,65), cv2.FONT_HERSHEY_PLAIN, 2, (255,0,0), 2)
    
    cv2.imshow("img", img)
    
    if cv2.waitKey(1) & 0XFF == ord("q"):
        cv2.destroyAllWindows()
        cap.release()