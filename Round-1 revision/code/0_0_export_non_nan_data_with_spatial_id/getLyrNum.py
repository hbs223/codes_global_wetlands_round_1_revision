from he_utils import get_dir
import os




def get_mrsfl_lyr():

    mrsfl_dir = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\mrsfl")
    lyr_ = os.listdir(mrsfl_dir)
    return len(lyr_)


def get_mrsll_lyr():

    mrsfl_dir = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\mrsll")
    lyr_ = os.listdir(mrsfl_dir)
    return len(lyr_)


def get_tsl_lyr():

    mrsfl_dir = os.path.join(get_dir(4) , r"feature_process\historical\2000\feature_data_aggregation_rowColumnAlignment\tsl")
    lyr_ = os.listdir(mrsfl_dir)
    return len(lyr_)





