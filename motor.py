import time
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(17,GPIO.OUT)
GPIO.setup(18,GPIO.OUT)


print('Starting motor sequence!')

while True:
    try:
        #make the motor spin one way for 5 seconds
        GPIO.output(17,True)
        GPIO.output(18,False)
        time.sleep(5)
    except(KeyboardInterrupt):
        #If a keyboard interrupt is detected then it exits cleanly!
        print('Finishing up!')
        GPIO.output(17,False)
        GPIO.output(18,False)
        quit()

