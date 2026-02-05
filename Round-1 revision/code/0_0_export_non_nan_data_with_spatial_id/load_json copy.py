import json
import os




# 读取配置文件
def load_config(config_file):
    with open(config_file, 'r') as file:
        config = json.load(file)
    return config



# 将工作目录切换到当前py文件的文件夹    便于使用相对路径
def he_chdir():
    
    # 获取当前脚本文件的绝对路径，并提取其所在的文件夹路径
    # print(os.path.abspath(__file__))    

    # 获取这个py文件所有在文件夹绝对路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # print(script_dir)
    # 将当前工作目录切换到脚本所在的文件夹
    os.chdir(script_dir)






