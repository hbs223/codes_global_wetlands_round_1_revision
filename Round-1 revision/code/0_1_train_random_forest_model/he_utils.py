import os
import fnmatch
import shutil
import json



# ========================================================================== ① json和路径操作部分 =========================================

'''
# ----------------------------- 保存为json文件 -----------------------------

with open("missing_oids.json" , "w", encoding="utf-8") as f:
    # json.dump(missing_oids, f, ensure_ascii=False, indent=2)    # ensure_ascii=False → 确保写出的 JSON 里中文不转义（虽然你这里只有数字，也可以习惯性加上）     indent=2 → 让 JSON 文件更易读，每行缩进 2 个空格。
    json.dump(missing_oids , f)



# ----------------------------- 读取json文件 -----------------------------
下面的load_config已经封装成函数了，但是这里还是需要学习一下如何读取

with open(config_file, 'r') as file:
    config = json.load(file)

'''






'''
0表示当前py文件路径
1表示当前py文件目录
2表示前py文件目录 的 目录
...

其实就看着左边的目录结构就行


return的是我们的目录

get_dir(1)就是当前py文件的目录

'''
def get_dir(num):

    # 当前py文件目录
    py_file = os.path.abspath(__file__)

    if num == 0:
        return py_file
    
    else:
        for i in range(num):


            # 获取当前文件的目录
            py_file = os.path.dirname(py_file)
        

        return py_file



def save_to_json(data , jsonPath ,  indent = None, ensure_ascii = False):
    """
    将 Python 对象保存为 JSON 文件          任意 Python 对象 (list, dict, int, str, ...)
    
    参数:
        data: 任意 Python 对象 (list, dict, int, str, ...)
        filepath: 输出 JSON 文件路径 (str)
        indent: 缩进，默认 2，设为 None 可压缩输出       当是字典那种键值对的时候，用indent=2就看起来更舒服  想要读取的时候美观一点就可以用indent = 2这个设置
        ensure_ascii: 默认 False，保证中文不转义  


        ensure_ascii 参数
        默认是 True
        → 所有非 ASCII 字符（比如中文）都会被转义成 \\uXXXX 的形式。
        → 文件里不会直接看到汉字，而是 Unicode 编码。

        设为 False
        → 可以直接在 JSON 文件里看到中文（或者其他非 ASCII 字符）
    """

    with open(jsonPath , "w" , encoding="utf-8") as f:
        json.dump(data , f, ensure_ascii=ensure_ascii, indent=indent)
    print(f"已写入 JSON 文件 ----------------------> {jsonPath}")


# 读取配置文件
def load_from_json(jsonPath):
    with open(jsonPath, 'r' , encoding="utf-8") as file:
        config = json.load(file)
    return config



'''一套输出连招

# 输出XXX格式
he_chdir()
###########################修改这里的输出文件夹和文件名即可#########################
output_name = r"ouput_npy\sptial_id.npy"
# print(get_file_folder(output_name))
create_dir_noneDelete(get_file_folder(output_name))

print(f"{output_name} -----------------------------------> √√√√√√ successfully!")

'''

# 将工作目录切换到当前py文件的文件夹    便于使用相对路径
def he_chdir():
    
    # 获取当前脚本文件的绝对路径，并提取其所在的文件夹路径
    # print(os.path.abspath(__file__))    

    # 获取这个py文件所有在文件夹绝对路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # print(script_dir)
    # 将当前工作目录切换到脚本所在的文件夹
    os.chdir(script_dir)



def print_log(output_name):

    print(f"{output_name} -----------------------------------> √√√√√√ successfully!")




# ==================================================================== ② 文件操作部分 =======================================================



'''
只能获得文件夹下后缀为.tif或者其他的文件，而子文件夹及其子子文件夹下就不行了
一般用这种方式就够了
'''
def get_filepaths(folder_path , suffix = ".tif"):
    # 指定文件夹路径
    # folder_path = '/path/to/your/folder'  # 请替换为您的文件夹路径
    # 后缀
    # suffix = '.npy'
    # 获取文件夹中后缀为.npy的文件路径列表
    files = [os.path.join(folder_path, filename) for filename in os.listdir(folder_path) if filename.endswith(suffix)]

    return files


