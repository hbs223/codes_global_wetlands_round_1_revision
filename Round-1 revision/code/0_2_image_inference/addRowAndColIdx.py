import numpy as np


'''
给二维数组的第一列添加行号

注意这是在原数组上修改的 为了节省内存
'''

def addRowIdx(array):
    # 获取数组的行数
    num_rows = array.shape[0]

    # 创建一个新数组，第一列是行号    最后一个数取不到
    rowIdx= np.arange(num_rows).reshape(-1, 1)


    # 合并行号和原数组
    array = np.hstack((rowIdx, array))

    return array



'''
给featrues3D  (每层都是一个特征)  ，最下面一层添加行索引，倒数下面第二层添加列数索引

是在原数据上修改的
'''
def addRowAndCol(featrues3D):

    # 生成行索引和列索引
    rowsAndcols = np.indices((featrues3D.shape[1], featrues3D.shape[2]))

    # 添加到featrues3D中
    featrues3D = np.concatenate((rowsAndcols , featrues3D) , axis = 0)

    
    return featrues3D




if __name__ == "__main__":


    # 假设 data 是你的二维数组
    data = np.array([[2, 3, 4],
                    [5, 6, 7],
                    [8, 9, 10]])


    array = addRowIdx(data)
    # 现在 result 包含了行索引和原数组
    print(array)






