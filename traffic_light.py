import threading 
import button_test 
import light_cycle 
from time import sleep 

#light1: 17, 27, 22, 
#light2: 25. 24, 23 

def main():
    light_1 = threading.Thread(target=light_cycle.cycle_lights, args=(17, 27, 22), daemon=True)
    light_2 = threading.Thread(target=light_cycle.cycle_lights, args=(25, 24, 23), daemon=True)
    
    light_1.start() 
    light_2.start() 
    
    while True: 
        sleep(1)
        
    print("Done!")

if __name__ == main():
    main() 