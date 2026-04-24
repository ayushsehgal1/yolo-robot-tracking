# 🚀 Real-Time Object Detection & Tracking using ROS2 + YOLO + Gazebo

## 📌 Project Overview

This project demonstrates a **robot simulation system** that performs real-time **object detection, tracking, and navigation**.

The system integrates:

* **ROS2 (Jazzy)** for communication and control
* **YOLOv8** for object detection
* **Gazebo** for simulation
* **LiDAR sensor** for obstacle avoidance and distance estimation

The robot detects objects, assigns them unique IDs (`object_1`, `object_2`, etc.), calculates their distance, and moves accordingly.

---

## 🛠️ Technologies Used

* ROS2 (Jazzy)
* YOLOv8 (Ultralytics)
* Gazebo Simulation
* OpenCV
* Python

---

## ⚙️ Features

* ✅ Real-time object detection using YOLOv8
* ✅ Object tracking with stable IDs (object_1, object_2, …)
* ✅ Distance estimation using LiDAR
* ✅ Obstacle avoidance behavior
* ✅ Autonomous robot movement
* ✅ Integration of vision + sensor data

---

## 🧠 System Architecture

```
Camera → YOLO Detection → Object Tracking → Distance Estimation (LiDAR)
                                      ↓
                               Control Logic
                                      ↓
                               Robot Movement
```

---

## 📂 Project Structure

```
yolo-robot-tracking/
 ├── src/
 │    └── yolo_tracking/
 │         ├── yolo_tracking/
 │         │    └── yolo_node.py
 │         ├── package.xml
 │         ├── setup.py
 │         ├── setup.cfg
 │         └── resource/
 ├── README.md
 └── .gitignore
```

---

## 📊 Output

* Detected objects with bounding boxes
* Unique IDs (object_1, object_2, …)
* Distance from robot (in meters)

Example:

```
object_1 → Distance: 1.45 m
```

---

## 👥 Members

* Ayush Sehgal (SRN: PES1UG23CS127)
* Tanisha Mangal (SRN: PES1UG23CS634)
* Utkarsh Vats (SRN: PES1UG23CS661)
* V. Pooja Reddy (SRN: PES1UG23CS663
