# ================================================================
#  FAN MANAGEMENT SYSTEM
#  Watermark: Yael Nadonga
# ================================================================

import os

# --- Clear screen for better presentation ---
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()

# --- ANSI Color Codes ---
RESET = "\033[0m"
BOLD = "\033[1m"

# Colors
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

# Bright versions
BRIGHT_RED = "\033[91m"
BRIGHT_GREEN = "\033[92m"
BRIGHT_YELLOW = "\033[93m"
BRIGHT_BLUE = "\033[94m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_CYAN = "\033[96m"

# Box Drawing Characters
TOP_LEFT = "╔"
TOP_RIGHT = "╗"
BOTTOM_LEFT = "╚"
BOTTOM_RIGHT = "╝"
HORIZONTAL = "═"
VERTICAL = "║"
T_DOWN = "╦"
T_UP = "╩"
T_RIGHT = "╠"
T_LEFT = "╣"


def color(text, code):
    """Apply color to text."""
    return f"{code}{text}{RESET}"


def box_print(text, border_color=CYAN, text_color=WHITE):
    """Print text inside a box."""
    lines = text.split("\n")
    max_len = max(len(line) for line in lines)
    
    # Top border
    print(border_color + TOP_LEFT + HORIZONTAL * (max_len + 2) + TOP_RIGHT + RESET)
    
    # Content
    for line in lines:
        print(border_color + VERTICAL + RESET + text_color + line.ljust(max_len) + RESET + border_color + VERTICAL + RESET)
    
    # Bottom border
    print(border_color + BOTTOM_LEFT + HORIZONTAL * (max_len + 2) + BOTTOM_RIGHT + RESET)


# ================================================================
#  FAN CLASS
# ================================================================
class Fan:
    # Constants
    SLOW = 1
    MEDIUM = 2
    FAST = 3

    def __init__(self, speed=SLOW, radius=5.0, color="blue", on=False):
        self.__speed = speed
        self.__radius = radius
        self.__color = color
        self.__on = on

    # Getters
    def get_speed(self):
        return self.__speed

    def get_radius(self):
        return self.__radius

    def get_color(self):
        return self.__color

    def get_on(self):
        return self.__on

    # Setters
    def set_speed(self, speed):
        if speed in [Fan.SLOW, Fan.MEDIUM, Fan.FAST]:
            self.__speed = speed
        else:
            print(color("Invalid speed. Use SLOW, MEDIUM, or FAST.", RED))

    def set_radius(self, radius):
        if radius > 0:
            self.__radius = radius
        else:
            print(color("Radius must be greater than 0.", RED))

    def set_color(self, color):
        self.__color = color

    def set_on(self, on):
        self.__on = on

    # Additional Methods
    def turn_on(self):
        self.__on = True

    def turn_off(self):
        self.__on = False

    def get_speed_name(self):
        if self.__speed == Fan.SLOW:
            return "SLOW"
        elif self.__speed == Fan.MEDIUM:
            return "MEDIUM"
        elif self.__speed == Fan.FAST:
            return "FAST"

    def __str__(self):
        status = color("ON ", GREEN) if self.__on else color("OFF", RED)
        
        # Color the speed name
        speed_color = GREEN
        if self.__speed == Fan.MEDIUM:
            speed_color = YELLOW
        elif self.__speed == Fan.FAST:
            speed_color = RED
            
        return (
            f"Status : {status}\n"
            f"Speed  : {color(self.get_speed_name(), speed_color)} ({self.__speed})\n"
            f"Radius : {color(str(self.__radius), CYAN)}\n"
            f"Color  : {color(self.__color.upper(), MAGENTA)}"
        )


# ================================================================
#  MAIN PROGRAM
# ================================================================

# --- Header with Watermark ---
print()
print(color("=" * 50, CYAN))
print(color("║" + " " * 15 + "FAN MANAGEMENT SYSTEM" + " " * 14 + "║", CYAN))
print(color("=" * 50, CYAN))
print(color("║" + " " * 12 + "Created by: Yael Nadonga" + " " * 12 + "║", MAGENTA))
print(color("=" * 50, CYAN))
print()

# --- First Fan Setup ---
fan1 = Fan()
fan1.set_speed(Fan.FAST)
fan1.set_radius(10)
fan1.set_color("Yellow")
fan1.turn_on()

# --- Second Fan Setup ---
fan2 = Fan()
fan2.set_speed(Fan.MEDIUM)
fan2.set_radius(5)
fan2.set_color("Blue")
fan2.turn_off()

# --- Display Fan 1 ---
print(color("┌" + "─" * 40 + "┐", CYAN))
print(color("│", CYAN) + color("🎤 FAN 1 DETAILS".center(40), YELLOW) + color("│", CYAN))
print(color("└" + "─" * 40 + "┘", CYAN))
print(color("│", CYAN) + " " * 40 + color("│", CYAN))
box_print(str(fan1), CYAN, WHITE)
print()

# --- Display Fan 2 ---
print(color("┌" + "─" * 40 + "┐", CYAN))
print(color("│", CYAN) + color("🎤 FAN 2 DETAILS".center(40), YELLOW) + color("│", CYAN))
print(color("└" + "─" * 40 + "┘", CYAN))
print(color("│", CYAN) + " " * 40 + color("│", CYAN))
box_print(str(fan2), CYAN, WHITE)
print()

# --- Comparison ---
print(color("┌" + "─" * 40 + "┐", CYAN))
print(color("│", CYAN) + color("⚖️  COMPARISON".center(40), YELLOW) + color("│", CYAN))
print(color("└" + "─" * 40 + "┘", CYAN))
print(color("│", CYAN) + " " * 40 + color("│", CYAN))

if fan1.get_speed() > fan2.get_speed():
    comparison = color("Fan 1 is FASTER than Fan 2!", GREEN)
elif fan1.get_speed() < fan2.get_speed():
    comparison = color("Fan 2 is FASTER than Fan 1!", GREEN, BOLD)
else:
    comparison = color("Both fans have the SAME speed!", YELLOW, BOLD)

box_print(comparison, CYAN, WHITE)

# --- Footer ---
print()
print(color("=" * 45, CYAN))
print(color("║" + " 🙏 Thank You for using this program! ".center(30) + "║", MAGENTA))
print(color("=" * 45, CYAN))
print()