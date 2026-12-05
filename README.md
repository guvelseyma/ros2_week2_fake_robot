# ROS 2 Fake Robot with Custom Message and Services

A ROS 2 robot simulation project developed using Python and `rclpy`.

## Project Overview

This project implements a simulated robot system using ROS 2 Humble. It demonstrates communication between nodes through custom messages, topics, and services.

The simulated robot publishes its current status periodically, including its battery level and speed. A separate monitor node tracks the battery level and generates warnings when it drops below 20%. The robot also provides services for controlling its speed limit and resetting its battery level.

## Features

- Custom ROS 2 message and service definitions
- Periodic robot status publishing at 1 Hz
- Battery level simulation with automatic decrease
- Publisher-subscriber communication
- Low battery monitoring and warning system
- Speed limit validation (0–2.0 m/s)
- Battery reset service
- Asynchronous service communication using `call_async()`

## Packages

**1. my_interfaces**

An `ament_cmake` package created to define custom ROS 2 interfaces.

- `RobotStatus.msg`: Defines the information published by the robot.
- `SetSpeedLimit.srv`: Defines the request and response structure for speed limit control.

**2. fake_robot_project**

An `ament_python` package containing the three ROS 2 nodes:

- `fake_robot`
- `monitor`
- `client`

## Nodes

**1. fake_robot**

Simulates the robot and manages its internal state.

- Publishes `RobotStatus` messages to `/robot_status` at 1 Hz.
- Decreases the battery level by 1% every second.
- Provides the `/set_speed_limit` service to update the speed limit.
- Accepts speed limits between 0 and 2.0 m/s.
- Returns `success=false` with an explanatory message for invalid speed limits.
- Provides the `/reset_battery` service to restore the battery level to 100%.

**2. monitor**

Monitors the robot's status by subscribing to `/robot_status`.

- Receives `RobotStatus` messages from the fake robot.
- Checks the battery level whenever a new message arrives.
- Logs a warning when the battery level falls below 20%.

**3. client**

Demonstrates asynchronous service communication in ROS 2.

- Waits for the `/reset_battery` service using `wait_for_service()`.
- Sends a service request using `call_async()`.
- Processes the response through a callback function.
- Logs the result of the service request.

## Custom Interfaces

**1. RobotStatus.msg**

Defines the robot's status information:

| **Field** | **Type** | **Description** |
| --------- | -------- | --------------- |
| `name` | `string` | Robot name |
| `battery` | `float32` | Current battery level |
| `speed` | `float32` | Current robot speed |
| `emergency_stop` | `bool` | Emergency stop status |
| `stamp` | `builtin_interfaces/Time` | Message timestamp |

**2. SetSpeedLimit.srv**

Defines the speed limit service.

- Request: `float32 limit` – The requested speed limit.
- Response: `bool success` – Indicates whether the request was accepted.
- Response: `string message` – Provides information about the operation result.

## Topics

| **Topic** | **Message Type** | **Description** |
| --------- | ---------------- | --------------- |
| `/robot_status` | `my_interfaces/msg/RobotStatus` | Publishes the robot's current status, including battery level and speed. |

## Services

| **Service** | **Service Type** | **Description** |
| ----------- | ---------------- | --------------- |
| `/set_speed_limit` | `my_interfaces/srv/SetSpeedLimit` | Updates the robot's speed limit if the requested value is between 0 and 2.0 m/s. |
| `/reset_battery` | `std_srvs/srv/Trigger` | Resets the robot's battery level to 100%. |

## Requirements

- ROS 2 Humble
- Python 3
- `rclpy`
- `std_srvs`
- `colcon`

## Build and Run

Clone the repository into your ROS 2 workspace:

```bash
cd ~/ros2_ws/src
git clone https://github.com/guvelseyma/ros2_week2_fake_robot.git
```

Build the workspace:

```bash
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

Run the fake robot:

```bash
ros2 run fake_robot_project fake_robot
```

Run the monitor in another terminal:

```bash
ros2 run fake_robot_project monitor
```

Run the client in another terminal:

```bash
ros2 run fake_robot_project client
```

## Monitoring

List available topics:

```bash
ros2 topic list
```

Monitor robot status:

```bash
ros2 topic echo /robot_status
```

Check topic information:

```bash
ros2 topic info /robot_status
```

Inspect custom interfaces:

```bash
ros2 interface show my_interfaces/msg/RobotStatus
ros2 interface show my_interfaces/srv/SetSpeedLimit
```

## Service Testing

Set a valid speed limit:

```bash
ros2 service call /set_speed_limit my_interfaces/srv/SetSpeedLimit "{limit: 1.5}"
```

Test an invalid speed limit:

```bash
ros2 service call /set_speed_limit my_interfaces/srv/SetSpeedLimit "{limit: 2.5}"
```

Reset the battery:

```bash
ros2 service call /reset_battery std_srvs/srv/Trigger "{}"
```

## Screenshots

The `screenshots/` directory contains terminal outputs demonstrating:

- Custom message interface definition
- Custom service interface definition
- Invalid speed limit response
- Monitor low battery warning
- Battery reset service response


## Deadlock

A deadlock can occur when one service waits for another service's response and both services cannot continue working.

## Author

Şeyma Güvel

Software Engineering Student

Developed as a ROS 2 learning project.
