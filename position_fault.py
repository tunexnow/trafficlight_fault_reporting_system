'''
        Read Gyro and Accelerometer by Interfacing Raspberry Pi with MPU6050 using Python
	http://www.electronicwings.com
'''
import smbus			#import SMBus module of I2C
from time import sleep          #import

import requests
from picamera import PiCamera

from os import system

camera = PiCamera()
camera.resolution = (720, 480)

#some MPU6050 Registers and their Address
PWR_MGMT_1   = 0x6B
SMPLRT_DIV   = 0x19
CONFIG       = 0x1A
GYRO_CONFIG  = 0x1B
INT_ENABLE   = 0x38
ACCEL_XOUT_H = 0x3B
ACCEL_YOUT_H = 0x3D
ACCEL_ZOUT_H = 0x3F
GYRO_XOUT_H  = 0x43
GYRO_YOUT_H  = 0x45
GYRO_ZOUT_H  = 0x47


def MPU_Init():
	#write to sample rate register
	bus.write_byte_data(Device_Address, SMPLRT_DIV, 7)
	
	#Write to power management register
	bus.write_byte_data(Device_Address, PWR_MGMT_1, 1)
	
	#Write to Configuration register
	bus.write_byte_data(Device_Address, CONFIG, 0)
	
	#Write to Gyro configuration register
	bus.write_byte_data(Device_Address, GYRO_CONFIG, 24)
	
	#Write to interrupt enable register
	bus.write_byte_data(Device_Address, INT_ENABLE, 1)

def read_raw_data(addr):
	#Accelero and Gyro value are 16-bit
        high = bus.read_byte_data(Device_Address, addr)
        low = bus.read_byte_data(Device_Address, addr+1)
    
        #concatenate higher and lower value
        value = ((high << 8) | low)
        
        #to get signed value from mpu6050
        if(value > 32768):
                value = value - 65536
        return value


bus = smbus.SMBus(1) 	# or bus = smbus.SMBus(0) for older version boards
Device_Address = 0x68   # MPU6050 device address

MPU_Init()

print (" Reading Data of Gyroscope and Accelerometer")

def read_gyroscope():
	
	#Read Gyroscope raw value
	gyro_x = read_raw_data(GYRO_XOUT_H)
	gyro_y = read_raw_data(GYRO_YOUT_H)
	gyro_z = read_raw_data(GYRO_ZOUT_H)
	
	#Full scale range +/- 250 degree/C as per sensitivity scale factor
	Gx = gyro_x/131.0
	Gy = gyro_y/131.0
	Gz = gyro_z/131.0
		

	sleep(1)

	return (round(Gx,2), round(Gy,2), round(Gz,2))

sleep(2)

initial_value = read_gyroscope()

_initial_value = initial_value

limit = 0.25

print(initial_value)

shaking = False

shaking_count = 0

while True:

	current_value = read_gyroscope()

	if (abs(current_value[0] - initial_value[0]) > limit):
	
		shaking = True
	
	if (abs(current_value[1] - initial_value[1]) > limit):

		shaking = True

	if (abs(current_value[2] - initial_value[2]) > limit):

		shaking = True
	
	print(current_value)
	

	if shaking:

                camera.start_preview()
			
		# Camera warm-up time
		sleep(2)
			
		# capture the photo
		camera.capture('test.jpeg')

		requests.get("https://kullsms.com/customer/api/?username=++++++&password=++++++&message=traffic is shaking "+ str(current_value) + "&sender=DEMO&mobiles=+++++")
			
		system("git add . && git commit -m 'uploaded picture' && git pull && git push")
					
	else:

		initial_value = current_value	
		
		shaking_count = 0

		shaking = False

		print('its not shaking')
		
	shaking = False
