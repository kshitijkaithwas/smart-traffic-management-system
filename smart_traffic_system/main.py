import cv2
from detector import Detector
from counter import Counter
from signal import SignalController

cap = cv2.VideoCapture("traffic.mp4")

detector = Detector()
counter = Counter()
signal = SignalController()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    boxes = detector.detect(frame)
    count = counter.update(boxes)

    signal_time, level = signal.get_signal_time(count)

    # Draw line
    cv2.line(frame, (0, counter.line_y), (800, counter.line_y), (0,255,0), 2)

    # Draw boxes
    for (x,y,w,h) in boxes:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)

    # Display info
    cv2.putText(frame, f"Count: {count}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.putText(frame, f"Traffic: {level}", (10,70),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)

    cv2.putText(frame, f"Signal Time: {signal_time}s", (10,110),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    cv2.imshow("Smart Traffic System", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()