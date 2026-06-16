#include <Wire.h>
#include "MAX30105.h"
#include "heartRate.h"

MAX30105 particleSensor;

long irValue;
long lastBeat = 0;

float bpm;
int avgBpm;

const byte RATE_SIZE = 4;
byte rates[RATE_SIZE];
byte rateSpot = 0;

void setup()
{
  Serial.begin(115200);

  Wire.begin(25, 26);

  if (!particleSensor.begin(Wire, I2C_SPEED_STANDARD))
  {
    Serial.println("MAX30102 not found");
    while (1);
  }

  particleSensor.setup(
    60,   
    4,    
    2,    
    100, 
    411,  
    4096  
  );

  Serial.println("BPM,IR");
}

void loop()
{
  irValue = particleSensor.getIR();

  if (irValue > 50000)
  {
    if (checkForBeat(irValue))
    {
      long delta = millis() - lastBeat;
      lastBeat = millis();

      bpm = 60 / (delta / 1000.0);

      if (bpm > 40 && bpm < 180)
      {
        rates[rateSpot++] = (byte)bpm;
        rateSpot %= RATE_SIZE;

        avgBpm = 0;

        for (byte i = 0; i < RATE_SIZE; i++)
          avgBpm += rates[i];

        avgBpm /= RATE_SIZE;
      }
    }

    Serial.print(avgBpm);
    Serial.print(",");
    Serial.println(irValue);
  }
  else
  {
    Serial.println("0,0");
  }
  delay(10);
}            