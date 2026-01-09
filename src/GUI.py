import cv2
from pynput.mouse import Controller, Button
import pyautogui
import HndTrck as Ht
import time
import numpy as np

time.sleep(3)
Cpt = cv2.VideoCapture(0)
Cpt.set(3, 640)
Cpt.set(4, 360)

mouse = Controller()
screen_width, screen_height = pyautogui.size()

Hand = Ht.DetectHand(Num_hands=1)

smooth_factor = 5
prev_points = []
is_holding = False

# Use middle finger for click
click_finger_1 = 8   # Index fingertip
click_finger_2 = 12  # Middle fingertip
pinch_threshold = 20  # You can fine-tune this

def smooth_coordinates(x, y):
    prev_points.append((x, y))
    if len(prev_points) > smooth_factor:
        prev_points.pop(0)
    avg_x = int(np.mean([p[0] for p in prev_points]))
    avg_y = int(np.mean([p[1] for p in prev_points]))
    return avg_x, avg_y

while True:
    success, Img = Cpt.read()
    Img = cv2.flip(Img, 1)
    Img = Hand.FindHand(Img)
    Lms = Hand.FindPos(Img, draw=False)

    if len(Lms) != 0:
        # Coordinates for cursor (index)
        ix, iy = Lms[8][1], Lms[8][2]

        # Coordinates for click detection (index + middle)
        fx1, fy1 = Lms[click_finger_1][1], Lms[click_finger_1][2]
        fx2, fy2 = Lms[click_finger_2][1], Lms[click_finger_2][2]

        screen_x = int(screen_width / 640 * ix)
        screen_y = int(screen_height / 360 * iy)
        smooth_x, smooth_y = smooth_coordinates(screen_x, screen_y)
        mouse.position = (smooth_x, smooth_y)

        # Distance between index and middle fingertips
        distance = ((fx1 - fx2) ** 2 + (fy1 - fy2) ** 2) ** 0.5

        if distance < pinch_threshold:
            if not is_holding:
                mouse.press(Button.left)
                is_holding = True
        else:
            if is_holding:
                mouse.release(Button.left)
                is_holding = False

    cv2.imshow("Output", Img)
    if cv2.waitKey(1) & 0xFF == ord('p'):
        break

Cpt.release()
cv2.destroyAllWindows()
