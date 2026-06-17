from typing import Any, Dict, Optional

from core.registry import AlgorithmRegistry


class AlgorithmBase:
    """算法基类，所有算法必须继承此类"""
    
    name: str = ""
    
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        AlgorithmRegistry.register(cls, cls.name)
    
    def __init__(self):
        self.input_schema: Optional[Dict] = None
    
    def validate_input(self, data: Dict, context) -> Dict:
        """
        验证输入数据
        
        Args:
            data: 输入数据
            context: 请求上下文对象
            
        Returns:
            验证后的数据
            
        Raises:
            ValueError: 验证失败时抛出异常
        """
        return data
    
    def process(self, data: Dict, context) -> Dict:
        """
        预处理数据，转换为算法可理解的形式
        
        Args:
            data: 输入数据
            context: 请求上下文对象
            
        Returns:
            处理后的数据
        """
        return data
    
    def run(self, data: Dict, context) -> Any:
        """
        运行算法核心逻辑，必须由子类实现
        
        Args:
            data: 处理后的数据
            context: 请求上下文对象
            
        Returns:
            算法结果
        """
        raise NotImplementedError("子类必须实现run方法")
    
    def format_output(self, result: Any, context) -> Dict:
        """
        格式化输出结果
        
        Args:
            result: 算法结果
            context: 请求上下文对象
            
        Returns:
            格式化后的输出
        """
        return {"result": result}