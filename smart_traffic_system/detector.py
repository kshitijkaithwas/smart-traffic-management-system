import cv2
import numpy as np

class Detector:
    def __init__(self):
        self.net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
        with open("coco.names", "r") as f:
            self.classes = f.read().splitlines()

        self.vehicle_classes = ["car", "truck", "bus", "motorbike"]

    def detect(self, frame):
        height, width, _ = frame.shape
        
        blob = cv2.dnn.blobFromImage(frame, 1/255, (416,416), swapRB=True)
        self.net.setInput(blob)

        layer_names = self.net.getUnconnectedOutLayersNames()
        outputs = self.net.forward(layer_names)

        boxes = []
        confidences = []
        class_ids = []

        for output in outputs:
            for detection in output:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]

                if confidence > 0.5:
                    label = self.classes[class_id]
                    if label in self.vehicle_classes:
                        center_x = int(detection[0]*width)
                        center_y = int(detection[1]*height)
                        w = int(detection[2]*width)
                        h = int(detection[3]*height)

                        x = int(center_x - w/2)
                        y = int(center_y - h/2)

                        boxes.append([x,y,w,h])
                        confidences.append(float(confidence))
                        class_ids.append(class_id)

        return boxes