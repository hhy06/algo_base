# Python算法服务框架 PRD

## 1. 概述

### 1.1 项目目标
构建一个轻量级、可扩展的Python算法服务框架，提供：
- Flask Web服务接口
- JSON数据格式验证
- 详细日志记录
- comment变量追踪机制
- 算法类的标准化接口

### 1.2 核心特性
- **算法与服务分离**：算法实现与网络服务完全解耦
- **多算法支持**：一个服务可注册多个算法
- **流程追踪**：通过comment变量记录处理全流程
- **错误处理**：异常自动捕获并记录到comment
- **自动序列化**：算法结果自动转换为JSON

## 2. 架构设计

### 2.1 目录结构
```
algo_base/
├── algo/                    # 算法目录
│   ├── __init__.py
│   ├── base.py             # 算法基类
│   └── examples/           # 示例算法
│       └── demo.py
├── core/                   # 核心框架
│   ├── __init__.py
│   ├── service.py          # Flask服务
│   ├── validator.py        # 数据验证
│   ├── context.py          # 上下文对象
│   └── registry.py         # 算法注册表
├── utils/                  # 工具函数
│   ├── __init__.py
│   └── logger.py           # 日志配置
├── requirements.txt        # 依赖
├── config.py              # 配置文件
├── main.py                # 入口文件
└── PRD.md                 # 本文档
```

### 2.2 核心组件

#### 2.2.1 算法基类 (`algo/base.py`)
```python
class AlgorithmBase:
    """算法基类，所有算法必须继承此类"""
    
    def __init__(self):
        self.name = self.__class__.__name__
    
    def validate_input(self, data: dict, context) -> dict:
        """验证输入数据，返回验证后的数据"""
        # 默认实现：子类可覆盖
        return data
    
    def process(self, data: dict, context) -> dict:
        """处理数据，返回处理后的数据"""
        # 默认实现：子类可覆盖
        return data
    
    def run(self, data: dict, context) -> any:
        """运行算法，必须由子类实现"""
        raise NotImplementedError("子类必须实现run方法")
    
    def format_output(self, result: any, context) -> dict:
        """格式化输出结果"""
        # 默认实现：子类可覆盖
        return {"result": result}
```

#### 2.2.2 上下文对象 (`core/context.py`)
```python
class RequestContext:
    """请求上下文，包含comment变量"""
    
    def __init__(self):
        self.comment = []  # 评论列表
        self.metadata = {}  # 元数据
    
    def add_comment(self, step: str, message: str, details: dict = None):
        """添加评论"""
        self.comment.append({
            "step": step,
            "message": message,
            "details": details,
            "timestamp": datetime.now().isoformat()
        })
    
    def to_dict(self):
        """转换为字典"""
        return {
            "comment": self.comment,
            "metadata": self.metadata
        }
```

#### 2.2.3 数据验证器 (`core/validator.py`)
```python
class Validator:
    """JSON Schema验证器"""
    
    @staticmethod
    def validate(data: dict, schema: dict) -> tuple:
        """
        验证数据是否符合schema
        返回: (是否有效, 错误信息或验证后的数据)
        """
        # 使用jsonschema进行验证
        try:
            jsonschema.validate(data, schema)
            return True, data
        except jsonschema.ValidationError as e:
            return False, str(e)
```

#### 2.2.4 算法注册表 (`core/registry.py`)
```python
class AlgorithmRegistry:
    """算法注册表"""
    
    _algorithms = {}
    
    @classmethod
    def register(cls, algorithm_class, name: str = None):
        """注册算法"""
        name = name or algorithm_class.__name__
        cls._algorithms[name] = algorithm_class
    
    @classmethod
    def get(cls, name: str):
        """获取算法"""
        return cls._algorithms.get(name)
    
    @classmethod
    def list_algorithms(cls):
        """列出所有算法"""
        return list(cls._algorithms.keys())
```

