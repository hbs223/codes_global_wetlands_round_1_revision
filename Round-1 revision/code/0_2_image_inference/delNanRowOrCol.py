import numpy as np


# 删除二维数据中含有nan的行或者列
def delete_nan_RowsOrColumns(array , axis = 1):
    '''
    这里的0表示删除二维数据中含有nan的列，保留没有nan的列
    '''

    if axis == 0:  # 删除列中含有nan的列

        # 使用np.isnan检查哪些列包含NaN值
        nan_columns = np.isnan(array).any(axis = 0)

        # 使用布尔索引删除包含NaN值的列
        data_cleaned = array[:, ~nan_columns]

        return data_cleaned

    elif axis == 1:
        # 使用np.isnan检查哪些行包含NaN值
        nan_rows = np.isnan(array).any(axis = 1)

        # 使用布尔索引删除包含NaN值的行
        data_cleaned = array[~nan_rows , :]

        return data_cleaned

    else:
        print("请输入正确的轴号")