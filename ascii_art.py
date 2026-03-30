#!/usr/bin/env python3
"""
ASCII Art Generator
Generates ASCII art text in various styles for alphabets and numbers.
"""

import os

try:
    import pyfiglet
except ImportError:
    print("pyfiglet is not installed. Install it with: pip install pyfiglet")
    exit(1)


# ANSI Color Codes
class Colors:
    # Regular colors
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

    # Bold colors
    BOLD = "\033[1m"
    BOLD_RED = "\033[1;91m"
    BOLD_GREEN = "\033[1;92m"
    BOLD_YELLOW = "\033[1;93m"
    BOLD_BLUE = "\033[1;94m"
    BOLD_MAGENTA = "\033[1;95m"
    BOLD_CYAN = "\033[1;96m"

    # Reset
    RESET = "\033[0m"

    # Dim
    DIM = "\033[2m"


# Box width constant (inner width, excluding border characters)
BOX_WIDTH = 63

FONT_STYLES = {
    "1": ("banner", "Classic banner style", Colors.RED),
    "2": ("big", "Big block letters", Colors.GREEN),
    "3": ("block", "Solid block style", Colors.YELLOW),
    "4": ("slant", "Slanted italic style", Colors.BLUE),
    "5": ("shadow", "Letters with shadow effect", Colors.MAGENTA),
    "6": ("standard", "Standard FIGlet font", Colors.CYAN),
    "7": ("starwars", "Star Wars inspired", Colors.BOLD_YELLOW),
    "8": ("digital", "Digital/LCD style", Colors.BOLD_GREEN),
    "9": ("bubble", "Bubble letters", Colors.BOLD_MAGENTA),
    "10": ("lean", "Lean slanted style", Colors.BOLD_CYAN),
}


def clear_screen():
    """Clear the terminal screen."""
    os.system("clear" if os.name == "posix" else "cls")


def print_header():
    """Print a stylish header."""
    c = Colors
    w = BOX_WIDTH
    print()
    print(f"{c.BOLD_CYAN}  ╔{'═' * w}╗{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{' ' * w}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}    █████╗ ███████╗ ██████╗██╗██╗     █████╗ ██████╗ ████████╗ {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}   ██╔══██╗██╔════╝██╔════╝██║██║    ██╔══██╗██╔══██╗╚══██╔══╝ {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}   ███████║███████╗██║     ██║██║    ███████║██████╔╝   ██║    {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}   ██╔══██║╚════██║██║     ██║██║    ██╔══██║██╔══██╗   ██║    {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}   ██║  ██║███████║╚██████╗██║██║    ██║  ██║██║  ██║   ██║    {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_MAGENTA}   ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝╚═╝    ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{' ' * w}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{c.BOLD_YELLOW}              * Text to ASCII Art Generator *                  {c.BOLD_CYAN}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ║{' ' * w}║{c.RESET}")
    print(f"{c.BOLD_CYAN}  ╚{'═' * w}╝{c.RESET}")


def display_menu():
    """Display the available font styles with colors."""
    c = Colors
    w = BOX_WIDTH

    print_header()

    print()
    print(f"{c.BOLD}{c.WHITE}  ┌{'─' * w}┐{c.RESET}")
    print(f"{c.BOLD}{c.WHITE}  │{c.BOLD_YELLOW}   [*] SELECT YOUR STYLE                                       {c.WHITE}│{c.RESET}")
    print(f"{c.BOLD}{c.WHITE}  ├{'─' * w}┤{c.RESET}")

    for key, (font, description, color) in FONT_STYLES.items():
        num = f"[{key:>2}]"
        line = f"  {num} {font:<12} - {description}"
        padding = w - len(line)
        print(f"{c.BOLD}{c.WHITE}  │{color}{line}{' ' * padding}{c.WHITE}│{c.RESET}")

    print(f"{c.BOLD}{c.WHITE}  ├{'─' * w}┤{c.RESET}")
    exit_line = "  [ 0] Exit"
    exit_padding = w - len(exit_line)
    print(f"{c.BOLD}{c.WHITE}  │{c.BOLD_RED}{exit_line}{' ' * exit_padding}{c.WHITE}│{c.RESET}")
    print(f"{c.BOLD}{c.WHITE}  └{'─' * w}┘{c.RESET}")
    print()


def generate_ascii_art(text, font_name, color):
    """Generate ASCII art for the given text using the specified font."""
    try:
        result = pyfiglet.figlet_format(text, font=font_name)
        colored_result = f"{color}{result}{Colors.RESET}"
        return colored_result, result
    except pyfiglet.FontNotFound:
        error_msg = f"Error: Font '{font_name}' not found."
        return f"{Colors.RED}{error_msg}{Colors.RESET}", error_msg


