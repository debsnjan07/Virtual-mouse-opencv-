import cv2
import mediapipe as mp 
import  pyautogui

disp = cv2.VideoCapture(0)
hands_ditect = mp.solutions.hands.Hands()
drawing_utils = mp.solutions.drawing_utils

while True:
    
    ret, frame = disp.read()
    frame = cv2.flip(frame , 1)
    frame_height,frame_width,ret = frame.shape
    screen_height,screen_width = pyautogui.size()
    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    output = hands_ditect.process(rgb_frame)
    hands = output.multi_hand_landmarks
    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(frame,hand)
            landmarks = hand.landmark
            for id , landmark in enumerate(landmarks):
                 x = int(landmark.x*frame_width)
                 y = int(landmark.y*frame_height)
                 
                 if id == 4:
                    cv2.circle(img=frame, center=(x,y), radius=10, color=(0, 255, 255))
                    index_x = int(screen_width/frame_width*x)
                    index_y = int(screen_height/frame_height*y)
                    print(index_x,index_y)
                    if index_x & index_y > 500 :
                        pyautogui.scroll(10,index_x)
                    elif index_y & index_x < 500:
                         pyautogui.scroll(-10,index_x)
                    else:
                        break
                if id == 8:
                    cv2.circle(img=frame, center=(x,y), radius=10, color=(0, 255, 255))
                    thumb_x = int(screen_width/frame_width*x)
                    thumb_y = int(screen_height/frame_height*y)
                    #print(index_x,index_y)
                    #if abs(index_x-thumb_x)<= 20:
                    pyautogui.moveTo(thumb_x, thumb_y)
    cv2.imshow('Virtual Mouse', frame)
    if cv2.waitKey(1) & 0xFF == ord('q') :
        break 
    

    