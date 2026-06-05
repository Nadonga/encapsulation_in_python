import time

class Car:
    def __init__(self, year_model: int, make: str):
        # Encapsulation: Private attributes prefixed with __
        self.__year_model = year_model
        self.__make = make
        self.__speed = 0

    def accelerate(self):
        """Adds 5 to the speed data attribute."""
        self.__speed += 5

    def brake(self):
        """Subtracts 5 from the speed data attribute. Ensures speed doesn't drop below 0."""
        self.__speed -= 5
        if self.__speed < 0:
            self.__speed = 0

    def get_speed(self) -> int:
        """Returns the current speed."""
        return self.__speed

    def get_make(self) -> str:
        return self.__make

    def get_year_model(self) -> int:
        return self.__year_model


# --- UI Styling Constants (ANSI Colors) ---
CLR_HEADER = "\033[95m"  # Magenta
CLR_CYAN = "\033[96m"    # Cyan
CLR_GREEN = "\033[92m"   # Green
CLR_RED = "\033[91m"     # Red
CLR_RESET = "\033[0m"    # Reset Color
BOLD = "\033[1m"

def print_dashboard(car: Car, action: str, color_code: str):
    """Helper function to render a styled, visual dashboard interface."""
    print(f"{color_code}{'='*45}{CLR_RESET}")
    print(f"{BOLD}{CLR_CYAN}  CAR STATUS:{CLR_RESET} {car.get_year_model()} {car.get_make()}")
    print(f"{BOLD}  ACTION: {CLR_RESET}    {action}")
    print(f"{BOLD}  SPEED: {CLR_RESET}     {color_code}{car.get_speed()} MPH{CLR_RESET}")
    print(f"{color_code}{'='*45}{CLR_RESET}\n")


# --- Main Simulation Program ---
def main():
    # Instantiate the Car object
    my_car = Car(2026, "CyberTrack")
    
    print(f"\n{BOLD}{CLR_HEADER}🏎️  STARTING CAR SIMULATION ENGINE... 🏎️{CLR_RESET}\n")
    time.sleep(1)

    # 1. Accelerate 5 times
    print(f"{BOLD}⚡ ACCELERATION PHASE{CLR_RESET}")
    for i in range(1, 6):
        my_car.accelerate()
        print_dashboard(my_car, f"Accelerating... (Press {i})", CLR_GREEN)
        time.sleep(0.4)  # Short pause to make the simulation feel alive

    print(f"{BOLD}🛑 BRAKING PHASE{CLR_RESET}")
    # 2. Brake 5 times
    for i in range(1, 6):
        my_car.brake()
        print_dashboard(my_car, f"Applying Brakes... (Press {i})", CLR_RED)
        time.sleep(0.4)

    print(f"{BOLD}{CLR_HEADER}🏁 SIMULATION COMPLETE. VEHICLE SAFELY STOPPED. 🏁{CLR_RESET}\n")

if __name__ == "__main__":
    main()