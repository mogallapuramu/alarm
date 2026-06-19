from datetime import datetime
from playsound import playsound
import time

alarm_time = input("Enter alarm time (HH:MM:SS): ")

print("Alarm set for", alarm_time)

while True:
    current_time = datetime.now().strftime("%H:%M:%S")

    print(current_time, end="\r")

    if current_time == alarm_time:
        print("\nWake Up!")
        playsound("mixkit-classic-alarm-995.wav")
        break

    