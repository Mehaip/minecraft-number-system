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
    return contor_baza[::-1]

def total_blocks(list):
    sum = 0
    for block_cnt in list:
        sum += block_cnt
    print(sum)
    return sum


def convert_number_to_structure(num, z_shift=0):
    contor_baze = make_number_base_list(num) 
    base_y = y + 1 # starting height
    print(contor_baze)
    i=len(contor_baze)

    for no_of_blocks in contor_baze:
        unit_block = get_block(i)
        print(no_of_blocks)
        
        mc.setBlocks(x+10, base_y, z + z_shift, x+10, base_y + no_of_blocks - 1, z + z_shift, unit_block)
        base_y = base_y + no_of_blocks 
        i-=1

def create_max_count_per_base(contor_baze_num1, contor_baze_num2):  
    contor_baze_max = [max(a,b) for a, b in zip(contor_baze_num1, contor_baze_num2)]
    
    if len(contor_baze_num1) > len(contor_baze_num2):
        contor_baze_max += contor_baze_num1[len(contor_baze_num2):]
    elif len(contor_baze_num2) > len(contor_baze_num1):
        contor_baze_max += contor_baze_num2[len(contor_baze_num1):]
    return contor_baze_max

    


def convert_sum_to_structure(num1, num2):
    contor_baze_num1 = make_number_base_list(num1)

    contor_baze_num2 = make_number_base_list(num2)

    contor_baze_max = create_max_count_per_base(contor_baze_num1, contor_baze_num2)

    base_y = y + 1

    i = len(contor_baze_max)
    index = 0
    for contor in contor_baze_max:
        unit_block = get_block(i)

        if contor_baze_num1[index] == contor: 
            mc.setBlocks(x+10, base_y, z, x+10, base_y + contor -1, z, unit_block)
            mc.setBlocks(x+10, base_y, z+1, x+10, base_y + contor_baze_num2[index],z+1,unit_block)
            mc.setBlocks(x+10, base_y + contor_baze_num2[index], z+1, x+10, base_y + contor -1, z+1, 173)
        else:
            # contor_baze_num2 has the max for this index
            mc.setBlocks(x+10, base_y, z+1, x+10, base_y + contor - 1, z+1, unit_block)  # main/max column
            mc.setBlocks(x+10, base_y, z, x+10, base_y + contor_baze_num1[index], z, unit_block)  # smaller column
            mc.setBlocks(x+10, base_y + contor_baze_num1[index], z, x+10, base_y + contor - 1, z, 173)  # fill in remaining height

            

        
           
        base_y = base_y + contor
        i-=1 
            


    

    


build_platform()

#convert_number_to_structure(4999)
#convert_number_to_structure(123,2)
convert_sum_to_structure(4999,123)




