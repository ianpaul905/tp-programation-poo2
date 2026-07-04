class Vehicule:
    def __init__(self, nom, max_speed, mileage):
        self.nom = nom
        self.max_speed = max_speed
        self.mileage = mileage

vehicule1 = Vehicule("Tesla Model S", 250, 18)
print(f"Nom du véhicule: {vehicule1.nom}, Vitesse: {vehicule1.max_speed}, Kilométrage: {vehicule1.mileage}")
