class Product:
    def __init__(self, product_id: str, name: str, price_rs: int, unit: str, emoji: str = "🫙", description: str = "", available: bool = False, stock: int = 0):
        self.product_id = product_id
        self.name = name
        self.__price_rs = price_rs
        self.unit = unit
        self.emoji = emoji
        self.description = description
        self._available = False
        self._stock = 0
        self.set_availability(available=available, stock=stock)

    def __str__(self):
        return f"Product({self.product_id}, {self.name}, {self.__price_rs} Rs/{self.unit}, Available: {self.is_available}, Stock: {self._stock})"
    def __repr__(self):
        return f"Product({self.product_id}, {self.name}, {self.__price_rs} Rs/{self.unit}, Available: {self.is_available}, Stock: {self._stock})"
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
            "price_rs": self.price,  # Changed from self._price_rs to self.price
            "unit": self.unit,
            "emoji": self.emoji,
            "description": self.description,
            "available": self.is_available,
            "stock": self._stock,
            "status_label": self.status_label,
        }


    @property
    def price(self):
        return self._price_rs

    @price.setter
    def price(self, new__price_rs: int):
        if new__price_rs < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        self._price_rs = new__price_rs

class ShoppingCart:
    def __init__(self, items: dict = None):
        self.items = dict(items) if items else {}

    def add_product(self, product: Product, quantity: int = 1) -> None:
        current_qty = self.items.get(product.product_id, 0)
        if not product.can_fulfill(current_qty + quantity):
            raise ValueError(f"Stock insuffisant pour {product.name} (Max: {product._stock}).")
        self.items[product.product_id] = current_qty + quantity

    def remove_product(self, product_id: str, quantity: int = 1) -> None:
        if product_id in self.items:
            self.items[product_id] -= quantity
            if self.items[product_id] <= 0:
                del self.items[product_id]

    def get_total_price(self, products: dict) -> int:
        total = 0
        for product_id, quantity in self.items.items():
            product = products.get(product_id)
            if product:
                total += product.price * quantity  # Fixed: uses @property price
        return total

    def get_detailed_items(self, products: dict) -> list:
        details = []
        for product_id, quantity in self.items.items():
            product = products.get(product_id)
            if product:
                details.append({
                    "product": product.to_dict(),
                    "quantity": quantity,
                    "subtotal": product.price * quantity
                })
        return details

    def __str__(self):
        return f"ShoppingCart({self.items})"

    #def __call__(self):
        #return self.items

    def __len__(self):
        return len(self.items)

class Order:
    def __init__(self, order_id: str, customer_name: str, cart: ShoppingCart):
        self.order_id = order_id
        self.customer_name = customer_name
        self.cart = cart
        self.status = "Pending"

    def complete_order(self, products: dict):
        if self.status != "Pending":
            raise ValueError("La commande n'est pas en attente.")
        # Deduct stock permanently only when order is finalized
        for product_id, quantity in self.cart.items.items():
            product = products.get(product_id)
            if product and product.can_fulfill(quantity):
                product._stock -= quantity
        self.status = "Completed"

    def cancel_order(self, products: dict):
        if self.status != "Pending":
            raise ValueError("Seule une commande en attente peut être annulée.")
        if self.status == "Completed":
            for product_id, quantity in self.cart.items.items():
                product = products.get(product_id)
                if product:
                    product._stock += quantity
        self.status = "Cancelled"

    def __str__(self):
        return f"Order({self.order_id}, Status: {self.status}, Items: {self.cart})"

    def __add__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        combined_cart = ShoppingCart()
        for product_id, quantity in self.cart.items.items():
            combined_cart.items[product_id] = quantity
        for product_id, quantity in other.cart.items.items():
            if product_id in combined_cart.items:
                combined_cart.items[product_id] += quantity
            else:
                combined_cart.items[product_id] = quantity
        return Order(order_id=f"{self.order_id}_{other.order_id}", cart=combined_cart)


