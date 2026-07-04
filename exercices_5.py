class Product:
    def __init__(self, nom, prix, quantite):
        self.nom = nom
        self.prix = prix
        self.quantite = quantite

    def total_value(self):
        return self.prix * self.quantite

p1 = Product("Laptop", 899.99, 5)

valeur_formatee = f"{p1.total_value():,.2f}".replace(",", " ")
print(f"Valeur totale du stock de « {p1.nom} » : {valeur_formatee} $")

