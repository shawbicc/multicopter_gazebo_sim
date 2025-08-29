# Installation Instructions for `multicopter_gazebo_sim`

## Prerequisites
Ensure you have the following installed:
- ROS 2 (Humble or later)
- Gazebo Fortress (compatible with your ROS 2 version)
- Colcon build tools

## Installation Steps
1. Clone the repository in the `src` directory of your ROS2 workspace. For example, if you have a workspace in `~/gazebo_ws/` directory:
    ```bash
    cd ~/gazebo_ws/src
    git clone https://github.com/your-repo/multicopter_gazebo_sim.git
    ```

2. Build the workspace:
    ```bash
    cd ~/gazebo_ws
    colcon build
    ```

3. Source the workspace:
    ```bash
    source ~/gazebo_ws/install/setup.bash
    ```

## Running the Launch Script
To run the simulation, use the following command:
```bash
ros2 launch multicopter_gazebo_sim hexacopter_teleop.launch.py
```
This will open:
- An Ignition Gazebo simulation of a hexacopter
- A camera preview window from the onboard camera
- A keyboard control window. Note that the keyboard control window should be in focus to control the drone.

Press the Play button at the lower left corner of the Ignition window to start the simulation.