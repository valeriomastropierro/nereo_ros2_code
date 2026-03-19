#ifndef THRUSTER_PUB_HPP
#define THRUSTER_PUB_HPP

#include "rclcpp/rclcpp.hpp"
#include "diagnostic_msgs/msg/diagnostic_array.hpp"
#include "diagnostic_msgs/msg/diagnostic_status.hpp"

class PublisherThruster : public rclcpp::Node
{
public:
    PublisherThruster();

private:
    void timer_callback();

    // Publisher per la diagnostica
    rclcpp::Publisher<diagnostic_msgs::msg::DiagnosticArray>::SharedPtr diagnostic_publisher_;
    
    // Timer per il loop di pubblicazione
    rclcpp::TimerBase::SharedPtr timer_;
    
    // Messaggio che conterrà la diagnostica
    diagnostic_msgs::msg::DiagnosticArray diagnostic_message;
};

#endif // THRUSTER_PUB_HPP