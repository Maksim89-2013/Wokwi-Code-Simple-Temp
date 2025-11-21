import dht
import machine
import time

sensor = dht.DHT22(machine.Pin(5))

while True:
    sensor.measure()
    temp = sensor.temperature()

    if temp > 30:
        print("ТЫ КРЕВЕДКО")
    elif temp < 30 and temp>25:
        print("НАРМАЛЬНО")
    else:
        print("ПРАХЛАДНА")
    print(f"Температура: {temp}°C")
    time.sleep(2)
