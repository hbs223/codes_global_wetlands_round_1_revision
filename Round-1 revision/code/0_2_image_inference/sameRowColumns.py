from readAndWriteGeotif import *


# 主要用于判断某个list中 所有tif的行列号是否一样
'''
tifs:全是tif的路径
'''
def same_rowColumns(tifs):

    error_messages = []

    shape = None

    for tif in tifs:   

        im_width , im_height = get_tif_information3(file_path = tif)[:2]
        
        if shape is None:

            shape = (im_height , im_width)

        else:
            # 判断
            if (im_height , im_width) == shape:

                pass
            else:
                error_messages.append(f"第一个tif的shape-------->{shape}" + " | " + f"{tif}--------->{(im_height , im_width)}")



    if len(error_messages) == 0:
        print(f"所有行列号一致，为{shape}")

    
    else:
        # print(error_messages)
        
        raise ValueError(f"行列号不一致:\n{error_messages}")







if __name__ == '__main__':

    


    ############### 方式① #########################
    # floder_path = r"E:\Desktop\全球湿地变化建模\其他年份的特征数据处理"
    # tifs = get_file_path(floder_path , suffix = ".tif")


    ############### 方式② #########################
    # 假设有个tifs
    year = 2000

    tifs = [f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\evspsbl\\evspsbl_Amon_BCC-CSM2-MR_historical_r1i1p1f1_gn_185001-201412_{year}_mean_湿地面积比例掩膜.tif', 
        # f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\fsat\\fsat_BCC-CSM2_historical_all_common_1850-2014_{year]_mean_湿地面积比例掩膜.tif', 
        'E:\\Desktop\\全球湿地变化建模\\特征数据_聚合年度数据_行列号对齐\\ga2\\ga2.tif_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_1\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第1层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_10\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第10层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_2\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第2层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_3\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第3层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_4\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第4层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_5\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第5层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_6\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第6层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_7\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第7层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_8\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第8层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsfl\\mrsfl_layer_9\\mrsfl_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第9层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_1\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第1层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_10\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第10层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_2\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第2层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_3\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第3层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_4\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第4层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_5\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第5层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_6\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第6层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_7\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第7层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_8\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第8层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\mrsll\\mrsll_layer_9\\mrsll_Emon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第9层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\pr\\pr_Amon_BCC-CSM2-MR_historical_r1i1p1f1_gn_185001-201412_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tas\\tas_Amon_BCC-CSM2-MR_historical_r1i1p1f1_gn_185001-201412_{year}_mean_湿地面积比例掩膜.tif', 
        # f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\true_wetland_fraction\\WAD2M_wetlands_2000-2020_025deg_Ver2.0_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_1\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第1层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_10\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第10层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_2\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第2层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_3\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第3层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_4\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第4层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_5\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第5层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_6\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第6层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_7\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第7层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_8\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第8层共10层_{year}_mean_湿地面积比例掩膜.tif', 
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\tsl\\tsl_layer_9\\tsl_Lmon_BCC-CSM2-MR_historical_r1i1p1f1_gn_193001-201412_第9层共10层_{year}_mean_湿地面积比例掩膜.tif',
        f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\pop\\landscan-global-{year}_01_01_mean_湿地面积比例掩膜.tif',]


    same_rowColumns(tifs)















