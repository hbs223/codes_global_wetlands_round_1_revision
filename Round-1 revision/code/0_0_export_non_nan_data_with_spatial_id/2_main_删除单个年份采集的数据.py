import os
import shutil
from he_utils import he_chdir


# 主要是为了上传服务器方便


he_chdir()
folder_path = r".\arrOutput"  # 你的文件夹路径

# 先判断文件夹是否存在，防止报错
if os.path.exists(folder_path):
    try:
        shutil.rmtree(folder_path)
        print(f"成功删除: {folder_path}")
    except Exception as e:
        print(f"删除失败: {e}")
else:
    print("文件夹不存在，无需删除")


