import cv2
import mediapipe as mp

class DetectHand():
    def __init__(self, mode=False, Num_hands=2, Cmplxt=1, DtctConf_min=0.5, TrckConf_min=0.5):
        self.mode = mode
        self.max_num_hands = Num_hands
        self.model_complexity = Cmplxt
        self.min_detection_confidence = DtctConf_min
        self.min_tracking_confidence = TrckConf_min
        self.tipID = [4, 8, 12, 16, 20]

        self.MPhands = mp.solutions.hands
        self.hands = self.MPhands.Hands(
            self.mode,
            self.max_num_hands,
            self.model_complexity,
            self.min_detection_confidence,
            self.min_tracking_confidence
        )
        self.MPdraw = mp.solutions.drawing_utils

    def FindHand(self, Img, draw=True):
        ImgRGB = cv2.cvtColor(Img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(ImgRGB)
        if self.results.multi_hand_landmarks:
            for handlms in self.results.multi_hand_landmarks:
                if draw:
                    self.MPdraw.draw_landmarks(Img, handlms, self.MPhands.HAND_CONNECTIONS)
        return Img

    def FindPos(self, Img, HandNo=0, draw=True):
        self.lmlist = []
        if self.results.multi_hand_landmarks:
            TheHand = self.results.multi_hand_landmarks[HandNo]
            for Id, lm in enumerate(TheHand.landmark):
                ht, wd, ch = Img.shape
                cx, cy = int(lm.x * wd), int(lm.y * ht)
                self.lmlist.append([Id, cx, cy])
                if draw:
                    cv2.circle(Img, (cx, cy), 7, (255, 0, 0), cv2.FILLED)
        return self.lmlist
