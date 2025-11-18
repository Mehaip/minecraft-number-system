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
        print("aww man")
        return block.DIAMOND_BLOCK.id
    elif length == 3:
        return block.GOLD_BLOCK.id
    elif length == 2:
        return block.IRON_BLOCK.id
    elif length == 1:
        return block.DIRT.id

def build_platform():
    mc.setBlocks(x+10, y, z, x+10, y, z+5, 152) #redstone

def make_number_base_list(num):
    contor_baza = []
    print(num)
    while num != 0:
        contor_baza.append(num%10)
        num//=10
    print(contor_baza)
    return contor_baza

def total_blocks(list):
    sum = 0
    for block_cnt in list:
        sum += block_cnt
    print(sum)
    return sum


def convert_number_to_structure(num):
    contor_baze = make_number_base_list(num)
    new_y = 1 + total_blocks(contor_baze)
    i = 1
    for no_of_blocks in contor_baze:

        unit_block = get_block(i)
        mc.setBlocks(x+10, new_y, z, x+10, new_y-no_of_blocks+1, z, unit_block)
        i=i+1


    


build_platform()

convert_number_to_structure(123)
mc.postToChat(f"123+939=1061")



