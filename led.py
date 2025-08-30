import RPi.GPIO as GPIO
from time import sleep

GPIO.setmode(GPIO.BCM)

# pin mode
GREEN_LED = 16
YELLOW_LED = 24
RED_LED = 25


# green LED
GPIO.setup(GREEN_LED, GPIO.OUT)

# yellow LED
GPIO.setup(YELLOW_LED, GPIO.OUT)

# red LED
GPIO.setup(RED_LED, GPIO.OUT)


sleep(1)


# off all LED by default

GPIO.setup(RED_LED, GPIO.LOW)
GPIO.setup(YELLOW_LED, GPIO.LOW)
GPIO.setup(GREEN_LED, GPIO.LOW)

sleep(1)

try:

	while True:

		GPIO.output(RED_LED, GPIO.HIGH)
		
		print('RED LED ON')
			
		sleep(5)

		GPIO.output(RED_LED, GPIO.LOW)		

		sleep(0.1)	

		GPIO.output(YELLOW_LED, GPIO.HIGH)
		
		print('YELLOW LED ON')

		sleep(5)
		
		GPIO.output(YELLOW_LED, GPIO.LOW)

		sleep(0.1)
		
		GPIO.output(GREEN_LED, GPIO.HIGH)

		print('GREEN LED ON')

		sleep(10)

		GPIO.output(GREEN_LED, GPIO.LOW)

		sleep(0.1)

except KeyboardInterrupt:

	print('keyboard interrupted')

finally:

	print('error in execution')

	GPIO.cleanup()	
