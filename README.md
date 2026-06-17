# Python算法服务框架

一个轻量级、可扩展的Python算法服务框架，提供Flask Web服务、JSON数据验证、详细日志和comment变量追踪机制。

## 快速开始

```bash
pip install -r requirements.txt
python main.py
```

服务启动后访问 `http://localhost:5000/health` 检查状态。

## 如何添加新算法

### 1. 创建算法文件夹

在 `algo/` 下创建新文件夹，文件夹名即算法目录名：

```
algo/
├── average/          # 已有算法
│   ├── __init__.py
│   └── algorithm.py
├── fibonacci/        # 新算法
│   ├── __init__.py
│   └── algorithm.py
```

### 2. 编写 `__init__.py`

```python
from .algorithm import FibonacciAlgorithm
```

### 3. 编写 `algorithm.py`

继承 `AlgorithmBase`，定义 `name` 属性，实现 `run()` 方法：

```python
from typing import Dict, Any
from algo.base import AlgorithmBase


class FibonacciAlgorithm(AlgorithmBase):
    name = "fibonacci"

    def __init__(self):
        super().__init__()
        self.input_schema = {
            "type": "object",
            "properties": {
                "n": {"type": "integer", "minimum": 1}
            },
            "required": ["n"]
        }

    def run(self, data: Dict, context) -> Any:
        n = data["n"]
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return {"fibonacci": a}
```

### 4. 重启服务

算法会被自动发现并注册，无需修改任何其他文件。

## 必须实现的方法

| 方法 | 说明 | 是否必须重写 |
|------|------|-------------|
| `run(data, context)` | 核心算法逻辑 | **必须** |
| `validate_input(data, context)` | 自定义输入验证 | 否（默认透传） |
| `process(data, context)` | 数据预处理 | 否（默认透传） |
| `format_output(result, context)` | 格式化输出 | 否（默认 `{"result": result}`） |

## 必须定义的属性

| 属性 | 说明 |
|------|------|
| `name` | 算法注册名，用于 API 路由（如 `name = "fibonacci"` → `/api/fibonacci`） |

## 可选属性

| 属性 | 说明 |
|------|------|
| `input_schema` | JSON Schema，用于自动验证输入数据 |

## API 使用

```bash
# 调用算法
curl -X POST http://localhost:5000/api/fibonacci \
  -H "Content-Type: application/json" \
  -d '{"n": 10}'

# 查看所有已注册算法
curl http://localhost:5000/api/algorithms
```

## 项目结构

```
algo_base/
├── algo/                    # 算法模块
│   ├── base.py              # AlgorithmBase 基类
│   └── <algorithm_name>/    # 每个算法一个文件夹
│       ├── __init__.py
│       └── algorithm.py
├── core/
│   ├── registry.py          # 算法注册表
│   ├── service.py           # Flask 服务
│   ├── context.py           # 请求上下文
│   └── validator.py         # JSON Schema 验证
├── utils/
│   └── logger.py            # 日志工具
├── config.py                # 配置
├── main.py                  # 入口
└── test_client.py           # 测试脚本
```
