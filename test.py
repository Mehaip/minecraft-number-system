from mcpi.minecraft import Minecraft
from mcpi import block

# Connect to Minecraft (replace with your Windows IP)
mc = Minecraft.create("192.168.56.1", 4711)
x, y, z = mc.player.getTilePos()

# Define letters and symbols as 5x5 pixel maps
letters = {
    "A": ["  #  ",
          " # # ",
          "#####",
          "#   #",
          "#   #"],
    "B": ["#### ",
          "#   #",
          "#### ",
          "#   #",
          "#### "],
    "C": [" ####",
          "#    ",
          "#    ",
          "#    ",
          " ####"],
    "E": ["#####",
          "#    ",
          "#####",
          "#    ",
          "#####"],
    "F": ["#####",
          "#    ",
          "#####",
          "#    ",
          "#    "],
    "Z": ["#####",
          "   # ",
          "  #  ",
          " #   ",
          "#####"],
    "<": ["   #",
          "  # ",
          " #  ",
          "  # ",
          "   #"],
    "3": [" ### ",
          "    #",
          "  ## ",
          "    #",
          " ### "],
    " ": ["     ",
          "     ",
          "     ",
          "     ",
          "     "],  # blank space
    # Add more letters if needed
}

def build_letter(letter, start_x, start_y, start_z, block_type=block.WOOL.id, color=14):
    """Place a single letter in Minecraft"""
    pattern = letters.get(letter.upper())
    if not pattern:
        return
    for dy, row in enumerate(pattern):
        for dx, char in enumerate(row):
            if char == "#":
                mc.setBlock(start_x + dx, start_y + (4 - dy), start_z, block_type, color)

def build_text(text, start_x, start_y, start_z, spacing=1):
    """Build a full string"""
    for i, char in enumerate(text):
        build_letter(char, start_x + i * (5 + spacing), start_y, start_z)

# Build your text "CEZAFA<3"
build_text("CEZAFA<3", x, y, z)
