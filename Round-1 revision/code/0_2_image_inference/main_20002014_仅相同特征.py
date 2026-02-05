from readAndWriteGeotif import *
from delNanRowOrCol import *
from insertRowIdx import *
from findRowColIdx import *
from readGeotifWithBlock import *
from addRowAndColIdx import *
from processBlockSize import *
from getFeaArrBlocks import *
from modelPredict import *
# from modelPredict_dataframe import *
from convertNdarrayFromFloat2Int import *
from compositeImg import *
from getFeaArrBlocks import *
from sameRowColumns import *
import joblib
from joblib import Parallel, delayed
import numpy as np
# import time
import os
# import json
from he_utils import get_dir , load_from_json , he_chdir , create_dir
from getLyrNum import *
from getTimeSpan import *
from getGnOrGr import get_gn_or_gr
from getExperId import get_experi_id




################################################################################################
version = "v3"




he_chdir()
config = load_from_json(r"..\config.json")
# print(config)
model_id = config["model_id"]

model_id2 = model_id.replace("_" , "-")   # ACCESS-ESM1-5

# '''
# 换模型名称即可
# '''
# model_id = "ACCESS_ESM1_5"


situation = "historical"
model_abbreviation = "RF"
sta = "max"
# 存放每个年份特征的文件夹

father_floder = r"{}\feature_process\{}".format(get_dir(4) , situation)



# 记载训练好的模型
################################################################################################################################
fa_fa_dir = get_dir(num = 2)  # 获得上两级目录
print(fa_fa_dir)
#############################################这里是20002014###################################################################################
model_name = r"{}\0_1从空间划分训练集和测试集\model\{}_{}_{}_spatialCV_20002014_sameFeatures_{}.joblib".format(fa_fa_dir , model_id , sta , model_abbreviation , version)
model = joblib.load(model_name)

# 加载最佳参数模型   一般是使用了网格搜索，才会在模型中存储很多参数
best_model = model.best_estimator_


# 存放推理的tif的文件夹
#############################################这里是20002014###################################################################################
fa_ouput = r"{}\prediction_20002014SameFeature_{}_{}".format(get_dir(4) , model_id , version)
# 检查文件夹是否存在
if not os.path.exists(fa_ouput):
    # 创建新的文件夹
    os.mkdir(fa_ouput)
    print(f"{fa_ouput} Folder created.")


fa_ouput_situation = r"{}\{}".format(fa_ouput , situation)
create_dir(fa_ouput_situation)
ouput_pre_floder = r"{}\{}_{}_{}_{}_output_tif".format(fa_ouput_situation , model_id  , situation , sta , model_abbreviation)
create_dir(ouput_pre_floder)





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


