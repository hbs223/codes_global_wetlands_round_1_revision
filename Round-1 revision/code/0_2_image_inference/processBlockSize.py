



def process_block_size(array , block_list):
    '''
    array:待分块的array
    block_list:分成长多少，列多少   [2 , 2] ==> 这就是4块
    '''
    block_row = block_list[0]
    block_col = block_list[1]
    
    block_size_row = int(array.shape[0] / block_row) + 1
    block_size_col = int(array.shape[1] / block_col) + 1
    block_size = (block_size_row , block_size_col)

    return block_size

'''
这里是传入arr_shape就行，不用直接传入array
'''
def process_block_size2(arr_shape , block_list):
    '''
    array:待分块的array
    block_list:分成长多少，列多少   [2 , 2] ==> 这就是4块
    '''
    block_row = block_list[0]
    block_col = block_list[1]
    
    block_size_row = int(arr_shape[0] / block_row) + 1
    block_size_col = int(arr_shape[1] / block_col) + 1
    block_size = (block_size_row , block_size_col)

    return block_size


'''
这里是计算一维的  
也就是数据是[1,2,3.....]
然后分成多少份

shape:列表的长度
block:要分成多少份
block_size:没份的数量
'''
def process_block_size1(shape , block):

    block_size = int(shape / block) + 1

    return block_size
    


