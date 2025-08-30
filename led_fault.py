from time import sleep
from ina219 import INA219
#from Adafruit_CharLCD import Adafruit_CharLCD
import requests

ina = INA219(shunt_ohms=0.1,
             max_expected_amps = 0.6,
             address=0x40)

ina.configure(voltage_range=ina.RANGE_16V,
              gain=ina.GAIN_AUTO,
              bus_adc=ina.ADC_128SAMP,
              shunt_adc=ina.ADC_128SAMP)

try:
    
    while True:
        
        v = ina.voltage()
        i = ina.current()
        p = ina.power()
        print("current sensor readings")

        if p <= 0 or i <= 0:

		requests.get("https://kullsms.com/customer/api/?username=++++++&password=++++++&message=traffic is shaking "+ str(current_value) + "&sender=DEMO&mobiles=+++++")
            
	print(v, i, p)
        
except KeyboardInterrupt:
    print ("\nCtrl-C pressed.  Program exiting...")

