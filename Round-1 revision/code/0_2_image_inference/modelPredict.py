
import numpy as np
from addRowAndColIdx import *
from delNanRowOrCol import *

'''
这个函数是只要传入model和特征的合成三维数据即可，特征中什么都不要有，纯特征就行
featrues3D:注意这里传入的feature是3D的，每层都是一个特征
我们实际上只需要最后计算出来的sub img就行
'''
def modelPredict_And_recoveImg(model , featrues3D):

    # --------------------------------支持向量机开始预测----------------------------------------------------------------
    # 支持向量机中不能传入有nan的数据

    # 用于创建子img
    sub_img_shape = (featrues3D.shape[1] , featrues3D.shape[2])

    # 先给featrues3D 第一层和第二层创建行列索引
    # 简单来说就是第一层是每个像素的行号，第二层是每个像素的列号
    featrues3D = addRowAndCol(featrues3D)

    # featrues3D转为feature2D  , 也就是每列都是一个特征   这里注意第一列和第二列分别是行索引和列索引
    '''
    从三维数据，第一层:行号，第二层：列号，第三层：feature1 ， 第四层：feature2....
    变为二维数据：第一列：行号，第二列：列号，第三列：feature1 ， 第四列：feature2...
    因为这是模型推理需要传入的特征格式
    '''
    feature2D = np.concatenate([featrues3D[z,:,:].reshape(-1,1) for z in range(featrues3D.shape[0])] , axis = 1)

    # 去除nan行
    feature2D = delete_nan_RowsOrColumns(feature2D , axis = 1)
    print(feature2D[0 , :])

    # # 还原成子集的image
    #     # 创建一个全是nan的image  二维的
    sub_im_array = np.full(sub_img_shape , np.nan)

    # 因为有的子集都是nan，所以要判断一下
    if feature2D.size == 0:
        
        # 此时这个子集image中全是nan  不用预测都是nan
        pass

    else:

        # 开始预测
        y_pred = model.predict(feature2D[: , 2:])       #  feature2D第一列是行索引，第二列是列索引
        
        # print(y_pred)
        
        # 将预测的数据添加到sub_im_array中  利用第一列的行索引和第二列的列索引
        sub_im_array[feature2D[:,0].astype(int) , feature2D[:,1].astype(int)] = y_pred.reshape(-1,)
        
    print("预测后的sub_im_array:" , sub_im_array)
    
    
    return sub_im_array






















