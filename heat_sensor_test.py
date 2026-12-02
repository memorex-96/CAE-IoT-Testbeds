from signal import pause 
from gpiozero import MotionSensor 

pir = MotionSensor(26)  # some gpio pin 

def motion_detected():
    print("motion detected!")
def motion_stopped():
    print("no motion")

pir.when_motion = motion_detected
pir.when_no_motion = motion_stopped

print("waiting for motion")
pause() 