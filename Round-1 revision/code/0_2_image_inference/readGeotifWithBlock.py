from osgeo import gdal
from tqdm import tqdm
from processBlockSize import *



'''
file_path: tif路径
x_offset: # 子集的起始列索引
y_offset: # 子集的起始行索引
x_size_subset:# 子集的宽度    也就是子集的列数
y_size_subset:# 子集的高度    也就是子集的行数
'''
def get_tif_subsetData(file_path , x_offset, y_offset, x_size_subset, y_size_subset):
    dataset = gdal.Open(file_path)  # 读取栅格数据
    # 判断是否读取到数据
    if dataset is None:
        print(f'Unable to open {file_path.rsplit(".")[0]}.tif')


    # 获取栅格数据的元数据
    band = dataset.GetRasterBand(1)  # 1表示第一个波段
    # x_size = band.XSize  # 数据集宽度   列
    # y_size = band.YSize  # 数据集高度   行
    # data_type = band.DataType


    subset_im_data = band.ReadAsArray(x_offset, y_offset, x_size_subset, y_size_subset)

    nodatavalue = dataset.GetRasterBand(1).GetNoDataValue()

    
    print("-"*100)
    # 这里不想写的细一点是为了传入路径的两种格式都能读取
    # print(f'{file_path.rsplit(".")[0]}的栅格波段数总共有：', im_bands)
    # print(f'{file_path.rsplit(".")[0]}的栅格仿射矩阵信息：', im_geotrans)
    # print(f'{file_path.rsplit(".")[0]}的栅格投影：', im_proj)
    print(f'{file_path.rsplit(".")[0]}的栅格子集行列信息：', subset_im_data.shape)
    print(f'{file_path.rsplit(".")[0]}的NoDataValue：', nodatavalue)
    print("-"*100)

    del dataset
        
    # print(data)
    return subset_im_data , nodatavalue



'''band.DataType:
1: Byte (8位无符号整数)
2: UInt16 (16位无符号整数)
3: Int16 (16位有符号整数)
4: UInt32 (32位无符号整数)
5: Int32 (32位有符号整数)
6: Float32 (32位浮点数)
7: Float64 (64位浮点数)
8: CInt16 (复数16位有符号整数)
9: CInt32 (复数32位有符号整数)
10: CFloat32 (复数32位浮点数)
11: CFloat64 (复数64位浮点数)
'''


'''
band.ReadAsArray(0,0,1,1)

array([[-3.402823e+38]], dtype=float32)
这说明右边的1 1 是取不到的，这里最后的只能取到0,0的数据

band.ReadAsArray(0,0,2,2)
array([[-3.402823e+38, -3.402823e+38],
       [-3.402823e+38, -3.402823e+38]], dtype=float32)
'''


if __name__ == "__main__":

    # 事先要知道数据的   宽度(列数)（XSize）（shape[1]）  和   高度(行数)（YSize）（shape[0]）
    x_size = 35126   # 列
    y_size = 34425   # 行

# --------------- 两种方式，一种是自己定义每块行列数 第二种是自己定义块数-----------
    # # 定义子集的大小   定义每块的行列数
    # x_block_size = 100  # 每块的宽度    列数
    # y_block_size = 100  # 每块的高度    行数

    # 定义块数
    block_list = [5,5]    # 分成5*5的块
    (y_block_size , x_block_size) = process_block_size2((y_size , x_size) , block_list)
    print(y_block_size , x_block_size)

    # 循环遍历块
    with tqdm(total=block_list[0] * block_list[1] , desc="Processing", unit="iteration") as pbar:
        for y in range(0, y_size, y_block_size):       # 总行数
            for x in range(0, x_size, x_block_size):   # 总列数
                x_offset = x
                y_offset = y
                x_size_subset = min(x_block_size, x_size - x_offset)  # 这是防止边上的那些子集不完整  但其实超过了也没事
                y_size_subset = min(y_block_size, y_size - y_offset)  

                # 读取子集数据
                path = r"E:\Desktop\熊紫怡\环渤海5种景观指数9乘9窗口\转为tif\渤海shdi_tif.tif"
                subset_im_data , nodatavalue = get_tif_subsetData(path , x_offset, y_offset, x_size_subset, y_size_subset)
                # subset_data = band.ReadAsArray(x_offset, y_offset, x_size_subset, y_size_subset)

                print(subset_im_data , nodatavalue)

                pbar.update(1)  # 更新进度条
                break
            break

















