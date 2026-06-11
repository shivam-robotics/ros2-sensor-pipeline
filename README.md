# ROS2 Sensor pipeline

A three-node ROS2 pipeline simulating a complete robot sensor processing system build with rclpy on Ubuntu 22.04 / ROS2 Humble

## Architecture

Node 1 (data_generator) -> /Data topic
Node 2 (data_processor) -> /Data_process topic
Node 3 (decision_node) -> /robot_command topic

## What each node does

**Node 1 - Sensor Publisher**
Simulates HC-SR04 ultrasonic sensor using Gaussian distribution centered at 50cm with noise and random spike injection. Publishes raw Float64 readings every second 

**Node 2 - Data Processor**
Subscribes to raw data , validating readings (2cm and 400cm range), maintain rolling window of last 10 valid readings, calculates average and publishes iltered Float64 value.

**Node 3 - Decision Maker**
Subscribes to filtered data and makes robot navigation decisions:
-Below 20cm -> STOP
-In between 20 cm and 50cm -> SLOW DOWN
-Above 50cm -> GO
Publishes String decisions on /robot_command topic.

## How to build and run

# Build
cd~/ros2_ws
colcon build
source install/setup.bash

# Run all three nodes with one command
ros2 launch noders work.launch.py

# Monitor decisions 
ros2 topic echo /robot_command

## Skills demonstrated
ROS2 Humble , rclpy , Python OOP , publisher/subsciber pattern , topic communication , launch files , sensor data processing , rolling window filtering , Ubuntu 22.04
