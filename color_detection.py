import cv2
import numpy as np

# Color presets (HSV ranges)
COLOR_PRESETS = {
    "blue":   ([94,  80,   2],   [126, 255, 255]),
    "green":  ([36,  50,  70],   [89,  255, 255]),
    "red":    ([0,   120,  70],  [10,  255, 255]),
    "yellow": ([20,  100, 100],  [30,  255, 255]),
    "orange": ([10,  100, 100],  [20,  255, 255]),
    "purple": ([129, 50,   70],  [158, 255, 255]),
    "pink":   ([140, 50,  180],  [170, 255, 255]),
    "white":  ([0,   0,   230],  [179, 18,  255]),
    "black":  ([0,   0,     0],  [179, 255,  50]),
}

def nothing(x):
    pass

def create_trackbars():
    cv2.namedWindow("Controls")
    cv2.createTrackbar("H Min", "Controls", 0,   179, nothing)
    cv2.createTrackbar("H Max", "Controls", 179, 179, nothing)
    cv2.createTrackbar("S Min", "Controls", 0,   255, nothing)
    cv2.createTrackbar("S Max", "Controls", 255, 255, nothing)
    cv2.createTrackbar("V Min", "Controls", 0,   255, nothing)
    cv2.createTrackbar("V Max", "Controls", 255, 255, nothing)

def set_trackbars(lower, upper):
    cv2.setTrackbarPos("H Min", "Controls", lower[0])
    cv2.setTrackbarPos("H Max", "Controls", upper[0])
    cv2.setTrackbarPos("S Min", "Controls", lower[1])
    cv2.setTrackbarPos("S Max", "Controls", upper[1])
    cv2.setTrackbarPos("V Min", "Controls", lower[2])
    cv2.setTrackbarPos("V Max", "Controls", upper[2])

def get_trackbar_values():
    h_min = cv2.getTrackbarPos("H Min", "Controls")
    h_max = cv2.getTrackbarPos("H Max", "Controls")
    s_min = cv2.getTrackbarPos("S Min", "Controls")
    s_max = cv2.getTrackbarPos("S Max", "Controls")
    v_min = cv2.getTrackbarPos("V Min", "Controls")
    v_max = cv2.getTrackbarPos("V Max", "Controls")
    return np.array([h_min, s_min, v_min]), np.array([h_max, s_max, v_max])

def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    create_trackbars()
    current_color = "blue"
    lower, upper = COLOR_PRESETS[current_color]
    set_trackbars(lower, upper)

    key_map = {
        ord('b'): "blue",
        ord('g'): "green",
        ord('r'): "red",
        ord('y'): "yellow",
        ord('o'): "orange",
        ord('p'): "purple",
        ord('k'): "pink",
        ord('w'): "white",
        ord('n'): "black",
    }

    print("Keys: b=blue g=green r=red y=yellow o=orange p=purple k=pink w=white n=black")
    print("Press 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower, upper = get_trackbar_values()
        mask = cv2.inRange(hsv_frame, lower, upper)

        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)

        result = cv2.bitwise_and(frame, frame, mask=mask)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            if cv2.contourArea(cnt) > 1000:
                x, y, w, h = cv2.boundingRect(cnt)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, current_color, (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"Detecting: {current_color}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        cv2.imshow("Frame", frame)
        cv2.imshow("Mask", mask)
        cv2.imshow("Result", result)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key in key_map:
            current_color = key_map[key]
            lower, upper = COLOR_PRESETS[current_color]
            set_trackbars(lower, upper)
            print(f"Switched to: {current_color}")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()