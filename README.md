Real-Time Object Detection & Tracking using ROS2 + YOLO + Gazebo

Project Overview:-

This project demonstrates a robot simulation system that performs real-time object detection, tracking, and navigation using:

  ROS2 (Jazzy) for communication and control
  YOLOv8 for object detection
  Gazebo for simulation
  LiDAR sensor for obstacle avoidance and distance estimation

The robot detects objects in its environment, assigns them unique IDs (object_1, object_2, etc.), estimates their distance, and navigates accordingly.

Technologies Used:-

ROS2 (Jazzy)
YOLOv8 (Ultralytics)
Gazebo Simulation
OpenCV
Python

Features:-

Real-time object detection using YOLOv8
Object tracking with stable IDs (object_1, object_2, …)
Distance estimation using LiDAR
Obstacle avoidance behavior
Autonomous robot movement
Integration of vision + sensor data


Output:-

The system displays:
  Detected objects with bounding boxes
  Unique IDs (object_1, object_2, …)
  Distance from robot (in meters)

Terminal logs show:
  object_1 → Distance: 1.45 m
