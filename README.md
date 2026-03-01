# Real-Time Lane & Object Detection
Developed by **Melivn Antony**

This project performs real-time lane detection using OpenCV and object detection using YOLOv5.

## 🚀 How to Run

### 1. Requirements
Ensure you have Python 3 installed and then install the following:
```powershell
py -m pip install -r yolov5/requirements.txt
py -m pip install setuptools==69.5.1
```

### 2. Execution
Process the lane detection first:
```powershell
py lane.py
```

Then run the YOLOv5 object detector on the resulting file:
```powershell
py yolov5/detect.py --source ./lines_whatsapp.avi --weights yolov5/yolov5s.pt --view-img
```

## 🎥 Project Features
- **Dynamic Lane Detection**: Automatic ROI selection based on video resolution.
- **Green Highlights**: Lanes marked clearly for easier visualization.
- **Real-Time FPS Performance**: Optimized for local PC execution.
- **Integrated YOLOv5**: Detects cars, trucks, and persons alongside lanes.

---
© 2026 Melivn Antony
