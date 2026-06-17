from typing import Any, Dict

from algo.base import AlgorithmBase
from core.registry import AlgorithmRegistry


class AverageAlgorithm(AlgorithmBase):
    """平均值算法"""
    
    def __init__(self):
        super().__init__()
        self.input_schema = {     # input schema is defined here
            "type": "object",
            "properties": {
                "numbers": {
                    "type": "array",
                    "items": {"type": "number"},
                    "minItems": 1
                },
                "precision": {
                    "type": "integer",
                    "minimum": 0,
                    "maximum": 10,
                    "default": 2
                }
            },
            "required": ["numbers"]
        }
    
    def validate_input(self, data: Dict, context) -> Dict:
        """验证输入数据"""
        context.add_comment("AverageAlgorithm开始验证", "检查输入数据格式")
        
        if not isinstance(data.get('numbers'), list):
            raise ValueError("numbers必须是数组")
        
        if len(data['numbers']) == 0:
            raise ValueError("numbers不能为空数组")
        
        context.add_comment("AverageAlgorithm验证完成", f"接收到 {len(data['numbers'])} 个数字")
        return data
    
    def process(self, data: Dict, context) -> Dict:
        """预处理数据"""
        context.add_comment("AverageAlgorithm预处理", "准备计算平均值")
        
        numbers = data['numbers']
        precision = data.get('precision', 2)
        
        return {
            "numbers": numbers,
            "precision": precision,
            "count": len(numbers)
        }
    
    def run(self, data: Dict, context) -> Dict:
        """运行算法"""
        context.add_comment("AverageAlgorithm计算开始", "开始计算平均值")
        
        numbers = data['numbers']
        precision = data['precision']
        count = data['count']
        
        total = sum(numbers)
        average = total / count
        
        result = {
            "average": round(average, precision),
            "total": total,
            "count": count,
            "min": min(numbers),
            "max": max(numbers)
        }
        
        context.add_comment("AverageAlgorithm计算完成", f"平均值为 {result['average']}")
        
        return result
    
    def format_output(self, result: Dict, context) -> Dict:
        """格式化输出"""
        return {
            "result": result['average'],
            "details": result
        }


# 注册算法
AlgorithmRegistry.register(AverageAlgorithm, "average")