#### 2.2.5 Flask服务 (`core/service.py`)
```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/<algorithm_name>', methods=['POST'])
def run_algorithm(algorithm_name):
    """运行指定算法"""
    context = RequestContext()
    
    try:
        # 1. 获取请求数据
        data = request.get_json()
        context.add_comment("接收请求", f"接收到JSON数据")
        
        # 2. 获取算法实例
        algorithm_class = AlgorithmRegistry.get(algorithm_name)
        if not algorithm_class:
            context.add_comment("算法查找失败", f"算法 {algorithm_name} 未注册")
            return jsonify({"error": f"算法 {algorithm_name} 未找到", **context.to_dict()}), 404
        
        algorithm = algorithm_class()
        context.add_comment("算法实例化", f"创建 {algorithm_name} 实例")
        
        # 3. 验证输入数据
        if hasattr(algorithm, 'input_schema'):
            is_valid, result = Validator.validate(data, algorithm.input_schema)
            if not is_valid:
                context.add_comment("数据验证失败", result)
                return jsonify({"error": "数据验证失败", "details": result, **context.to_dict()}), 400
            context.add_comment("数据验证通过", f"输入数据符合schema")
        
        # 4. 处理数据
        processed_data = algorithm.process(data, context)
        context.add_comment("数据处理完成", f"数据已预处理")
        
        # 5. 运行算法
        result = algorithm.run(processed_data, context)
        context.add_comment("算法执行完成", f"算法返回结果")
        
        # 6. 格式化输出
        output = algorithm.format_output(result, context)
        context.add_comment("输出格式化", f"结果已格式化为JSON")
        
        # 7. 返回结果
        return jsonify({
            "success": True,
            "data": output,
            **context.to_dict()
        })
        
    except Exception as e:
        context.add_comment("系统错误", str(e), {"exception_type": type(e).__name__})
        return jsonify({
            "success": False,
            "error": str(e),
            **context.to_dict()
        }), 500
```

## 3. API设计

### 3.1 接口规范
- **端点**: `POST /api/<algorithm_name>`
- **请求格式**: JSON
- **响应格式**: JSON

### 3.2 请求示例
```json
{
    "input_data": [1, 2, 3, 4, 5],
    "parameters": {
        "method": "average"
    }
}
```

### 3.3 响应示例（成功）
```json
{
    "success": true,
    "data": {
        "result": 3.0,
        "metadata": {
            "count": 5,
            "method": "average"
        }
    },
    "comment": [
        {
            "step": "接收请求",
            "message": "接收到JSON数据",
            "timestamp": "2024-01-01T12:00:00"
        },
        {
            "step": "算法实例化",
            "message": "创建 AverageAlgorithm 实例",
            "timestamp": "2024-01-01T12:00:01"
        },
        {
            "step": "数据验证通过",
            "message": "输入数据符合schema",
            "timestamp": "2024-01-01T12:00:02"
        },
        {
            "step": "算法执行完成",
            "message": "算法返回结果",
            "timestamp": "2024-01-01T12:00:03"
        }
    ],
    "metadata": {}
}
```

### 3.4 响应示例（失败）
```json
{
    "success": false,
    "error": "数据验证失败: 'input_data' is a required property",
    "comment": [
        {
            "step": "接收请求",
            "message": "接收到JSON数据",
            "timestamp": "2024-01-01T12:00:00"
        },
        {
            "step": "数据验证失败",
            "message": "'input_data' is a required property",
            "details": "Missing required property",
            "timestamp": "2024-01-01T12:00:01"
        }
    ],
    "metadata": {}
}
```

## 4. 算法实现指南