'''
这可以找到文件夹下所有的（包含子文件夹下）后缀为   .xlsx , .tif等文件，返回路径列表
'''
def get_file_path(floder_path , suffix = ".tif"):  # 这里默认是找到文件下所有tif结尾的文件（包含子文件夹）
    file_list = []
    for file_path,sub_dirs1,files in os.walk(floder_path):
        # print(file_path,sub_dirs1,files)
        # print("-"*60)
        for file in files:
            # print(file)
            if file.endswith(suffix):
                tif_full_path = file_path + '\\' + file
                # tif_full_path = os.path.join(file_path , file)       # 这个和上面那行实现的效果是一样的
                # print(tif_full_path)
                file_list.append(tif_full_path)
    return file_list



'''
这可以找到文件夹下所有的（包含子文件夹下）后缀为   .xlsx , .tif等文件，并且符合某个模式的文件，返回路径列表
同时还可以找到符合某种模式文件
'''
def get_file_path_withPattern(floder_path , suffix = ".tif" , pattern = 'GLC_FCS30D_20002022_*_Annual.tif'):  # 这里默认是找到文件下所有tif结尾的文件（包含子文件夹）
    file_list = []
    for file_path,sub_dirs1,files in os.walk(floder_path):
        # print(file_path,sub_dirs1,files)
        # print("-"*60)
        for file in files:
            # print(file)
            if file.endswith(suffix):
                # pattern = 'GLC_FCS30D_20002022_*_Annual.tif'
                # 使用fnmatch.fnmatch函数判断文件是否符合这个模式
                if fnmatch.fnmatch(file , pattern):
                    tif_full_path = file_path + '\\' + file
                    # tif_full_path = os.path.join(file_path , file)       # 这个和上面那行实现的效果是一样的
                    # print(tif_full_path)
                    file_list.append(tif_full_path)
    return file_list



'''
给某个文件的名字加上一点文字
filename：文件路径
text：要加的字，这里在代码中是加在后面的
'''

def add_mask_to_filename(filename , text = "_掩膜"):
    base_name, extension = os.path.splitext(filename)
    new_filename = f"{base_name}{text}{extension}"
    return new_filename



'''
这里的shutil.rmtree能删除空文件夹及其里面所有的子空文件夹
这里删除文件就找不回来
'''
def create_dir(folder_name):

    # 检查文件夹是否存在
    if os.path.exists(folder_name):
        # 如果存在，则删除文件夹及其内容        os.rmdir只能删除空文件夹
        shutil.rmtree(folder_name)
        print(f"{folder_name} Folder removed.")


    # 创建新的文件夹
    os.mkdir(folder_name)
    print(f"{folder_name} Folder created.")



'''
e.g.

##################################### 可直接复制下面这个 #################################
he_chdir()
output_name = r".\output_excel\{}.xlsx".format(shp_name)
output_name_dir = os.path.dirname(output_name)
create_dir_noneDelete(output_name_dir)
################# 可能修改这里
shp1.to_excel(output_name, index=False)

print(f"{output_name} ----------------> successfully!")
##################################### 可直接复制上面这个 #################################

'''
def create_dir_noneDelete(folder_name):

    # 检查文件夹是否存在
    if not os.path.exists(folder_name):

        # 不存在就创建新的文件夹
        os.mkdir(folder_name)
        print(f"{folder_name} Folder created.")


# 创建某个文件或者文件夹的文件夹  ，我们想要创建一个输出文件的文件夹的时候，除了用上面那个注释里面的，也可以直接用这个，省事！
def create_fa_dir_noneDelete(file_path):

    output_name_dir = os.path.dirname(file_path)
    create_dir_noneDelete(output_name_dir)



def copy_file(src, dest):
    try:
        shutil.copy(src, dest)
        print(f"Copied {src} -----------------> {dest}")
    except IOError as e:
        print(f"Unable to copy file. {e}")


def get_file_name_extension(file_path):

    # 获取文件名和扩展名
    file_name, file_extension = os.path.splitext(os.path.basename(file_path))

    return file_name, file_extension


# 获取文件或者文件夹所在目录的路径
def get_file_folder(path):

    file_folder = os.path.dirname(path)

    return file_folder
    




# 这里是合并了getFiles和load_json中的代码，













