import numpy as np
from processBlockSize import *

'''
arr:三维的,每层是一个特征

这里的主要任务是将这个数据分成多块，然后用于模型预测结果

'''

def get_Arr3_blocks(arr , block_list = [1 , 1]):

    # 每块行列数量
    block_size = process_block_size2((arr.shape[1] , arr.shape[2]) , block_list)
    
    
    blocks = []

    for row in range(0 , arr.shape[1] , block_size[0]):
        for col in range(0 , arr.shape[2] , block_size[1]):

            block = arr[: , row : row + block_size[0] , col : col + block_size[1]]

            blocks.append(block)


    return blocks   # 里面存放多个三维数据  每层都是一个特征



if __name__ == "__main__":
    test_arr = np.arange(2*15).reshape(2,5,3)
    print("原始数据:" , test_arr)

    blocks = get_Arr3_blocks(arr = test_arr , block_list = [2,2])

    print("分块后数据:" , blocks)












