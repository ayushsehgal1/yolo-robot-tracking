import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import TwistStamped
from cv_bridge import CvBridge
import cv2
from ultralytics import YOLO
import math
import sys
import os


class YoloNode(Node):
    def __init__(self):
        super().__init__('yolo_node')

        self.create_subscription(Image, '/camera/image_raw', self.image_callback, 10)
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

        self.cmd_pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.control_loop)

        self.bridge = CvBridge()
        self.model = YOLO("yolov8n.pt")

        self.detected = False
        self.obstacle_detected = False

        self.obj_center_x = None
        self.frame_width = 640
        self.lidar_ranges = []

        # Object tracking
        self.tracked_objects = []
        self.next_id = 1

    # 🔥 YOLO + Distance + Stable ID
    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        self.frame_width = frame.shape[1]

        # 🔥 FULLY suppress YOLO terminal output
        stdout_backup = sys.stdout
        sys.stdout = open(os.devnull, 'w')
        results = self.model(frame)
        sys.stdout.close()
        sys.stdout = stdout_backup

        annotated_frame = frame.copy()

        self.detected = False
        self.obj_center_x = None

        if results[0].boxes is not None and len(results[0].boxes) > 0:

            best_box = None
            best_conf = 0

            for box in results[0].boxes:
                conf = float(box.conf[0])

                if conf < 0.3:
                    continue

                if conf > best_conf:
                    best_conf = conf
                    best_box = box

            if best_box is not None:
                self.detected = True

                x1, y1, x2, y2 = map(int, best_box.xyxy[0])
                center_x = int((x1 + x2) / 2)
                self.obj_center_x = center_x

                # Assign stable ID
                object_id = self.assign_id(center_x)
                object_name = f"object_{object_id}"

                # Get distance
                distance = self.get_distance_from_lidar(center_x)

                # Draw box
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

                label = f"{object_name} | {distance:.2f} m"

                cv2.putText(
                    annotated_frame,
                    label,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                self.get_logger().info(
                    f"{object_name} → Distance: {distance:.2f} m"
                )

        cv2.imshow("YOLO Detection", annotated_frame)
        cv2.waitKey(1)

    # 🔥 Stable ID assignment
    def assign_id(self, center_x):
        for obj_id, prev_x in self.tracked_objects:
            if abs(center_x - prev_x) < 50:
                return obj_id

        obj_id = self.next_id
        self.tracked_objects.append((obj_id, center_x))
        self.next_id += 1
        return obj_id

    # 🔥 Distance using LiDAR
    def get_distance_from_lidar(self, pixel_x):
        if len(self.lidar_ranges) == 0:
            return 0.0

        fov = 1.047
        angle = (pixel_x / self.frame_width - 0.5) * fov

        index = int((angle + math.pi) / (2 * math.pi) * len(self.lidar_ranges))
        index = max(0, min(index, len(self.lidar_ranges) - 1))

        distance = self.lidar_ranges[index]

        if math.isinf(distance) or distance == 0.0:
            return 0.0

        return distance

    def scan_callback(self, msg):
        self.lidar_ranges = msg.ranges

        front = msg.ranges[0:30] + msg.ranges[-30:]
        valid = [r for r in front if r > 0.0]

        if len(valid) > 0 and min(valid) < 0.5:
            self.obstacle_detected = True
        else:
            self.obstacle_detected = False

    def control_loop(self):
        msg = TwistStamped()

        if self.obstacle_detected:
            msg.twist.linear.x = 0.0
            msg.twist.angular.z = 0.8

        elif self.detected and self.obj_center_x is not None:

            frame_center = self.frame_width // 2
            error = self.obj_center_x - frame_center

            if abs(error) < 60:
                msg.twist.linear.x = 0.2

            elif error > 0:
                msg.twist.angular.z = -0.5

            else:
                msg.twist.angular.z = 0.5

        else:
            msg.twist.linear.x = 0.2

        self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = YoloNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
