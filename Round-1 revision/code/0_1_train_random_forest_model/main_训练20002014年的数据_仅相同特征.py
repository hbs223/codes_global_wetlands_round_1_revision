import numpy as np
import pandas as pd
import os
import joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupShuffleSplit, GroupKFold, GridSearchCV
from sklearn.metrics import make_scorer, mean_squared_error, r2_score
from he_utils import he_chdir , get_dir , create_fa_dir_noneDelete , get_file_folder , load_from_json
import time 
import datetime



# 每次重新训练，修改这个version即可!!!
version = "v3"



# 获取模式参数
sta = "max"
model_abbreviation = "RF"
# model_id = "ACCESS_ESM1_5"
he_chdir()
model_id = load_from_json(r"..\config.json")["model_id"]     # ACCESS_ESM1_5




# 主要是从空间分块角度，在一堆数据中划分出获取训练集和测试集


# 1. 准备数据
print("读取数据......")
he_chdir()
# 先读取数据
##########################################################################################################################################################################
data = np.load(os.path.join(get_dir(2) , r"0_0写出干净的采样数据_带空间id的\finalDataArr\trainDataSpatialId_{}_20002014_noneNanData_all_max.npy".format(model_id)))
print(data)
print(data.shape)


# X_raw = data[:, 3:-1]  # 特征 (去掉前3列和最后一列)
X_raw = data[:, 3:16]  # 特征 前面13个特征是自然特征
y_raw = data[:, 2]     # 标签
groups_raw = data[:, -1] # 空间ID (0-2591)


# ================= 2. 外部划分: 训练集 vs 测试集 (30%) =======这里是先把全球的数据按照空间块划分=========
# 使用 GroupShuffleSplit 替代 train_test_split
print("正在进行空间划分 (70% 训练, 30% 测试)...")
gss = GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=42)

# 获取索引  ============这是得到训练集和测试集所有像素的索引=================
train_idx, test_idx = next(gss.split(X_raw, y_raw, groups=groups_raw))

# 根据索引切分数据
X_train, X_test = X_raw[train_idx], X_raw[test_idx]
y_train, y_test = y_raw[train_idx], y_raw[test_idx]
print(f"训练样本数:{X_train.shape[0]}")
print(f"测试样本数:{X_train.shape[1]}")
groups_train = groups_raw[train_idx]             # 【重点】训练集对应的空间ID号，后面CV要用！


# ================= 3. 构建 Pipeline =================
# 数值型特征预处理
numeric_features = list(range(0, X_train.shape[1])) # 所有特征都是数值型   [0,...,最后一列索引]

preprocessor = ColumnTransformer(
    transformers=[('num', StandardScaler(), numeric_features),], 
    remainder='passthrough')


pipe_rf = Pipeline([
    ('preprocessor', preprocessor),
    ('rf', RandomForestRegressor(random_state=42, n_jobs=-1)) # 建议在这里加上 n_jobs=-1
])


# ================= 4. 定义参数网格 =================
# v3
param_grid = {
    'rf__n_estimators': [100 , 200 , 300 , 400 , 500],       # 一般越多越好
    'rf__max_depth': [10, 20, 30, None],           # 允许更深
    'rf__min_samples_leaf': [2, 3 , 5, 10],  # 允许更细微的划分
    'rf__min_samples_split': [2, 3 , 4 , 5, 8, 10], 
    'rf__max_features': ['sqrt', 'log2', None] # 关键！尝试 None，即每次分裂看所有特征
}


# ================= 5. 定义内部评分与验证策略 =================
scoring = {
    'MSE': make_scorer(mean_squared_error, greater_is_better=False),
    'R2': make_scorer(r2_score)
}



# 【改动点】这里使用 GroupKFold 替代 KFold
gkf = GroupKFold(n_splits=5)


# ================= 6. 配置 GridSearchCV =================
grid_search = GridSearchCV(
    estimator=pipe_rf,
    param_grid=param_grid,
    scoring=scoring,
    cv=gkf,           # 【改动点】传入 GroupKFold 对象
    verbose=3,
    n_jobs=1,         # 【注意】如果 RF 内部开了 n_jobs=-1，这里建议设为 1 或 2，防止死机
    refit='R2'
)


