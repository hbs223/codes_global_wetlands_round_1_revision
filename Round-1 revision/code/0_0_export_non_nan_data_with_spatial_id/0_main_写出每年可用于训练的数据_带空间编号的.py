from readAndWriteGeotif import *
import numpy as np
from findRowColIdx import *
from delNanRowOrCol import *
from sameRowColumns import *
import os
from he_utils import he_chdir , load_from_json , get_dir ,create_fa_dir_noneDelete
from getLyrNum import *
from getTimeSpan import *
from getGnOrGr import get_gn_or_gr
from getExperId import get_experi_id


'''
一定要注意这里的tif是不是有断开，以及有层数的数据
还要改总共几层那个数字

主要就是注意断开的tif的路径中开始时间

有空可以自己写个根据特征名字搜索特征路径即可
'''


he_chdir()
config = load_from_json('..\\config.json')
situation = config["situation"]          # "historical"
model_id = config["model_id"]            # "CanESM5"
# print(config)

model_id2 = model_id.replace("_" , "-")   # ACCESS-ESM1-5


##############################################################################
##############################################################################
# situation = "historical"
# model_id = "ACCESS_ESM1_5"



# 存放每个年份特征的文件夹
father_floder = r"{}\feature_process\{}".format(get_dir(4) , situation)

########################################
# 这里写个自动获取层数的代码
mrsfl_lyr = get_mrsfl_lyr()
mrsll_lyr = get_mrsll_lyr()
tsl_lyr = get_tsl_lyr()


# 自动获取数据时间范围
evspsbl_timeSpan = get_evspsbl_timeSpan()
mrsfl_timeSpan = get_mrsfl_timeSpan()
mrsll_timeSpan = get_mrsll_timeSpan()
pr_timeSpan = get_pr_timeSpan()
tas_timeSpan = get_tas_timeSpan()
tsl_timeSpan = get_tsl_timeSpan()



# 获取gr、gn还是gr1
gnr1 = get_gn_or_gr(model_id)

# 获取模式方案
expId = get_experi_id(model_id)


