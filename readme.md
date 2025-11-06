# 仅启动moveit机械臂规划
roslaunch robot_arm_moveit_config demo.launch



# 启动仿真moveit机械臂规划
# 启动大然机械臂
cd robot_arm_ws/src/DrEmpower_can/
./DrEmpower_can.sh 
# 另开终端启动moveit规划
roslaunch robot_arm_moveit_config demo_gazebo.launch 



# 启动大然（实物）moveit机械臂规划
roslaunch robot_arm_moveit_config real_robot_moveit.launch



# 大白双目深度相机获取目标三维坐标
roslaunch orbbec_camera yolo_get_3d_coordinate.launch



# 代码控制moveit规划
rosrun code_control moveit_ik_demo.py 
rosrun code_control moveit_fk_demo.py 
rosrun code_control moveit_cartesian_demo.py 
rosrun code_control moveit_control.py # 可以先看规划路径，选择是否执行



# 夹爪张开60度/夹爪闭合夹取（力矩控制）
rosrun DrEmpower_can gripper_open_node.py 
rosrun DrEmpower_can gripper_grasp_node.py 



