import sys

class Pet:
    def __init__(self):
        # Encapsulation: Private attributes initialized to empty/default values
        self.__name = ""
        self.__animal_type = ""
        self.__age = 0

    # --- Mutator Methods (Setters) ---
    def set_name(self, name: str):
        """Assigns a value to the __name field."""
        self.__name = name

    def set_animal_type(self, animal_type: str):
        """Assigns a value to the __animal_type field."""
        self.__animal_type = animal_type

    def set_age(self, age: int):
        """Assigns a value to the __age field."""
        self.__age = age

    # --- Accessor Methods (Getters) ---
    def get_name(self) -> str:
        """Returns the value of the __name field."""
        return self.__name

    def get_animal_type(self) -> str:
        """Returns the value of the __animal_type field."""
        return self.__animal_type

    def get_age(self) -> int:
        """Returns the value of the __age field."""
        return self.__age


# --- UI Styling Constants (ANSI Colors) ---
CLR_TITLE = "\033[95m"   # Magenta
CLR_INPUT = "\033[96m"   # Cyan
CLR_CARD = "\033[92m"    # Green
CLR_RESET = "\033[0m"    # Reset Color
BOLD = "\033[1m"


# --- Main Program Logic ---
def main():
    print(f"\n{BOLD}{CLR_TITLE}🐾 WELCOME TO THE PET REGISTRY SYSTEM 🐾{CLR_RESET}\n")

    # Instantiate the Pet object
    my_pet = Pet()

    # Prompting user for input using the setter methods
    print(f"{BOLD}Please enter your pet's details:{CLR_RESET}")
    
    name_input = input(f" {CLR_INPUT}▸ Name:{CLR_RESET} ")
    my_pet.set_name(name_input)

    type_input = input(f" {CLR_INPUT}▸ Animal Type (e.g., Dog, Cat, Bird):{CLR_RESET} ")
    my_pet.set_animal_type(type_input)

    # Simple validation handling for age input
    while True:
        try:
            age_input = int(input(f" {CLR_INPUT}▸ Age:{CLR_RESET} "))
            if age_input < 0:
                print("   ⚠️ Age cannot be negative. Try again.")
                continue
            my_pet.set_age(age_input)
            break
        except ValueError:
            print("   ⚠️ Please enter a valid number for age.")

    print(f"\n{BOLD}⌛ Processing and saving pet data...{CLR_RESET}\n")

    # Retrieving and displaying data using the getter methods
    print(f"{CLR_CARD}{'='*40}{CLR_RESET}")
    print(f"{BOLD}{CLR_CARD}       📜 PET REGISTRATION CARD{CLR_RESET}")
    print(f"{CLR_CARD}{'='*40}{CLR_RESET}")
    print(f"  {BOLD}Name:{CLR_RESET}        {my_pet.get_name()}")
    print(f"  {BOLD}Animal Type:{CLR_RESET} {my_pet.get_animal_type()}")
    print(f"  {BOLD}Age:{CLR_RESET}         {my_pet.get_age()} years old")
    print(f"{CLR_CARD}{'='*40}{CLR_RESET}\n")


if __name__ == "__main__":
    main()