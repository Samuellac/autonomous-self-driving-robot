#ifndef SIMPLE_TRAJECTORY_HPP
#define SIMPLE_TRAJECTORY_HPP

#include <rclcpp/rclcpp.hpp>
#include <nav_msgs/msg/path.hpp>
#include <nav_msgs/msg/odometry.hpp>
#include <geometry_msgs/msg/pose_stamped.hpp>


class SimpleTrajectoryDisplay : public rclcpp::Node
{
public:
    SimpleTrajectoryDisplay(const std::string &name);

private:

    rclcpp::Subscription<nav_msgs::msg::Odometry>::SharedPtr odom_sub_;
    rclcpp::Publisher<nav_msgs::msg::Path>::SharedPtr odom_traject_pub_;

    nav_msgs::msg::Path path_msg_;

    void trajectCallback(const nav_msgs::msg::Odometry &msg);

};

#endif