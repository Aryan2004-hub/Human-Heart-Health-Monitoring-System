# Human Heart Monitoring System
Health monitoring system using esp32 and max30102.
In this sensor provide BMP & Infrared values on IDE (Arduino IDE).
Sensor emits infrared light and it get absorbed by blood in the finger and remaining light tackeled by sensor and provide these value to ESP32. 
Using this IR values serial plotter in IDE plot photoplethysmograph (PPG) waveform that show rise and dips according to value of infrared light fall back to sensor. 
Then 2 seperate language model for IR and heartrate analysis by manually entering values.
