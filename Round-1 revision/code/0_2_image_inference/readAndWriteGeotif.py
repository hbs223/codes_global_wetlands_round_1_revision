from osgeo import gdal

def get_tif_information(file_path):
    dataset = gdal.Open(file_path)  # 读取栅格数据
    # 判断是否读取到数据
    if dataset is None:
        print(f'Unable to open {file_path.rsplit(".")[0]}.tif')

    im_width = dataset.RasterXSize             # 栅格矩阵的列数
    im_height = dataset.RasterYSize            # 栅格矩阵的行数        
    im_bands = dataset.RasterCount             # 波段数        
    im_geotrans = dataset.GetGeoTransform()    # 仿射矩阵，左上角像素的大地坐标和像素分辨率，几何信息
    im_proj = dataset.GetProjection()          # 地图投影信息，字符串表示
    nodatavalue = dataset.GetRasterBand(1).GetNoDataValue()

    # 源数据
    im_data = dataset.ReadAsArray()

    print("-"*100)
    # 这里不想写的细一点是为了传入路径的两种格式都能读取
    print(f'{file_path.rsplit(".")[0]}的栅格波段数总共有：', im_bands)
    print(f'{file_path.rsplit(".")[0]}的栅格仿射矩阵信息：', im_geotrans)
    print(f'{file_path.rsplit(".")[0]}的栅格投影：', im_proj)
    print(f'{file_path.rsplit(".")[0]}的栅格行列信息：', im_data.shape)
    print(f'{file_path.rsplit(".")[0]}的NoDataValue：', nodatavalue)
    print("-"*100)

    del dataset
        
    # print(data)
    return im_width,im_height,im_bands,im_geotrans,im_proj,im_data , nodatavalue



def get_tif_information3(file_path):
    dataset = gdal.Open(file_path)  # 读取栅格数据
    # 判断是否读取到数据
    if dataset is None:
        print(f'Unable to open {file_path.rsplit(".")[0]}.tif')

    im_width = dataset.RasterXSize             # 栅格矩阵的列数
    im_height = dataset.RasterYSize            # 栅格矩阵的行数        
    # im_bands = dataset.RasterCount             # 波段数        
    im_geotrans = dataset.GetGeoTransform()    # 仿射矩阵，左上角像素的大地坐标和像素分辨率，几何信息
    im_proj = dataset.GetProjection()          # 地图投影信息，字符串表示
    # nodatavalue = dataset.GetRasterBand(1).GetNoDataValue()

    # 源数据
    # im_data = dataset.ReadAsArray()

    print("-"*100)
    # 这里不想写的细一点是为了传入路径的两种格式都能读取
    # print(f'{file_path.rsplit(".")[0]}的栅格波段数总共有：', im_bands)
    # print(f'{file_path.rsplit(".")[0]}的栅格仿射矩阵信息：', im_geotrans)
    # print(f'{file_path.rsplit(".")[0]}的栅格投影：', im_proj)
    print(f'{file_path.rsplit(".")[0]}的栅格行列信息：', (im_height , im_width))
    # print(f'{file_path.rsplit(".")[0]}的NoDataValue：', nodatavalue)
    print("-"*100)

    del dataset
        
    # print(data)
    return im_width , im_height  , im_geotrans, im_proj

'''
精度：

float32 是单精度浮点数，它使用32位来表示一个浮点数。这意味着它提供大约6-9位的有效数字。
float64 是双精度浮点数，它使用64位来表示一个浮点数。这允许提供更高的精度，通常在15-17位有效数字范围内。
存储空间：

float32 使用32位，即4字节的存储空间。
float64 使用64位，即8字节的存储空间。
范围：

float32 能够表示的数的范围相对较小，受到精度的限制。
float64 具有更大的数值范围，因为它使用更多的位数来表示数字。
'''


# 定义二维数组转tif
def array_to_tif2(name , mat , im_geotrans ,im_proj , nodata_value):     # mat就是我们的array,name需要给路径和名字
    #判断栅格数据的数据类型
    dtype_name = mat.dtype.name
    if 'uint8' == dtype_name:
        datatype = gdal.GDT_Byte
    elif 'int16' == dtype_name:
        datatype = gdal.GDT_Int16
    elif 'uint16' == dtype_name:
        datatype = gdal.GDT_UInt16
    elif 'int32' == dtype_name:
        datatype = gdal.GDT_Int32
    elif 'uint32' == dtype_name:
        datatype = gdal.GDT_UInt32
    elif 'float64' == dtype_name:
        datatype = gdal.GDT_Float64
    else:
        datatype = gdal.GDT_Float32


    #判读数组维数
    if len(mat.shape) == 3:
        im_bands, im_height, im_width = mat.shape
    else:
        im_bands, (im_height, im_width) = 1, mat.shape
    #创建文件
    driver = gdal.GetDriverByName("GTiff")
    dataset = driver.Create(f"{name}.tif", im_width, im_height, im_bands, datatype , options=["COMPRESS=LZW"])
    dataset.SetGeoTransform(im_geotrans) #写入仿射变换参数
    dataset.SetProjection(im_proj) #写入投影
    if im_bands == 1:
        dataset.GetRasterBand(1).WriteArray(mat) #写入数组数据
        dataset.GetRasterBand(1).SetNoDataValue(nodata_value)
    else:
        for i in range(im_bands):
            dataset.GetRasterBand(i+1).WriteArray(mat[i])
            dataset.GetRasterBand(i+1).SetNoDataValue(nodata_value[i])
    del dataset


'''
这个和上面的区别在于，上面是要传入nodatvalue的，下面不用     都能用

'''
# 定义二维数组转tif
def array_to_tif(name , mat , im_geotrans ,im_proj):     # mat就是我们的array,name需要给路径和名字
    #判断栅格数据的数据类型
    dtype_name = mat.dtype.name
    if 'uint8' == dtype_name:
        datatype = gdal.GDT_Byte
    elif 'int16' == dtype_name:
        datatype = gdal.GDT_Int16
    elif 'uint16' == dtype_name:
        datatype = gdal.GDT_UInt16
    elif 'int32' == dtype_name:
        datatype = gdal.GDT_Int32
    elif 'uint32' == dtype_name:
        datatype = gdal.GDT_UInt32
    elif 'float64' == dtype_name:
        datatype = gdal.GDT_Float64
    else:
        datatype = gdal.GDT_Float32


    #判读数组维数
    if len(mat.shape) == 3:
        im_bands, im_height, im_width = mat.shape
    else:
        im_bands, (im_height, im_width) = 1, mat.shape
    #创建文件
    driver = gdal.GetDriverByName("GTiff")
    dataset = driver.Create(f"{name}.tif", im_width, im_height, im_bands, datatype)
    dataset.SetGeoTransform(im_geotrans) #写入仿射变换参数
    dataset.SetProjection(im_proj) #写入投影
    if im_bands == 1:
        dataset.GetRasterBand(1).WriteArray(mat) #写入数组数据
    else:
        for i in range(im_bands):
            dataset.GetRasterBand(i+1).WriteArray(mat[i])
    del dataset





if __name__ == "__main__":
    # test
    path = r"E:\Desktop\熊紫怡\环渤海5种景观指数9乘9窗口\转为tif\渤海shdi_tif.tif"
    im_width,im_height,im_bands,im_geotrans,im_proj,im_data , nodatavalue = get_tif_information(path)
    print(nodatavalue)