### 4.1 创建新算法
```python
# algo/examples/demo.py
from algo.base import AlgorithmBase
from core.registry import AlgorithmRegistry

class DemoAlgorithm(AlgorithmBase):
    """示例算法"""
    
    def __init__(self):
        super().__init__()
        self.input_schema = {
            "type": "object",
            "properties": {
                "numbers": {
                    "type": "array",
                    "items": {"type": "number"}
                }
            },
            "required": ["numbers"]
        }
    
    def process(self, data: dict, context) -> dict:
        """预处理数据"""
        context.add_comment("预处理", f"处理 {len(data['numbers'])} 个数字")
        return {
            "numbers": [x * 2 for x in data["numbers"]],  # 简单处理：所有数字翻倍
            "original_count": len(data["numbers"])
        }
    
    def run(self, data: dict, context) -> dict:
        """运行算法"""
        context.add_comment("计算开始", "开始计算平均值")
        total = sum(data["numbers"])
        count = len(data["numbers"])
        average = total / count if count > 0 else 0
        context.add_comment("计算完成", f"平均值为 {average}")
        
        return {
            "average": average,
            "total": total,
            "count": count,
            "original_count": data["original_count"]
        }
    
    def format_output(self, result: dict, context) -> dict:
        """格式化输出"""
        return {
            "result": result["average"],
            "details": result
        }

# 注册算法
AlgorithmRegistry.register(DemoAlgorithm, "demo")
```

### 4.2 算法生命周期
1. **注册**: 算法在启动时注册到注册表
2. **实例化**: 每次请求创建新的算法实例
3. **验证**: 检查输入数据是否符合schema
4. **预处理**: 转换数据为算法可理解的形式
5. **执行**: 运行算法核心逻辑
6. **格式化**: 转换结果为标准格式
7. **返回**: 返回JSON响应

## 5. 配置文件

### 5.1 config.py
```python
import os

class Config:
    """配置类"""
    DEBUG = os.getenv('FLASK_DEBUG', False)
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
    
    # 服务配置
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # 算法配置
    ALGORITHM_TIMEOUT = int(os.getenv('ALGORITHM_TIMEOUT', 30))
```

## 6. 依赖

### 6.1 requirements.txt
```
flask>=2.0.0
jsonschema>=4.0.0
python-dotenv>=0.19.0
```

## 7. 使用示例

### 7.1 启动服务
```bash
# 设置环境变量
export FLASK_APP=main.py
export FLASK_DEBUG=1

# 启动服务
flask run
```

### 7.2 调用算法
```bash
# 调用demo算法
curl -X POST http://localhost:5000/api/demo \
  -H "Content-Type: application/json" \
  -d '{"numbers": [1, 2, 3, 4, 5]}'
```

## 8. 扩展性

### 8.1 添加新算法
1. 在`algo/`目录下创建新文件
2. 继承`AlgorithmBase`
3. 实现`validate_input`, `process`, `run`, `format_output`方法
4. 在`__init__.py`中注册算法

### 8.2 自定义验证
- 可以覆盖`validate_input`方法实现自定义验证逻辑
- 支持JSON Schema和自定义验证

### 8.3 日志扩展
- 支持文件日志和控制台日志
- 可配置日志级别和格式

## 9. 错误处理

### 9.1 错误类型
1. **算法未找到**: 返回404
2. **数据验证失败**: 返回400
3. **算法执行错误**: 返回500
4. **系统错误**: 返回500

### 9.2 错误记录
所有错误都会记录到：
1. comment变量（供前端显示）
2. 日志文件（供开发调试）

## 10. 测试策略

### 10.1 单元测试
- 测试算法基类
- 测试验证器
- 测试注册表

### 10.2 集成测试
- 测试完整API流程
- 测试错误处理
- 测试多算法注册

## 11. 部署

### 11.1 开发环境
```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python main.py
```

### 11.2 生产环境
- 使用gunicorn或uWSGI作为WSGI服务器
- 配置反向代理（Nginx）
- 设置环境变量

## 12. 未来扩展

### 12.1 计划功能
- 算法性能监控
- 异步算法支持
- 算法版本管理
- API密钥认证
- 限流和速率控制

### 12.2 架构演进
- 支持微服务架构
- 容器化部署
- 分布式算法执行
- 算法市场