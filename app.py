from flask import Flask, render_template, request, jsonify
import cv2
import mediapipe as mp
import numpy as np
import base64
import math
import os

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

app = Flask(__name__)

def interp(val, in_min, in_max, out_min, out_max):
    if in_max - in_min == 0:
        return out_min
    result = out_min + (val - in_min) / (in_max - in_min) * (out_max - out_min)
    return max(min(result, out_max), out_min)

def isHandOpen(handLms):
    fingers = [(8, 6), (12, 10), (16, 14), (20, 18)]
    openCount = 0
    for tip, pip in fingers:
        if handLms.landmark[tip].y < handLms.landmark[pip].y:
            openCount += 1
    return openCount == 4

class HandTrackingDynamic:
    def __init__(self, mode=False, maxHands=2, detectionCon=0.5, trackCon=0.5):
        self.handsMp = mp.solutions.hands
        self.hands = self.handsMp.Hands(max_num_hands=maxHands,
                                        min_detection_confidence=detectionCon,
                                        min_tracking_confidence=trackCon)
        self.tipIds = [4, 8]

    def processFrame(self, frame):
        h, w = frame.shape[:2]
        diag = math.hypot(w, h)
        left_min = 0.025 * diag    
        left_max = 0.1875 * diag   
        right_min = 0.025 * diag
        right_max = 0.1875 * diag  
        vol_min = 0.05 * diag
        vol_max = 0.5 * diag

        imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(imgRGB)

        speed = None
        frequency = None
        volume = None
        left_coords = None
        right_coords = None
        leftOpen = False
        rightOpen = False

        if results.multi_hand_landmarks and results.multi_handedness:
            for handLms, handInfo in zip(results.multi_hand_landmarks, results.multi_handedness):
                handedness = handInfo.classification[0].label  # "Left" or "Right"
                lm4 = handLms.landmark[self.tipIds[0]]
                lm8 = handLms.landmark[self.tipIds[1]]
                x4, y4 = int(lm4.x * w), int(lm4.y * h)
                x8, y8 = int(lm8.x * w), int(lm8.y * h)
                distance = math.hypot(x8 - x4, y8 - y4)
                if handedness == "Left":
                    speed = interp(distance, left_min, left_max, 0.1, 2)
                    left_coords = {"x4": x4, "y4": y4, "x8": x8, "y8": y8}
                    leftOpen = isHandOpen(handLms)
                elif handedness == "Right":
                    frequency = interp(distance, right_min, right_max, 50, 600)
                    right_coords = {"x4": x4, "y4": y4, "x8": x8, "y8": y8}
                    rightOpen = isHandOpen(handLms)
            if left_coords and right_coords:
                vol_distance = math.hypot(right_coords["x8"] - left_coords["x8"],
                                          right_coords["y8"] - left_coords["y8"])
                volume = interp(vol_distance, vol_min, vol_max, 0, 10)
        return speed, frequency, volume, left_coords, right_coords, leftOpen, rightOpen

detector = HandTrackingDynamic()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_frame', methods=['POST'])
def process_frame():
    data = request.get_json()
    img_data = data['image']
    header, encoded = img_data.split(',', 1)
    nparr = np.frombuffer(base64.b64decode(encoded), np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    speed, frequency, volume, left_coords, right_coords, leftOpen, rightOpen = detector.processFrame(img)
    return jsonify({
        'speed': speed if speed is not None else -1,
        'frequency': frequency if frequency is not None else -1,
        'volume': volume if volume is not None else -1,
        'left': left_coords if left_coords is not None else {},
        'right': right_coords if right_coords is not None else {},
        'leftOpen': leftOpen,
        'rightOpen': rightOpen
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
