import numpy as np



'''将分块处理后的  每个块内多进程处理的结果合成块形状的image
arr_list:           joblib处理后的结果， 所有的数据都是一个块内，每个元素是一小部分，都是二维的
block_list_joblib:  分块后，块内又分成长宽多少的块  用于多进程计算
result_arr:返回的就是块内合成后的数据

其实这个函数也可以用于一次分块，多进程计算结果，然后将结果合成！

arr_list:是个list，里面个元素都是二维的ndarray

[
[分块后每个块内再分块0：由于是推理后的数据，所以是二维的] , 
[分块后每个块内再分块1：由于是推理后的数据，所以是二维的]
......
]

'''
def composite_img(arr_list , block_list_joblib):
    
    composite_img_list = []
    for row in range(block_list_joblib[0]):
        
        row_list = []
        for col in range(block_list_joblib[1]):
            idx = row * block_list_joblib[1] + col
            block_data = arr_list[idx]

            row_list.append(block_data)
        
        # 将每行数据横向合起来
        row_list_arr = np.concatenate(row_list , axis = 1)

        composite_img_list.append(row_list_arr)
    
    # 将所有行数据堆起来
    result_arr = np.concatenate(composite_img_list , axis = 0)

    return result_arr

'''
这个是为shannon_index这种量身定制的 ， 上面那个是通用的
这里是为将分块后的多进程计算数据合成一张image

这里特殊是因为我们在滑动窗口中写了if 这样sub_im_arrays中的数据数量能和分块的数量对上  因此组装的时候需要特殊处理一下

arr_list:[[正常二维数组] , [正常二维数组] , [shape=(0,0)] , [正常二维数组] , [正常二维数组].... ]
block_list_joblib：开启多进程计算的数量行列表

'''
def composite_img_shannon_index_block(arr_list , block_list_joblib):
    # print(arr_list)
    row_data_list = []         # 存放每行拼接好的数据
    for row in range(block_list_joblib[0]):

        row_list = []
        for col in range(block_list_joblib[1]):
            idx= row * block_list_joblib[1] + col
            block_result = arr_list[idx]

            if block_result.size != 0:        # 将shape=(0,0)排除
                row_list.append(block_result)

        
        # 防止某一行全是  array([], shape=(0, 0)  此时 row_list就是[] 空的
        if len(row_list) != 0:      # 说明有数据
            # 行拼接
            row_data = np.concatenate(row_list , axis=1)
            row_data_list.append(row_data)

    if len(row_data_list) != 0:  

        # 这就是最终的数据，注意是边缘没补上nan的
        final_data = np.concatenate(row_data_list , axis = 0)     # 每行的数据堆起来

    else:
        final_data = np.empty((0, 0) , dtype=int)
    return final_data













