import RPi.GPIO as GPIO
import time

BUZZER = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER, GPIO.OUT)

pwm = GPIO.PWM(BUZZER, 440)  # 440 Hz (A note)
pwm.start(50)  # 50% duty cycle

time.sleep(2)

pwm.stop()
GPIO.cleanup()