import serial
import time

print("Connecting to Arduino...")
arduino = serial.Serial("COM8", 115200, timeout=1) # CHANGE COM3 if needed!

time.sleep(2) # Wait for Arduino to reboot

command = "<P180,T180>\n"
arduino.write(command.encode())
print(f"Sent: {command.strip()}")

time.sleep(0.5)
reply = arduino.read_all().decode()
print(f"Arduino Reply: {reply.strip()}")

arduino.close()