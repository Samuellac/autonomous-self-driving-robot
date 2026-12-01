#include "bumperbot_utils/simple_trajectory_display.hpp"
using std::placeholders::_1;


SimpleTrajectoryDisplay::SimpleTrajectoryDisplay(const std::string& name): Node(name){

    odom_sub_ = create_subscription<nav_msgs::msg::Odometry>("/bumperbot_controller/odom", 10, std::bind(&SimpleTrajectoryDisplay::trajectCallback, this, _1));
    odom_traject_pub_ = create_publisher<nav_msgs::msg::Path>("/bumperbot_controller/trajectory", 10);

}


void SimpleTrajectoryDisplay::trajectCallback(const nav_msgs::msg::Odometry &msg)
{
    geometry_msgs::msg::PoseStamped pose_msg_;
    pose_msg_.header = msg.header;
    pose_msg_.pose = msg.pose.pose;

    // Update the path header
    path_msg_.header.frame_id = msg.header.frame_id;

    // Append the new pose to the trajectory
    path_msg_.poses.push_back(pose_msg_);

    // Publish the entire trajectory
    odom_traject_pub_->publish(path_msg_);
}


int main(int argc, char* argv[])
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<SimpleTrajectoryDisplay>("simple_trajectory_display");
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}

