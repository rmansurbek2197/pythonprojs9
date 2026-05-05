class Lift:
    def __init__(self, max_floor, current_floor=1):
        self.max_floor = max_floor
        self.current_floor = current_floor

    def go_up(self):
        if self.current_floor < self.max_floor:
            self.current_floor += 1
            print(f"Lift {self.current_floor}-qavatga ko'tarildi")
        else:
            print("Lift eng yuqori qavatda")

    def go_down(self):
        if self.current_floor > 1:
            self.current_floor -= 1
            print(f"Lift {self.current_floor}-qavatga tushirildi")
        else:
            print("Lift birinchi qavatda")

    def go_to_floor(self, floor):
        if 1 <= floor <= self.max_floor:
            self.current_floor = floor
            print(f"Lift {self.current_floor}-qavatga yetib keldi")
        else:
            print("Bunday qavat yo'q")

    def current_floor_info(self):
        print(f"Lift hozir {self.current_floor}-qavatda")


class LiftSystem:
    def __init__(self, num_lifts, max_floor):
        self.num_lifts = num_lifts
        self.max_floor = max_floor
        self.lifts = [Lift(max_floor) for _ in range(num_lifts)]

    def lift_control(self, lift_id, direction):
        if 1 <= lift_id <= self.num_lifts:
            if direction == "up":
                self.lifts[lift_id-1].go_up()
            elif direction == "down":
                self.lifts[lift_id-1].go_down()
            else:
                print("Noto'g'ri yo'nalish")
        else:
            print("Bunday lift yo'q")

    def lift_to_floor(self, lift_id, floor):
        if 1 <= lift_id <= self.num_lifts:
            self.lifts[lift_id-1].go_to_floor(floor)
        else:
            print("Bunday lift yo'q")

    def lift_info(self, lift_id):
        if 1 <= lift_id <= self.num_lifts:
            self.lifts[lift_id-1].current_floor_info()
        else:
            print("Bunday lift yo'q")


system = LiftSystem(2, 10)
while True:
    print("1. Lift boshqaruvi")
    print("2. Liftning hozirgi qavati")
    print("3. Chiqish")
    choice = input("Tanlang: ")
    if choice == "1":
        lift_id = int(input("Lift raqami: "))
        direction = input("Yo'nalish (up/down): ")
        system.lift_control(lift_id, direction)
    elif choice == "2":
        lift_id = int(input("Lift raqami: "))
        system.lift_info(lift_id)
    elif choice == "3":
        break
    else:
        print("Noto'g'ri tanlov")