# GPIO 18 (PWM pin) → Resistor (220Ω) → LED (long leg)
# LED short leg → GND
import RPi.GPIO as GPIO
import time

LED_PIN = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

# PWM setup: frequency = 1000 Hz
pwm = GPIO.PWM(LED_PIN, 1000)
pwm.start(0)  # start with 0% duty cycle

try:
    while True:
        # Increase brightness
        for duty in range(0, 101, 5):
            pwm.ChangeDutyCycle(duty)
            time.sleep(0.1)

        # Decrease brightness
        for duty in range(100, -1, -5):
            pwm.ChangeDutyCycle(duty)
            time.sleep(0.1)

except KeyboardInterrupt:
    pass

pwm.stop()
GPIO.cleanup()