## About the Project
This project was developed as my final year B.Sc. thesis.  
It is a **Traffic Light Fault Reporting System** designed to minimize traffic congestion and accidents caused by faulty traffic signals.

- **Hardware used**: Raspberry Pi, INA219 current sensor, MPU6050 accelerometer/gyroscope, LEDs, Pi Camera.
- **Faults detected**:
  - Light failure (via current sensing).
  - Physical damage from impact (via motion detection).
- **Alerts**: SMS notifications sent through an SMS gateway + photo evidence uploaded to the cloud.
- **Software**: Python scripts running on Raspberry Pi (GPIO, sensor libraries, camera, HTTP requests).

This prototype demonstrates how IoT and embedded systems can be applied to **smart city infrastructure**, enabling **real-time monitoring** and **faster fault response** for traffic management authorities.
