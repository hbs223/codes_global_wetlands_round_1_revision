
import numpy as np



'''
寻找非nan的行列号（二维）、索引（一维），行列高（三维）
寻找数字也行
'''

def he_findNumIndex(array , num = "nan"):
    '''
    默认是寻找非nan的索引
    '''

    if num == "nan":
        non_nan_indices = np.argwhere(~np.isnan(array))

    else:
        non_nan_indices = np.argwhere(~(array == num))
        
    return non_nan_indices



'''
这个版本不仅返回非nan行列索引值，还返回对应的值
'''
def he_findNumIndexWithNum(array , num = "nan"):
    '''
    默认是寻找非nan的索引  并带非nan的值
    '''

    if num == "nan":
        non_nan_indices = np.argwhere(~np.isnan(array))

    else:
        non_nan_indices = np.argwhere(~(array == num))

    values = array[non_nan_indices[:, 0], non_nan_indices[:, 1]].reshape(-1,1)
    non_nan_indices_with_value = np.concatenate((non_nan_indices , values) , axis = 1)
    
    return non_nan_indices_with_value





'''
这里的idx 是二维数组，第一列是行号，第二列是列号

程序里其实idx不一定就一定要是(n,2) ， 可以是(n,m)，只要前面两列是行列数值就行

idx_row = 0 , idx_col = 1
这里的idx_row表示idx中行的信息是第几列  ， idx_col表示idx中列的信息在第几列
'''
def he_findValueAccordingIdx(idx , array , idx_row = 0 , idx_col = 1):

    # 创建一个新数组,前两列是idx 最后一列是用于存储信新数据的
    '''
    这里为了提高自动化计算水平，自动计算创建的列数
    '''
    add_colNum = idx.shape[1] + 1
    result = np.empty((idx.shape[0], add_colNum))    # 在传入的idx的基础上添加一列


    # 将 `idx` 中的行和列信息存储在 `result` 数组的前两列
    # result[:, 0] = idx[:, 0]
    # result[:, 1] = idx[:, 1]
    # 将idx复制到result中
    for i in range(idx.shape[1]):

        result[:, i] = idx[:, i]

    # 使用向量化操作获取 `array` 中对应坐标的值，存储在 `result` 数组的最后一列
    result[:, -1] = array[idx[:, idx_row].astype(int), idx[:, idx_col].astype(int)]

    return result


'''
# 创建一个新数组，用于存储 `idx` 中的坐标及对应的 `b` 中的值
result = np.empty((idx.shape[0], 3))

# 遍历 `idx` 中的每一行
for i, (row, col) in enumerate(idx):
    # 在 `result` 数组中的第一列和第二列存储 `idx` 中的行和列信息
    result[i, 0] = row
    result[i, 1] = col
    
    # 在 `result` 数组中的第三列存储 `b` 中对应坐标的值
    result[i, 2] = b[row, col]

# 打印结果
print(result)

这种是循环的方式，当数据量过大不太合适，除非内存不够
'''



if __name__ == "__main__":

    # test data
    a = np.arange(49).reshape(7,7).astype(float)
    a[0,1] = np.nan
    a[1,2] = np.nan
    a[2,3] = np.nan

    print("a:" , a)

    idx = he_findNumIndex(a , num = "nan")
    print("idx:" , idx)
    '''
    
    '''

    # 设置随机种子为42
    np.random.seed(42)
    b = np.random.rand(7, 7)
    print("b:" , b)
    result = he_findValueAccordingIdx(idx , b)

    print("result:" , result)







