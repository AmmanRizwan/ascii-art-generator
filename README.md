# ASCII Art Generator

A colorful, interactive command-line tool that transforms text into ASCII art using various font styles.

```
  █████╗ ███████╗ ██████╗██╗██╗     █████╗ ██████╗ ████████╗
 ██╔══██╗██╔════╝██╔════╝██║██║    ██╔══██╗██╔══██╗╚══██╔══╝
 ███████║███████╗██║     ██║██║    ███████║██████╔╝   ██║
 ██╔══██║╚════██║██║     ██║██║    ██╔══██║██╔══██╗   ██║
 ██║  ██║███████║╚██████╗██║██║    ██║  ██║██║  ██║   ██║
 ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝╚═╝    ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝
```

## Features

- **10 Font Styles** - Choose from banner, big, block, slant, shadow, standard, starwars, digital, bubble, and lean
- **Colorful Output** - Each font style displays in its own unique color
- **Interactive Menu** - Easy-to-use styled terminal interface
- **Save to File** - Export your ASCII art to a text file
- **Input Validation** - Supports alphabets, numbers, and spaces only
- **Cross-Platform** - Works on Linux, macOS, and Windows

## Installation

### Prerequisites

- Python 3.6 or higher

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/ascii-art.git
   cd ascii-art
   ```

2. Install the required dependency:
   ```bash
   pip install pyfiglet
   ```

## Usage

Run the program:
```bash
python3 ascii_art.py
```

### How to Use

1. Launch the program
2. Select a font style (1-10) from the menu
3. Enter your text (alphabets and numbers only)
4. View your ASCII art
5. Optionally save to a file
6. Press Enter to continue or select 0 to exit

## Available Font Styles

| # | Style | Description | Preview |
|---|-------|-------------|---------|
| 1 | banner | Classic banner style | `#   # ####` |
| 2 | big | Big block letters | `\|__\| \|__` |
| 3 | block | Solid block style | `_\|_\|_\|_\|` |
| 4 | slant | Slanted italic style | `/ / /` |
| 5 | shadow | Letters with shadow | `\|___ \|` |
| 6 | standard | Standard FIGlet font | `\|_\| \|___` |
| 7 | starwars | Star Wars inspired | `.___. ___` |
| 8 | digital | Digital/LCD style | `+-+-+-+` |
| 9 | bubble | Bubble letters | `( o )` |
| 10 | lean | Lean slanted style | `// //` |

## Examples

### Banner Style
```
#     # ####### #       #       #######
#     # #       #       #       #     #
#     # #       #       #       #     #
####### #####   #       #       #     #
#     # #       #       #       #     #
#     # #       #       #       #     #
#     # ####### ####### ####### #######
```

### Slant Style
```
    __  __________    __    ____
   / / / / ____/ /   / /   / __ \
  / /_/ / __/ / /   / /   / / / /
 / __  / /___/ /___/ /___/ /_/ /
/_/ /_/_____/_____/_____/\____/
```

### Big Style
```
 _    _ ______ _      _      ____
| |  | |  ____| |    | |    / __ \
| |__| | |__  | |    | |   | |  | |
|  __  |  __| | |    | |   | |  | |
| |  | | |____| |____| |___| |__| |
|_|  |_|______|______|______\____/
```

## Project Structure

```
ascii-art/
├── ascii_art.py    # Main program file
└── README.md       # This file
```

## Dependencies

- [pyfiglet](https://pypi.org/project/pyfiglet/) - Python implementation of FIGlet

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-style`)
3. Commit your changes (`git commit -m 'Add new font style'`)
4. Push to the branch (`git push origin feature/new-style`)
5. Open a Pull Request

## Author

Created with Python and pyfiglet.
