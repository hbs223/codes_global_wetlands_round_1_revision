from tqdm import tqdm
import numpy as np




'''
sub_im_arrays:[[[adarry.shape=2dim] , [adarry.shape=2dim] , [adarry.shape=2dim]...] , [[adarry.shape=2dim] , [adarry.shape=2dim] , [adarry.shape=2dim]...] , [[adarry.shape=2dim] , [adarry.shape=2dim] , [adarry.shape=2dim]...]]
enlargement_factor = 1000000    放大系数
convert_type = np.int32         要转成的类型

没有返回值，直接在源数据上操作

np.uint16 的取值范围是从 0 到 65535（包括0和65535）
'''


def convert_arr_from_float2int(sub_im_arrays , enlargement_factor = 1 , convert_type = np.int16):

    # 获取 np.uint8 数据类型的最大、最小值
    min_int = np.iinfo(convert_type).min
    max_int = np.iinfo(convert_type).max

    error_num = 0

    with tqdm(total=len(sub_im_arrays) , desc="Processing", unit="iteration") as pbar:
        for memory_block in sub_im_arrays:

            for cpu_index , cpu_block in enumerate(memory_block):

                # 先判断块里面的数据是不是都是nan
                if np.isnan(cpu_block).all():       # 全都是nan直接转为
                    print("all NaN array has been transformed")

                    # 先将所有nan转为类型的数值范围最小大值        一般uint用最大值  防止计算结果中出现0和我们背景值0混淆
                    cpu_block[np.isnan(cpu_block)] = max_int

                    # 转为int型数组   这里实际上就是在原list读写了
                    memory_block[cpu_index] = cpu_block.astype(convert_type)

                else:                         #  不全是nan
                    cpu_block = cpu_block * enlargement_factor

                    # 开始转换数据格式 因为9*9 最多种类为81种  这里最好用int32  因为int16把握不住的     把握不住也要硬把握
                     # 最好判断数组中除去nan的最小值和最大值 ，判断转换的时候会不会溢出数值
                    min_vlaue = np.nanmin(cpu_block)
                    max_value = np.nanmax(cpu_block)


                    if min_vlaue >= min_int and max_value <= max_int:
                        print("can be transformed............")


                        # 先将所有nan转为类型的数值范围最大值   这样是防止int16在转换的时候会将nan转为0
                        cpu_block[np.isnan(cpu_block)] = max_int
                        # 转为int型数组   这里实际上就是在原list读写了
                        memory_block[cpu_index] = cpu_block.astype(convert_type)

                    else:
                        error_num += 1
                        print("error!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

            pbar.update(1)
            

    print("存在转换错误数组个数:",error_num)
    print("--------------------------数组转为int完毕！--------------------------------")
    
    # 这里不用return。因为就是在原数组中修改数据的  操作内存