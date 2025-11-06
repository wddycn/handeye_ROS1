# 1.需要额外安装 MoveIt! 相关依赖包
sudo apt-get update && sudo apt-get install -y \
  ros-noetic-moveit-commander \
  ros-noetic-moveit-visual-tools \
  ros-noetic-moveit-simple-controller-manager \
  ros-noetic-moveit-setup-assistant \
  ros-noetic-moveit-planners \
  ros-noetic-moveit-fake-controller-manager

# 2.安装大白相机的一些依赖
sudo apt-get update && sudo apt-get install -y \
  ros-noetic-rgbd-launch \
  ros-noetic-libuvc-camera \
  ros-noetic-libuvc-ros \
  libgoogle-glog-dev
# 2.1.添加权限
cd robot_arm_ws/src/OrbbecSDK_ROS1
chmod a+x ./script/99-obsensor-libusb.rules
cd script
sudo cp 99-obsensor-libusb.rules /etc/udev/rules.d/99-obsensor-libusb.rules
sudo udevadm control --reload && sudo udevadm trigger
# !!!如果报错，那就得重新安装这个功能包了
原始的功能包压缩包在我U盘里，没U盘就在百度网盘里下载：资料链接：https://pan.baidu.com/s/1uni-bs9rRyDsiMsIjTSYXA 提取码：19zh
但是需要添加我自己写的三个文件
launch文件夹里的yolo_get_3d_coordinate.launch
script文件夹里面的yolo_detect.py
script文件夹里面的yolo_get_3d_coordinate.py


# 3.从src里面寻找需要安装的依赖
cd robot_arm_ws/
rosdep install -i --from-path src --rosdistro noetic -y

sudo apt install ros-noetic-trac-ik-kinematics-plugin


# 4.安装yolo依赖
pip install ultralytics opencv-python rospkg
# 4.1再在终端输入即可添加路径
echo 'export PATH=$PATH:/home/ycn/.local/bin' >> ~/.bashrc
source ~/.bashrc


# 安装ros_control的依赖包
sudo apt install -y ros-noetic-moveit ros-noetic-moveit-ros-control-interface ros-noetic-ros-control ros-noetic-ros-controllers
sudo apt install -y ros-noetic-gazebo-ros-pkgs ros-noetic-gazebo-ros-control

# 安装手柄的控制消息功能包
sudo apt install ros-noetic-joy

# 将电脑设置为独显之后安装英伟达驱动
sudo apt update
sudo apt install -y nvidia-driver-570
sudo reboot
# 查看
lsmod | grep nvidia
nvidia-smi




