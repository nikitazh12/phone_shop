class Phone:
  def __init__(
    self, 
    brand: str, 
    model: str, 
    price: float,
    color: str, 
    storage_gb: int,
    is_in_stock: bool
    ) -> None:
    self.brand = brand
    self.model = model
    self.price = price
    self.color = color
    self.storage_gb = storage_gb
    self.is_in_stock = is_in_stock

  def get_full_name(self) -> str:
    return f"{self.brand} {self.model}"
  
  def apply_discount(self, discount_percent: float) -> None:
    price = self.price * (1 - discount_percent / 100)
    self.price = price
  
  def check_availability(self) -> str:
    return "В наличии" if self.is_in_stock else "Нет в наличии"
  
  def __str__(self) -> str:
    return (
      f"{self.get_full_name()} "
      f"({self.color}, {self.storage_gb}GB) - "
      f"{self.price:,.2f}₽ → {self.check_availability()}"
    )
    
if __name__ == "__main__":
    
    iphone = Phone("Apple", "iPhone 15 Pro", 129990.0, "Синий", 256, True)
    samsung = Phone("Samsung", "Galaxy S24", 89990.0, "Черный", 128, False)
    xiaomi = Phone("Xiaomi", "14T Pro", 64990.0, "Зелёный", 512, True)
    pixel = Phone("Google", "Pixel 9", 99990.0, "Porcelain", 256, True)

    
    print("=== Наши телефоны ===")
    print(iphone)
    print(samsung)
    print(xiaomi)
    print(pixel)

    
    print("\nПолные названия:")
    print(iphone.get_full_name())
    print(pixel.get_full_name())

    print("\nПроверка наличия:")
    print(samsung.check_availability())
    print(xiaomi.check_availability())

    print("\nПрименяем скидку 20% на iPhone и Xiaomi...")
    iphone.apply_discount(20)
    xiaomi.apply_discount(20)

    print("\nПосле скидки:")
    print(iphone)
    print(xiaomi)