def validate_input(text):
    """Validate that input contains only alphabets, numbers, and spaces."""
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")
    return all(char in allowed for char in text)


def print_result_box(font_name, ascii_art):
    """Print the result in a styled box."""
    c = Colors
    w = BOX_WIDTH

    print()
    print(f"{c.BOLD_GREEN}  ╔{'═' * w}╗{c.RESET}")
    result_line = f"   RESULT - Style: {font_name.upper()}"
    result_padding = w - len(result_line)
    print(f"{c.BOLD_GREEN}  ║{c.BOLD_YELLOW}{result_line}{' ' * result_padding}{c.BOLD_GREEN}║{c.RESET}")
    print(f"{c.BOLD_GREEN}  ╚{'═' * w}╝{c.RESET}")
    print()
    print(ascii_art)


def print_success(message):
    """Print a success message."""
    print(f"\n  {Colors.BOLD_GREEN}[OK] {message}{Colors.RESET}")


def print_error(message):
    """Print an error message."""
    print(f"\n  {Colors.BOLD_RED}[X] {message}{Colors.RESET}")


def print_welcome():
    """Print welcome message."""
    c = Colors
    w = BOX_WIDTH

    print()
    print(f"{c.BOLD_CYAN}  ╭{'─' * w}╮{c.RESET}")
    line1 = "  Welcome to the ASCII Art Generator!"
    pad1 = w - len(line1)
    print(f"{c.BOLD_CYAN}  │{c.BOLD_GREEN}{line1}{' ' * pad1}{c.BOLD_CYAN}│{c.RESET}")
    line2 = "  Create stunning text art for alphabets & numbers"
    pad2 = w - len(line2)
    print(f"{c.BOLD_CYAN}  │{c.DIM}{line2}{' ' * pad2}{c.BOLD_CYAN}│{c.RESET}")
    print(f"{c.BOLD_CYAN}  ╰{'─' * w}╯{c.RESET}")
    print()


def print_goodbye():
    """Print goodbye message."""
    c = Colors
    w = BOX_WIDTH

    goodbye_art = pyfiglet.figlet_format("Bye!", font="small")

    print()
    print(f"{c.BOLD_MAGENTA}  ╭{'─' * w}╮{c.RESET}")
    line1 = "  Thanks for using ASCII Art Generator!"
    pad1 = w - len(line1)
    print(f"{c.BOLD_MAGENTA}  │{c.BOLD_YELLOW}{line1}{' ' * pad1}{c.BOLD_MAGENTA}│{c.RESET}")
    line2 = "  See you next time!"
    pad2 = w - len(line2)
    print(f"{c.BOLD_MAGENTA}  │{c.DIM}{line2}{' ' * pad2}{c.BOLD_MAGENTA}│{c.RESET}")
    print(f"{c.BOLD_MAGENTA}  ╰{'─' * w}╯{c.RESET}")
    print()
    print(f"{c.CYAN}{goodbye_art}{c.RESET}")


def main():
    """Main function to run the ASCII art generator."""
    c = Colors

    clear_screen()
    print_welcome()

    input(f"  {c.DIM}Press Enter to continue...{c.RESET}")

    while True:
        clear_screen()
        display_menu()

        choice = input(f"  {c.BOLD_CYAN}>> Select a style (0-10): {c.RESET}").strip()

        if choice == "0":
            clear_screen()
            print_goodbye()
            break

        if choice not in FONT_STYLES:
            print_error("Invalid choice. Please select a number from 0 to 10.")
            input(f"\n  {c.DIM}Press Enter to continue...{c.RESET}")
            continue

        font_name, font_desc, color = FONT_STYLES[choice]

        text = input(f"\n  {c.BOLD_YELLOW}>> Enter text (alphabets/numbers only): {c.RESET}").strip()

        if not text:
            print_error("Please enter some text.")
            input(f"\n  {c.DIM}Press Enter to continue...{c.RESET}")
            continue

        if not validate_input(text):
            print_error("Only alphabets, numbers, and spaces are allowed.")
            input(f"\n  {c.DIM}Press Enter to continue...{c.RESET}")
            continue

        colored_art, plain_art = generate_ascii_art(text, font_name, color)
        print_result_box(font_name, colored_art)

        save = input(f"  {c.BOLD_CYAN}>> Save to file? (y/n): {c.RESET}").strip().lower()
        if save == "y":
            filename = f"ascii_art_{font_name}.txt"
            with open(filename, "w") as f:
                f.write(f"Style: {font_name}\n")
                f.write("=" * 50 + "\n")
                f.write(plain_art)
            print_success(f"Saved to '{filename}'")

        input(f"\n  {c.DIM}Press Enter to continue...{c.RESET}")


if __name__ == "__main__":
    main()
