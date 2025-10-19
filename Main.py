#!/usr/bin/python3

import os, sys
import RPi.GPIO as GPIO
from time import sleep
import pygame

def main():
    try:
        # Stops all warnings from appearing
        GPIO.setwarnings(False)
        # We name all the pins on BOARD mode
        GPIO.setmode(GPIO.BOARD)
        # Set an output for the PWM Signal
        GPIO.setup(20, GPIO.OUT)

        # Set a power output for the Button
        GPIO.setup(26, GPIO.OUT)
        GPIO.output(26, GPIO.HIGH)

        # Set a power output for the Servo
        GPIO.setup(16, GPIO.OUT)
        GPIO.output(16, GPIO.HIGH)
        print("GPIO AVAILABLE")

    except Exception:
        _, err, _ = sys.exc_info()
        print("GPIO UNAVAILABLE (%s)" % err)

    # set GPIO to use pin 19 as a button to activate and pins 20 for signal for a servo
    GPIO.setup(19, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    print("GPIO pins configured.")
    pygame.mixer.init()
    reward = pygame.mixer.Sound('sounds/dial_move.ogg')
    thanks = pygame.mixer.Sound('sounds/dial_move.ogg')

    # Loop the application to check for button press
    while True:
        if GPIO.input(19) == GPIO.HIGH:
            # Set up the PWM on pin #20 at 50Hz
            pwm = GPIO.PWM(20, 50)
            pwm.start(0) # Start the servo with 0 duty cycle ( at 0 deg position )
            pwm.ChangeDutyCycle(5) # Tells the servo to turn to the left ( -90 deg position )
            sleep(2) # Tells the servo to Delay for 2sec
            pwm.ChangeDutyCycle(7.5) # Tells the servo to turn to the neutral position ( at 0 deg position )
            sleep(2) # Tells the servo to Delay for 2sec
            pwm.ChangeDutyCycle(10) # Tells the servo to turn to the right ( +90 deg position )
            sleep(0.5) # Tells the servo to Delay for 5sec
            pwm.stop(0) # Stop the servo with 0 duty cycle ( at 0 deg position )

            while GPIO.input(19) == GPIO.HIGH:
                sleep(0.1) # Wait for button release

            #play audio
            thanks.play()
            sleep(2)
