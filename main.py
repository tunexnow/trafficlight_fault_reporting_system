import subprocess

process1 = subprocess.Popen(["python", "led_fault.py"]) # Create and launch process pop.py using python interpreter
process2 = subprocess.Popen(["python", "position_fault.py"])
process3 = subprocess.Popen(["python", "led.py"])

process1.wait() # Wait for process1 to finish (basically wait for script to finish)
process2.wait()
process3.wait()
