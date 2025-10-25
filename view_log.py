#!/usr/bin/env python3
"""
Calculator Debug Log Viewer
Run this script to view the calculator debug log in real-time
"""

import time
import os

def view_log():
    log_file = "calculator_debug.log"
    
    if not os.path.exists(log_file):
        print("No log file found. Start the calculator first.")
        return
    
    print("=== Calculator Debug Log ===")
    print("Press Ctrl+C to stop viewing\n")
    
    try:
        with open(log_file, 'r') as f:
            # Read existing content
            content = f.read()
            if content:
                print(content)
            
            # Follow new content
            f.seek(0, 2)  # Go to end of file
            while True:
                line = f.readline()
                if line:
                    print(line.strip())
                else:
                    time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopped viewing log.")
    except FileNotFoundError:
        print("Log file not found.")

if __name__ == "__main__":
    view_log()