#############################################这里是20002014###################################################################################
for year in range(2000 , 2015):

    ################################################################################################################################
    # year = 2000

    # 一共22+15=37个特征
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


    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3ann\\c3ann_states_{year}_max_wetlandMask.tif' ,
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3nfx\\c3nfx_states_{year}_max_wetlandMask.tif' ,
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c3per\\c3per_states_{year}_max_wetlandMask.tif' ,
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c4ann\\c4ann_states_{year}_max_wetlandMask.tif' ,
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\c4per\\c4per_states_{year}_max_wetlandMask.tif' ,
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3ann\\irrig_c3ann_management_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3nfx\\irrig_c3nfx_management_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c3per\\irrig_c3per_management_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c4ann\\irrig_c4ann_management_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\irrig_c4per\\irrig_c4per_management_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\pastr\\pastr_states_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\primf\\primf_states_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\secdf\\secdf_states_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\secdn\\secdn_states_{year}_max_wetlandMask.tif' , 
    # f'{father_floder}\\{year}\\feature_data_aggregation_rowColumnAlignment\\urban\\urban_states_{year}_max_wetlandMask.tif' , 
    ]


    # 先分块，防止一次处理内存不够，然后块内再切割进行多进程计算

    # 注意要推理的这样图像行列号一定要对齐，和不和之前训练年份的Y对齐其实不重要，
    # 因为只要对齐，像素上有值，就能正向计算出值了，但是何宝师觉得最好和之前的分辨率一致
    # 因为有不是CMIP6的数据，比如ga2，所以还是采样到之前的分辨率更好一点。
    # 最好先检查一下所有的tif的shape都是样的，也就是行列号一致！  如果百分百确定行列号一致，则可注释掉
    # 没有返回值，如果行列号不一致会直接报错
    same_rowColumns(tifs)

    # 获取整个图像的行列
    x_size , y_size , im_geotrans, im_proj = get_tif_information3(tifs[0])

    # 分块读取 每块内部使用模型推理
    # 分成5*5块运算，每块内部使用多进程计算    # 实质是控制内存
    # 定义块数
    ################################################################################################################################
    block_list = [1,1]
    (y_block_size , x_block_size) = process_block_size2((y_size , x_size) , block_list)


    # 定义块内预测的时候切成多少份
    '''
    因为待切的数据是二维的[rowIdx(列向量) , feature1(列向量) , feature2(列向量) , feature3(列向量)....]
    '''
    ################################################################################################################################
    block_list_joblib = [1 , 1]   # 开启的进程数要处理多少份任务

    ################################################################################################################################
    n_jobs = 1   # 需要开启多少个进程
    # n_jobs = os.cpu_count() - 1
    # n_jobs = int(os.cpu_count() * 0.9)          # 90%的核心计算

    jobs = block_list_joblib[0] * block_list_joblib[1]       # 任务总数
    batch_size = max(1 , (jobs + n_jobs - 1) // n_jobs)      # 这个公式通用的


    sub_im_arrays = []


    # 循环遍历块
    with tqdm(total=block_list[0] * block_list[1] , desc="Processing", unit="iteration") as pbar:
        # 这里的双循环是为了获取每个块的数据
        for y in range(0, y_size, y_block_size):       # 总行数
            for x in range(0, x_size, x_block_size):   # 总列数

                x_offset = x
                y_offset = y
                x_size_subset = min(x_block_size, x_size - x_offset)  # 列数   这是防止边上的那些子集不完整  但其实超过了也没事
                y_size_subset = min(y_block_size, y_size - y_offset)  # 行数

                # 装每次特征的list
                sub_features = []

                # 这里tifs都是特征
                for file in tifs:
                    # 读取子集数据
                    subset_im_data , nodatavalue = get_tif_subsetData(file , x_offset, y_offset, x_size_subset, y_size_subset)
                    subset_im_data = subset_im_data.astype(float)
                    subset_im_data[subset_im_data == nodatavalue] = np.nan

                    # 开始组装每个特征的子集
                    # 这里的subset_im_data[np.newaxis,:,:]是为将subset_im_data从一个二维的数据变为三维的，方便后续所有的特征都堆叠在一起
                    sub_features.append(subset_im_data[np.newaxis,:,:])

                # 直接拼接成sub三维的样子
                # 三维的数据
                sub_feature3D = np.concatenate(sub_features , axis = 0)
                print(sub_feature3D)
                print(sub_feature3D.shape)

                # 每块内的数据再分块用于多进程并行计算
                blocks = get_Arr3_blocks(arr = sub_feature3D , block_list = block_list_joblib)

                # --------------------------------利用训练好的模型开始预测----------------------------------------------------------------
                # 开始多进程预测计算
                '''
                sub_im_arrays_blocks的数量和格式与blocks一样的：
                [[分块后每个块内再分块0：由于是推理后的数据，所以是二维的] , [分块后每个块内再分块1：由于是推理后的数据，所以是二维的]...]
                '''
                sub_im_arrays_blocks = Parallel(n_jobs = n_jobs , batch_size = batch_size)(delayed(modelPredict_And_recoveImg)(best_model , sub_sub_featrues3D) for sub_sub_featrues3D in blocks) # sub_sub_featrues3D就是块内再分块的三维特征数据
                
                sub_im_arrays.append(sub_im_arrays_blocks)
                
                pbar.update(1)       # 更新进度条

    print("joblib处理完毕，开始拼装数据......................")


    # 这里sub_im_arrays跑完后要么拷贝一份，要么写到磁盘上  修改数据类型 直接在原数组上修改


    ################################################################################################################################
    setNodataValue = None

    # --------------------------------------如果区域不大，不必进行此操作（这里直接注释掉即可）--------------------------  防止全国的数据过大，将数据转为int型存贮----------------------------------------


    '''################## 需要转换时打开这里面的注释 ##################
    # 这里改成uint8吧！！   [0 - 255]
    convert_type = np.uint8
    setNodataValue = np.iinfo(convert_type).max   # 255    # 用的是np.uint8的最大值当做nodata值，因为如果是0的话会和计算中出现的0值混淆
    # 函数中没有开辟新的数组，所以没有返回值，直接在内存中操作的
    # 这个函数会将所有的nan转为convert_type的最大值！！！！！！！！
    convert_arr_from_float2int(sub_im_arrays , enlargement_factor = 1 , convert_type = convert_type)     # 分类数据不用扩大
    '''################## 需要转换时打开这里面的注释 ##################


    # 这一步最后在训练得到结果就存储
    # 这里最好将转换后的数据存到磁盘中
    # 使用 numpy.savez() 将这个嵌套列表保存到一个压缩文件中
    # 保存每个子列表中的数组到单独的文件
    # for i, sublist in enumerate(sub_im_arrays):
    #     for j, array in enumerate(sublist):
    #         np.save(f'E:\\Desktop\\Python改变地球\\环渤海湾支持向量机识别滨海范围20231110\\saveArr\\array_{i}_{j}.npy', array)
    # --------------------------------------如果区域不大，不必进行此操作--------------------------  防止全国的数据过大，将数据转为int型存贮----------------------------------------


    # 处理sub_im_arrays中数据，还原回一整个image
    '''
    sub_im_arrays
    注意这里面都是list格式的，除了最里面那层是二维的ndarray
    [
    [[分块后每个块内再分块0：由于是推理后的数据，所以是二维的] , [分块后每个块内再分块1：由于是推理后的数据，所以是二维的]...] , 
    [[分块后每个块内再分块0：由于是推理后的数据，所以是二维的] , [分块后每个块内再分块1：由于是推理后的数据，所以是二维的]...]
    ......
    ]
    '''

    for index , arr_list in enumerate(sub_im_arrays):   # arr_list每个都是list  , 里面有block_list_joblib的row*col个数据
        # 直接在原sub_im_arrays上操作，减小内存开销
        sub_im_arrays[index] = composite_img(arr_list , block_list_joblib)

    # 此时sub_im_arrays中有block_list[0] * block_list[1]个数据，每个都是合成的二维数据

    # 这里的块肯定都是对上的  但是也可能出现
    # 再合成最终的im_data
    final_data = composite_img(arr_list = sub_im_arrays , block_list_joblib = block_list)

    print("final_data.shape:" , final_data.shape)


    # 合成tif
    if final_data.shape == (y_size , x_size):

        # 转为tif
        ########################################################################################################################################
        name = r"{}\{}_{}_{}_wetland_fraction_{}_{}".format(ouput_pre_floder , model_id , sta, model_abbreviation , situation ,  year)
        mat = final_data

        if setNodataValue is None:

            # 我们在这里设置一下nan的值，不然在arcgis中显示就会一片黑色，还要用栅格计算器给nan重新赋值
            nodata_value = 1000000
            final_data[np.isnan(final_data)] = nodata_value

            array_to_tif2(name = name , mat = mat , im_geotrans = im_geotrans ,im_proj = im_proj , nodata_value = nodata_value)

            # array_to_tif(name = name , mat = mat , im_geotrans = im_geotrans ,im_proj = im_proj)
        else:

            # final_data中的nan设置为

            array_to_tif2(name = name , mat = mat , im_geotrans = im_geotrans ,im_proj = im_proj , nodata_value = setNodataValue)
        print(f"{name} -----------------> successed！")


    else:
        raise ValueError(f"final_data.shape is {final_data.shape}, but expected ({y_size},{x_size}).")
        # print("final_data.shape is not correct!")


