for year in range(2000 , 2015):

    # year = 2001

    # # 获取所有的tif
    # #########################################################################################################
    # tifs_path = r"G:\global_wetland_forecast\ACCESS_ESM1_5\feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment"
    # # tifs_path = r"E:\Desktop\滨海湿地生态质量评估指标与任务进程\影响因素_行列号对齐_相减\土地利用变化_相加"
    # tifs = get_file_path(floder_path = tifs_path , suffix = ".tif")
    # print(tifs)
    # # 这里是将非分类的数据也放进来

    # 根据上面那个输出结果，手动调整路径
    # 一共13+15=28个特征
    tifs = [f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\evspsbl\\evspsbl_Amon_{model_id2}_{situation}_{expId}_{gnr1}_{evspsbl_timeSpan}_{year}_max_wetlandMask.tif',  
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\ga2\\ga2_block_size_59_59_mean_enlarge10000_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsfl\\mrsfl_layer_1\\mrsfl_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsfl_timeSpan}_第1层共{mrsfl_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsfl\\mrsfl_layer_2\\mrsfl_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsfl_timeSpan}_第2层共{mrsfl_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsfl\\mrsfl_layer_3\\mrsfl_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsfl_timeSpan}_第3层共{mrsfl_lyr}层_{year}_max_wetlandMask.tif', 

    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsll\\mrsll_layer_1\\mrsll_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsll_timeSpan}_第1层共{mrsll_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsll\\mrsll_layer_2\\mrsll_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsll_timeSpan}_第2层共{mrsll_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\mrsll\\mrsll_layer_3\\mrsll_Emon_{model_id2}_{situation}_{expId}_{gnr1}_{mrsll_timeSpan}_第3层共{mrsll_lyr}层_{year}_max_wetlandMask.tif', 

    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\pr\\pr_Amon_{model_id2}_{situation}_{expId}_{gnr1}_{pr_timeSpan}_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\tas\\tas_Amon_{model_id2}_{situation}_{expId}_{gnr1}_{tas_timeSpan}_{year}_max_wetlandMask.tif', 
    # f'E:\\Desktop\\全球湿地变化建模\\其他年份的特征数据处理\\{year}\\特征数据_聚合年度数据_行列号对齐\\true_wetland_fraction\\WAD2M_wetlands_2000-2020_025deg_Ver2.0_{year}_mean_湿地面积比例掩膜.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\tsl\\tsl_layer_1\\tsl_Lmon_{model_id2}_{situation}_{expId}_{gnr1}_{tsl_timeSpan}_第1层共{tsl_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\tsl\\tsl_layer_2\\tsl_Lmon_{model_id2}_{situation}_{expId}_{gnr1}_{tsl_timeSpan}_第2层共{tsl_lyr}层_{year}_max_wetlandMask.tif', 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\tsl\\tsl_layer_3\\tsl_Lmon_{model_id2}_{situation}_{expId}_{gnr1}_{tsl_timeSpan}_第3层共{tsl_lyr}层_{year}_max_wetlandMask.tif', 


    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3ann\\c3ann_states_{year}_max_wetlandMask.tif' ,
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3nfx\\c3nfx_states_{year}_max_wetlandMask.tif' ,
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3per\\c3per_states_{year}_max_wetlandMask.tif' ,
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c4ann\\c4ann_states_{year}_max_wetlandMask.tif' ,
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c4per\\c4per_states_{year}_max_wetlandMask.tif' ,
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3ann\\irrig_c3ann_management_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3nfx\\irrig_c3nfx_management_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3per\\irrig_c3per_management_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c4ann\\irrig_c4ann_management_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c4per\\irrig_c4per_management_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\pastr\\pastr_states_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\primf\\primf_states_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\secdf\\secdf_states_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\secdn\\secdn_states_{year}_max_wetlandMask.tif' , 
    f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\urban\\urban_states_{year}_max_wetlandMask.tif' , 
    ]


    # 先判断一下所有的tif行列号是否相同
    same_rowColumns(tifs)


    print(f"----------------------------------{year}年-正在获取y中无nan的数据以及行列号----------------------------------")
    # 标签路径
    y_folder = f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\true_wetland_fraction\\WAD2M_wetlands_2000-2020_025deg_Ver2.0_{year}_max_wetlandMask.tif'

    y_feature , y_nodatavalue = get_tif_information(y_folder)[-2:]
    y_feature = y_feature.astype(float)
    y_feature[y_feature == y_nodatavalue] = np.nan

    non_nan_indices = he_findNumIndex(y_feature , num = "nan")

    print("non_nan_indices:" , non_nan_indices)


    # 根据这个y非Nan的行列号 找到y中所有不是nan的数据
    '''
    y_feature是二维的，其实就是含有nan的im_data
    '''
    result = he_findValueAccordingIdx(non_nan_indices , y_feature , idx_row = 0 , idx_col = 1)
    '''
    这里返回的result第一列是行号，第二列是列号，第三列是y_feature对应的行列号的值
    [第一列：行号 ，第二列：列号 ， 第三列：]
    '''
    del y_feature

    print(result)
    print(result.shape)

    '''   这里是当像素或者样本量太大，就一个一个写出npy即可

    # 用这个索引号去采集X
    for tif in tifs:
        feature , x_nodatavalue = get_tif_information(tif)[-2:]

        shapes.append(feature.shape)

        feature = feature.astype(np.float32)
        feature[feature == x_nodatavalue] = np.nan
        # result是三列数据，第一列行号，第二列列号，第三列是y的数据，经过这一步，就会变为四列数据，最后一列就是当y无nan像素上的值
        sample_data = he_findValueAccordingIdx(result , feature , idx_row = 0 , idx_col = 1)

        print(sample_data)
        print(sample_data.shape)

        # break

        # 这里写出最好
        output_father = r"E:\Desktop\Python改变地球\A全球湿地研究\3_0写出干净的采样数据\arrOutput\arrOutput"
        file_name = os.path.basename(tif).rsplit("." , 1)[0] + ".npy"
        file = os.path.join(output_father , file_name)
        np.save(file = file, arr = sample_data)
        print(f"{file} ------------------------> successfully saved!")
        # break
        del x_nodatavalue , feature
    '''


    print(f"----------------------------------{year}年-正在采样特征----------------------------------")
    # 因为这里的样本不多，我们直接在一个数组上写出

    # 用这个索引号去采集X
    for tif in tifs:
        feature , x_nodatavalue = get_tif_information(tif)[-2:]

        feature = feature.astype(np.float32)
        feature[feature == x_nodatavalue] = np.nan
        # result是三列数据，第一列行号，第二列列号，第三列是y的数据，经过这一步，就会变为四列数据，最后一列就是当y无nan像素上的值
        result = he_findValueAccordingIdx(result , feature , idx_row = 0 , idx_col = 1)

        # print(result)
        # print(result.shape)

        # break

    del x_nodatavalue , feature



    # 再写一个用这个去采集空间编号的   每年都要采集
    # 先获取空间编号的数据
    spatial_id_path = os.path.join(get_dir(5) , r"生成空间分块交叉验证的代码\ouput_npy\sptial_id.npy")

    spatial_id_arr = np.load(spatial_id_path)

    # 最后一列就是空间编号
    result = he_findValueAccordingIdx(result , spatial_id_arr , idx_row = 0 , idx_col = 1)

    print("(3行号列号标签+28特征+1列空间编号)采样包含nan的结果：" , result)
    print("(3行号列号标签+28特征+1列空间编号)采样包含nan的结果的shape：" , result.shape)


    # # 这里写出最好
    # output_father = r"E:\Desktop\Python改变地球\A全球湿地研究\3_0写出干净的采样数据\arrOutput"
    # # file_name = os.path.basename(tif).rsplit("." , 1)[0] + ".npy"
    # file_name = f"含有nan的包含y和所有特征的样本_{year}.npy"
    # file = os.path.join(output_father , file_name)
    # np.save(file = file, arr = result)
    # print(f"{file} ------------------------> successfully saved!")



    print(f"----------------------------------{year}年-正在清除特征中有nan的行----------------------------------")
    # 去除nan行
    data_cleaned = delete_nan_RowsOrColumns(array = result , axis = 1)
    print("采样不包含nan的结果：" ,data_cleaned)
    print("采样不包含nan的结果的shape：" , data_cleaned.shape)

    '''
    (119910, 38)
    第一列行号，第二列列号，第三列是y，后面的都是特征   剩余34个自然特征 + 15个人类活动特征
    '''

    ####################################################################################################################
    he_chdir()

    # 这里输出的只是一年的可以用于训练的数据  后续还要经过   “2_main_20002014年所有样本合成”
    data_cleaned_name = r".\arrOutput\trainDataSpatialId_{}_20002014_noneNanData_{}_max.npy".format(model_id , year)
    create_fa_dir_noneDelete(data_cleaned_name)  # 防止这个输出文件不存在文件夹
    np.save(data_cleaned_name , data_cleaned)
    print(f"{data_cleaned_name} --------------------> successfully!")




