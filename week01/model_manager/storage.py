"""JSON 数据加载与安全保存。路径相对于调用时的工作目录。"""

import json
import os
import tempfile
from pathlib import Path


def save_models(models):
    target = Path("models.json").resolve()
    temporary_path = None
    try:
        # 同目录确保替换发生在同一文件系统；关闭文件后再替换以兼容 Windows。
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=target.parent,
            prefix=".models-", suffix=".tmp", delete=False,
        ) as file:
            temporary_path = Path(file.name)
            json.dump(models, file, ensure_ascii=False, indent=4)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary_path, target)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    print("数据保存成功")


def load_models():
    try:
        with open("models.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("文件不存在")
        return []
    except json.JSONDecodeError as error:
        raise json.JSONDecodeError(
            f"models.json JSON 文件格式错误：{error.msg}", error.doc, error.pos
        ) from error
    
