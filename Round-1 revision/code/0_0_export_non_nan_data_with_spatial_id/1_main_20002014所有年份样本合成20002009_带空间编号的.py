import os
import numpy as np
from he_utils import he_chdir , load_from_json

he_chdir()
config = load_from_json('..\\config.json')
situation = config["situation"]          # "historical"
model_id = config["model_id"]            # "CanESM5"
# model_id = "ACCESS_ESM1_5"


npys = [r".\arrOutput\trainDataSpatialId_{}_20002014_noneNanData_{}_max.npy".format(model_id , year) for year in range(2000 , 2010)]
print(npys)


all_data = None

data_num = 0
for npy in npys:

    if all_data is None:
        all_data = np.load(npy)
        num = len(all_data)
        data_num += num

    else:
        year_data = np.load(npy)
        all_data = np.concatenate([all_data, year_data]  ,axis = 0)
        num = len(year_data)
        data_num += num

print("2000-2009年所有样本量：" , data_num)
print(all_data.shape)


saveName = r".\finalDataArr\trainDataSpatialId_{}_20002009_noneNanData_all_max.npy".format(model_id)
np.save(saveName , all_data)
print(f"{saveName} ----------> successfully！")












