from mcpi.minecraft import Minecraft
from mcpi import block

# Connect to Minecraft (replace with your Windows IP)
mc = Minecraft.create("192.168.56.1", 4711)
x, y, z = mc.player.getTilePos()

mc.postToChat("code ran successfully!")


def get_block(length) ->int: 
    if length == 5:
        print("emerald")
        return 133
    elif length == 4:
        print("diamond")
        return block.DIAMOND_BLOCK.id
    elif length == 3:
        print("gold")
        return block.GOLD_BLOCK.id
    elif length == 2:
        print("iron")
        return block.IRON_BLOCK.id
    elif length == 1:
        print("dirt")
        return block.DIRT.id

def build_platform():
    mc.setBlocks(x+10, y, z, x+10, y, z+5, 152) #redstone

def make_number_base_list(num):
    contor_baza = []
    print(num)
    while num != 0:
        contor_baza.append(num%10)
        num//=10
    return contor_baza

def total_blocks(list):
    sum = 0
    for block_cnt in list:
        sum += block_cnt
    print(sum)
    return sum


def convert_number_to_structure(num):
    contor_baze = make_number_base_list(num)
    contor_baze.reverse()  
    base_y = y + 1 # starting height
    print(contor_baze)
    i=len(contor_baze)

    for no_of_blocks in contor_baze:
        unit_block = get_block(i)
        print(no_of_blocks)
        
        mc.setBlocks(x+10, base_y, z, x+10, base_y + no_of_blocks - 1, z, unit_block)
        base_y = base_y + no_of_blocks 
        i-=1

def sum_of_two_numbers(a, b):
    


build_platform()

convert_number_to_structure(64123)

sum_of_two_numbers(123,123)



