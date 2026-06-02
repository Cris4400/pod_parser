from utils.utils import *
from utils.blocks import *

class PodReader:
    def __init__(self, input_file):
        self.input_file = input_file
        self.ending_tag_mask = 0x80
        self.identifier_mask = 0x7FFFFFFF
        self.mayonesa = 0
        
    def pod_reader(self):
        result = None
        with open(self.input_file, 'rb') as file:
            result = self.pod_binary_reader(file)

        return result          

    def pod_binary_reader(self, input_file, id=None):
        reading_tag = True
        data_length = 8
        identifier = None

        toret = {}

        while True:
            block = input_file.read(data_length)

            if not block and data_length != 0:
                break
            
            if reading_tag:
                splited_tag = split_byte_array(4, block)
                first_dword = splited_tag[0]
                second_dword = splited_tag[1]

                identifier = read_unsigned_32_bit_int(first_dword) & self.identifier_mask
                is_ending_tag = (first_dword[3] & self.ending_tag_mask) == 128

                if is_ending_tag and identifier == id:
                    break
                
                if is_ending_tag:
                    continue
                
                data_length = read_unsigned_32_bit_int(second_dword)
                reading_tag = False
                continue
            
            if data_length == 0:
                superblock = toret.get(identifier, [])
                superblock.append(self.pod_binary_reader(input_file, identifier))
                toret[identifier] = superblock
            else: 
                toret[identifier] = return_hex_data(block)

            reading_tag = True
            data_length = 8   
    
        return toret     