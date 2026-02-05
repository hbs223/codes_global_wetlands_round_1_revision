import numpy as np


# 添加行号信息
# 默认是插在第一列的
def create_row_idx_and_insert(array , colNum = 0):


    # 获取行数
    num_rows = array.shape[0]

    # 创建一个列向量，包含行索引值
    row_indices = np.arange(num_rows).reshape(-1, 1)

    # 在第一列插入行索引列
    data_with_indices = np.insert(array, colNum, row_indices[:,0], axis=1)

    # 打印结果
    # print("Data with row indices:\n", data_with_indices)

    return data_with_indices



