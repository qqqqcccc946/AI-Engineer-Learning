import json
import os  # 保留旧接口：故障注入测试通过此模块对象替换 fsync/replace。
import sys
from pathlib import Path

# 按文件路径动态加载时，Python 不会自动将此目录加入模块搜索路径。
_module_dir = str(Path(__file__).resolve().parent)
if _module_dir not in sys.path:
    sys.path.insert(0, _module_dir)

from model_manager.storage import save_models, load_models

models = [
    {"name": "GPT", "score": 95},
    {"name": "Claude", "score": 88},
    {"name": "Gemini", "score": 92},
    {"name": "DeepSeek", "score": 85}
]


def show_models(models):
    for model in models:
        print(f"{model['name']}: {model['score']}分")


def add_model(models, name, score):
    # 新增 1：名称必须是字符串，且不能是空字符串或纯空白。
    if not isinstance(name, str) or not name.strip():
        raise ValueError("模型名称必须是非空字符串")

    # 新增 2：评分必须是整数或浮点数；bool 是 int 的子类，需要单独排除。
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise ValueError("评分必须是整数或浮点数，不能是布尔值")

    # 新增 3：评分范围包含 0 和 100。
    if not 0 <= score <= 100:
        raise ValueError("评分必须在0到100之间")

    # 原有追加操作：只有全部校验通过后才修改列表。
    models.append({"name": name, "score": score})

def input_score():
    while True:
        try:
            score = float(input("请输入模型评分："))

            if not 0 <= score <= 100:
                raise ValueError("评分必须在0到100之间")

            return int(score) if score.is_integer() else score

        except ValueError as error:
            print(f"输入错误，请重新输入")                
# 测试代码
# 测试代码
# 第一步：启动时读取历史数据
#models = load_models()
# 第二步：显示已有数据
#print("当前模型：")
#show_models(models)
# 第三步：添加新模型
#add_model(models, "ccc", 98)
# 第四步：保存更新后的数据
#save_models(models)
# 第五步：显示最终结果
#print("更新后的模型：")
#show_models(models)
#任务c测试
# 任务 C 测试
if __name__ == "__main__":
    try:
        models = load_models()
    except json.JSONDecodeError as error:
        raise SystemExit(f"加载失败，程序已停止：{error}") from error
    print("加载结果：", models)
    print("数据类型：", type(models))
