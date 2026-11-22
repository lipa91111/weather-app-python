from mpu6050 import mpu6050
import math
import time


sensor = mpu6050(0x68)

while True:
    accel = sensor.get_accel_data()
    magnitude = math.sqrt(
        accel["x"] ** 2 + accel["y"] ** 2 + accel["z"] ** 2
    )
    print(f"Przyspieszenie: {magnitude:.2f}")

    if magnitude > 12:
        print("WYKRYTO RUCH!")

    time.sleep(0.1)
