import random

# --- SPRINT 1: DATA MODELS ---

class Customer:
    def __init__(self, weight, skill_level, height, shoe_size, has_own_gear=False):
        self.weight = weight
        self.skill_level = skill_level  # 'newbie' or 'pro'
        self.height = height
        self.shoe_size = shoe_size
        self.has_own_gear = has_own_gear

class SkiEquipment:
    def __init__(self, skis_desc, boots_desc, poles_desc):
        self.skis = skis_desc
        self.boots = boots_desc
        self.poles = poles_desc

    def __str__(self):
        return f"Лижі: {self.skis}\nЧеревики: {self.boots}\nПалиці: {self.poles}"

# --- SPRINT 2: BUSINESS LOGIC ---

class ResortTerminal:
    SKIS_PRICE = 300
    BOOTS_PRICE = 150
    POLES_PRICE = 50
    DAY_PASS_PRICE = 800

    def recommend_equipment(self, customer: Customer):
        if customer.has_own_gear:
            return None
        
        # Логіка з завдання: Вага + Рівень -> Лижі
        ski_length = customer.height # Базова довжина
        if customer.skill_level == 'newbie':
            ski_type = "Soft (для навчання)"
            ski_length -= 15 # Коротші для новачків
        else:
            ski_type = "Hard (Carbon, швидкісні)"
            
        skis_desc = f"{ski_type}, довжина {ski_length}см (під вагу {customer.weight}кг)"

        # Логіка з завдання: Зріст + Розмір ноги -> Черевики і Палиці
        boots_desc = f"Розмір {customer.shoe_size} EU"
        poles_length = int(customer.height * 0.7)
        poles_desc = f"Довжина {poles_length}см"

        return SkiEquipment(skis_desc, boots_desc, poles_desc)

    def calculate_total(self, customer: Customer, days):
        total = self.DAY_PASS_PRICE * days
        
        if not customer.has_own_gear:
            gear_cost = (self.SKIS_PRICE + self.BOOTS_PRICE + self.POLES_PRICE) * days
            total += gear_cost
            
        return total

    def process_payment(self, amount):
        # Імітація оплати
        print(f"\n--- ТЕРМІНАЛ ОПЛАТИ ---")
        print(f"До сплати: {amount} грн.")
        user_money = float(input("Внесіть кошти: "))
        if user_money >= amount:
            print(f"Оплата успішна! Решта: {user_money - amount} грн.")
            return True
        else:
            print("Недостатньо коштів. Операція скасована.")
            return False

    def issue_room_key(self):
        return random.randint(101, 599)

# --- SPRINT 3: CONSOLE UI & INTEGRATION ---

def main():
    print("=== ВІТАЄМО НА ЛИЖНОМУ КУРОРТІ 'BUKOVEL-LITE' ===")
    
    # 1. Збір даних
    try:
        print("\nКрок 1: Дані клієнта")
        has_gear_input = input("У вас є своє спорядження? (так/ні): ").lower()
        has_own_gear = has_gear_input == 'так'

        weight = float(input("Вага (кг): "))
        skill = input("Рівень катання (newbie/pro): ").lower()
        height = float(input("Зріст (см): "))
        shoe_size = float(input("Розмір ноги (EU): "))
        days = int(input("На скільки днів абонемент?: "))

        client = Customer(weight, skill, height, shoe_size, has_own_gear)
        terminal = ResortTerminal()

        # 2. Підбір спорядження
        equipment = terminal.recommend_equipment(client)
        
        if equipment:
            print("\n>>> Підібрано спорядження:")
            print(equipment)
        else:
            print("\n>>> Використовується власне спорядження.")

        # 3. Розрахунок
        total_price = terminal.calculate_total(client, days)
        
        # 4. Оплата і видача ключів (Фінал завдання)
        if terminal.process_payment(total_price):
            print("\n================ ЧЕК ================")
            print(f"Абонемент: {days} дн.")
            if equipment:
                print("Оренда спорядження: ОПЛАЧЕНО")
                print("Видано: Лижі, Черевики, Палиці")
            
            room_key = terminal.issue_room_key()
            print(f"ВАШ ГОТЕЛЬНИЙ НОМЕР: #{room_key}")
            print("Ключ активовано. Гарного відпочинку!")
            print("=====================================")

    except ValueError:
        print("Помилка введення даних! Будь ласка, вводьте числа коректно.")

if __name__ == "__main__":
    main()