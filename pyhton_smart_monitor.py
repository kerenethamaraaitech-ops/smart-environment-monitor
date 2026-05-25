import random
temperature = random.randint(15, 40)
humidite = random.randint(20, 90)
luminosite = random.randint(0, 100)
print("===Smart Environment Monitor ===")
print(f"température détectée : {temperature} °C")
print(f"Humidité détectée : {humidite} %")
print(f"Luminosité détectée : {luminosite} ")
if temperature >= 30:
    print("Alerte : Température trop élevée.")
    print("Climatisation activée.")
if luminosite <= 20:
    print("Lumière trop faible")
elif temperature <= 18:
    print("Alerte : Température trop basse.")
else:
    print("Température normale.")