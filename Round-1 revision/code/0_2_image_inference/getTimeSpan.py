from he_utils import get_dir , get_file_path
import os



# 主要是获取有些tif的时间范围 ，有的是断开的


def get_evspsbl_timeSpan():

    evspsbl_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\evspsbl")
    return get_file_path(evspsbl_floder)[0].rsplit("_" , 4)[1]



def get_mrsfl_timeSpan():

    mrsfl_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\mrsfl\mrsfl_layer_1")
    return get_file_path(mrsfl_floder)[0].rsplit("_" , 5)[1]


def get_mrsll_timeSpan():

    mrsll_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\mrsll\mrsll_layer_1")
    return get_file_path(mrsll_floder)[0].rsplit("_" , 5)[1]

def get_pr_timeSpan():

    pr_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\pr")
    return get_file_path(pr_floder)[0].rsplit("_" , 4)[1]


def get_tas_timeSpan():

    tas_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\tas")
    return get_file_path(tas_floder)[0].rsplit("_" , 4)[1]


def get_tsl_timeSpan():

    tsl_floder = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\tsl\tsl_layer_1")
    return get_file_path(tsl_floder)[0].rsplit("_" , 5)[1]


# print(get_evspsbl_timeSpan())
# print(get_mrsfl_timeSpan())
# print(get_mrsll_timeSpan())
# print(get_pr_timeSpan())
# print(get_tas_timeSpan())
# print(get_tsl_timeSpan())
