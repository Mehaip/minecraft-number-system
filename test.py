from mcpi.minecraft import Minecraft
from mcpi import block

# Connect to Minecraft (replace with your Windows IP)
mc = Minecraft.create("192.168.56.1", 4711)
x, y, z = mc.player.getTilePos()

mc.postToChat("code ran successfully!")


def get_block(length):
    if length == 5:
        return block.EMERALD_BLOCK.id
    elif length == 4:
        return block.DIAMOND_BLOCK.id
    elif length == 3:
        return block.GOLD_BLOCK.id
    elif length == 2:
        return block.IRON_BLOCK.id
    elif length == 1:
        return block.COBBLESTONE.id
    elif length == 0:
        return block.DIRT.id

def build_platform():
    mc.setBlocks(x+10, y, z, x+10, y, z+5, 152) #redstone


def convert_number_to_structure(num):
    cnt_of_units = []
    while num != 0:
        cnt_of_units.append(num%10)
        num//=10
    
    baza_de_numeratie = len(cnt_of_units)

    cnt_of_units.reverse() #intoarcem lista, deoarece noi punem mai intai block-urile importante
    y_updated = y 
    for quantity in cnt_of_units:
        block_id = get_block(baza_de_numeratie)
        mc.setBlocks(x+10, y_updated+1, z, x+10, y_updated + quantity, z, block_id)
        y_updated=y_updated+quantity

        baza_de_numeratie-=1


build_platform()

convert_number_to_structure(123)


