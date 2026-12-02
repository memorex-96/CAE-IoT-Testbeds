from gpiozero import LED
from time import sleep 
import threading 

intersection_lock = threading.Lock() 

def cycle_lights(pin_red, pin_yellow, pin_green):
    red = LED(pin_red)
    yellow = LED(pin_yellow)
    green = LED(pin_green)
    while True: 
        with intersection_lock:
            green.on()
            yellow.off()
            red.off()
            pass
            sleep(10) 
            
            green.off()
            yellow.on()
            red.off()
            pass
            sleep(2)
            
            green.off()
            yellow.off()
            red.on()
            pass
            sleep(10)
        sleep(0.1) 
        
