#include "nereo_sensors_pkg/thrusterPub.hpp"

using namespace std::chrono_literals;

// MAIN FUNCTION
int main(int argc, char const *argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PublisherThruster>());
    rclcpp::shutdown();
    return 0;
}

// COSTRUTTORE DEL NODO
PublisherThruster::PublisherThruster() : Node("thruster_publisher")
{
    // Creazione del publisher sul topic 'thruster_diagnostic'
    diagnostic_publisher_ = this->create_publisher<diagnostic_msgs::msg::DiagnosticArray>("thruster_diagnostic", 10);
    RCLCPP_INFO(this->get_logger(), "Thruster Publisher created");
    
    // Creazione del timer (es. controlla lo stato ogni 500ms)
    timer_ = this->create_wall_timer(500ms, std::bind(&PublisherThruster::timer_callback, this));
    RCLCPP_INFO(this->get_logger(), "Timer created");
}

// CALLBACK DEL TIMER (Qui leggi e pubblichi lo stato dei motori)
void PublisherThruster::timer_callback()
{
    diagnostic_message.header.stamp = this->get_clock()->now();
    diagnostic_message.header.frame_id = "Thruster Diagnostic";
    
    // Svuotiamo lo status precedente per evitare che si accumulino
    diagnostic_message.status.clear(); 

    diagnostic_msgs::msg::DiagnosticStatus diagnostic_status = diagnostic_msgs::msg::DiagnosticStatus();

    // ========================================================================
    // TODO: INSERISCI QUI LA TUA LOGICA PER LEGGERE IL VERO STATO DEI MOTORI
    // Ad esempio: lettura I2C, controllo assorbimento corrente, ecc.
    // Per ora mettiamo un flag finto a scopo dimostrativo.
    // ========================================================================
    int has_error = 0; 

    if (has_error)
    {
        diagnostic_status.level = diagnostic_msgs::msg::DiagnosticStatus::ERROR;
        diagnostic_status.name = "Thruster Controller";
        diagnostic_status.message = "Error while communicating with ESC / Thruster offline";
        RCLCPP_WARN(this->get_logger(), "Errore rilevato sui Thruster.");
    }
    else 
    {
        diagnostic_status.level = diagnostic_msgs::msg::DiagnosticStatus::OK;
        diagnostic_status.name = "Thruster Controller";
        diagnostic_status.message = "All thrusters operational";
    }

    // Aggiungi lo status al messaggio array e pubblica
    diagnostic_message.status.push_back(diagnostic_status);
    diagnostic_publisher_->publish(diagnostic_message);
}