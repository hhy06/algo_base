from typing import Any, Dict

from algo.base import AlgorithmBase
from core.registry import AlgorithmRegistry


class FibonacciAlgorithm(AlgorithmBase):
    """斐波那契算法"""

    def __init__(self):
        super().__init__()
        self.input_schema = {
            "type": "object",
            "properties": {
                "n": {
                    "type": "integer",
                    "minimum": 0
                }
            },
            "required": ["n"]
        }

    def validate_input(self, data: Dict, context) -> Dict:
        context.add_comment("输入检查", f"输入 n = {data.get('n')}")

        n = data.get("n")
        if not isinstance(n, int):
            raise TypeError(f"n 必须是整数，当前类型: {type(n).__name__}")

        if n < 0:
            raise ValueError(f"n 必须为非负整数，当前值: {n}")

        context.add_comment("输入检查通过", f"n = {n} 是有效的非负整数")
        return data

    def run(self, data: Dict, context) -> Dict:
        n = data["n"]

        context.add_comment("计算方式", "iteration（迭代法）")

        if n == 0:
            result = 0
        elif n == 1:
            result = 1
        else:
            a, b = 0, 1
            for _ in range(2, n + 1):
                a, b = b, a + b
            result = b

        context.add_comment("计算完成", f"fibonacci({n}) = {result}")

        return {"fibonacci_n": result}

    def format_output(self, result: Dict, context) -> Dict:
        return result


AlgorithmRegistry.register(FibonacciAlgorithm, "fibonacci")