# ================= 7. 训练 (Fit) =================
print("开始网格搜索训练...")
start_time = time.time()   # 开始计时
# 【核心改动点】必须传入 groups 参数！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！！会分出来的训练集的组分成5大组，每次训练4大组数据，然后用剩下1大组数据去验证结果
grid_result = grid_search.fit(X_train, y_train, groups=groups_train)

# 训练结束时间
end_time = time.time()
elapsed_seconds = end_time - start_time

# 格式化时间 (变成 时:分:秒)
# 例如：3605 秒 -> "1:00:05"
training_duration = str(datetime.timedelta(seconds=int(elapsed_seconds)))

print(f"训练完成！耗时: {training_duration}")




best_params = grid_search.best_params_
print("\n" + "="*50)
print(f"🎉 网格搜索完成！最佳参数组合如下:")
for param_name, param_value in best_params.items():
    print(f"  -> {param_name}: {param_value}")
print("="*50 + "\n")



# ================= 8. 获取最优训练模型的5折R2 =================
# 8.1. 获取最佳模型的索引号
best_idx = grid_search.best_index_
results = grid_search.cv_results_

# 8.2. 提取 5 折的具体 R2 分数
# 你的 scoring 中定义的 key 是 'R2'，所以 grid_search 里的 key 是 split0_test_R2, split1_test_R2...
cv_r2_scores = []
n_splits = grid_search.n_splits_  # 这里会自动获取是 5 折

for i in range(n_splits):
    # 动态构建键名: split0_test_R2, split1_test_R2 ...
    key_name = f'split{i}_test_R2'
    score = results[key_name][best_idx]
    cv_r2_scores.append(score)

# 8.3. 计算标准差（衡量稳定性）
cv_mean = np.mean(cv_r2_scores)
cv_std = np.std(cv_r2_scores)
print(f"最佳参数的5折详细 R2: {cv_r2_scores}")
print(f"R2 稳定性: {cv_mean:.4f} ± {cv_std:.4f}")

# ================= 8. 输出与保存 =================
print(f"最佳交叉验证得分 (MSE): {grid_search.cv_results_['mean_test_MSE'][grid_search.best_index_]}")
print(f"最佳交叉验证得分 (R²): {grid_search.cv_results_['mean_test_R2'][grid_search.best_index_]}")



# 保存模型
he_chdir()
# model_id, sta, model_abbreviation 需要你之前定义好
################################################################################################################################################################
model_name = r'.\model\{}_{}_{}_spatialCV_20002014_sameFeatures_{}.joblib'.format(model_id, sta, model_abbreviation , version)
# print(get_file_folder(output_name))
create_fa_dir_noneDelete(model_name)
joblib.dump(grid_search, model_name)
print(f"{model_name} --------------------> successfully saved!!!")

# ================= 9. 最终评估 (使用独立的测试集) =================
# 注意：测试集是完全隔离的空间块，这里的 R2 才是真正的“泛化能力”
best_model = grid_search.best_estimator_
y_pred = best_model.predict(X_test)

mse_test_score = mean_squared_error(y_test, y_pred)
r2_test_score = r2_score(y_test, y_pred)

# 写日志
he_chdir()
################################################################################################################################################################
log_txt = r'output_log\train_{}_{}_20002014_log_sameFeatures_{}.txt'.format(model_id , model_abbreviation , version)
create_fa_dir_noneDelete(log_txt)
with open(log_txt, 'a' , encoding='utf-8') as file:
    file.write(f"\n{'='*20} Spatial CV Report {'='*20}\n")
    file.write(f"Model Path: {model_name}\n")
    
    # --- 写入时间 ---
    file.write(f"Training Duration: {training_duration}\n") # 
    # ----------------

    # --- 写入你刚才提取的详细分数 ---
    file.write(f"Best CV Mean R2: {cv_mean:.6f}\n")
    file.write(f"CV R2 Std (Stability): {cv_std:.6f}\n")
    file.write(f"Detailed 5-Fold R2: {cv_r2_scores}\n") # 把5个分数都写进去
    # -------------------------------
    
    file.write(f"Test Set MSE (External): {mse_test_score}\n")
    file.write(f"Test Set R² (External): {r2_test_score}\n")
    file.write(f"Best Params: {grid_search.best_params_}\n")

print(f"{log_txt} 日志写入完成")

print(f"测试集MSE得分: {mse_test_score}")
print(f"测试集R²得分: {r2_test_score}")



