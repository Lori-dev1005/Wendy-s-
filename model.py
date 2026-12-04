class Product:
    def __init__(self, product_id: str, name: str, price_rs: int, unit: str, available: bool = False, stock: int = 0):
        self.product_id = product_id
        self.name = name
        self.price_rs = price_rs
        self.unit = unit
        self._available = False
        self._stock = 0
        self.set_availability(available=available, stock=stock)
#bool
    @property
    def is_available(self):
        """Un produit est disponible s'il est marqué disponible et a du stock (ou du stock > 0)."""
        return self._available and self._stock > 0
#str
    @property
    def status_label(self):
        return "Disponible" if self.is_available else "Bientôt disponible !"

    def set_availability(self, available: bool, stock: int = 0) -> None:
        if stock < 0:
            raise ValueError("Le stock ne peut pas être négatif.")
        self._stock = stock
        self._available = bool(available) and (stock > 0)
#bool
    def can_fulfill(self, quantity: int):
        return quantity > 0 and self.is_available and quantity <= self._stock
#dict
    def to_dict(self):
        return {
            "id": self.product_id,
            "name": self.name,
            "price_rs": self.price_rs,
            "unit": self.unit,
            "available": self.is_available,
            "stock": self._stock,
            "status_label": self.status_label,
        }


