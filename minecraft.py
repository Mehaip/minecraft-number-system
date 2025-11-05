from mcpi.minecraft import Minecraft
from mcpi import block

# connect to RaspberryJuice
mc = Minecraft.create("192.168.56.1", 4711)
print("connected!")
# get player position
x, y, z = mc.player.getTilePos()
colors = [14, 1, 4, 5, 3, 11, 10]
height = 60

mc.setBlocks(-64,0,0,64,height + len(colors),0,0)
for x in range(0, 128):
        for colourindex in range(0, len(colors)):
                y = sin((x / 128.0) * pi) * height + colourindex
                mc.setBlock(x - 64, y, 0, block.WOOL.id, colors[len(colors) - 1 - colourindex])