from typing import Dict, List, Optional, Type


class AlgorithmRegistry:
    """算法注册表"""
    
    _algorithms: Dict[str, Type] = {}
    
    @classmethod
    def register(cls, algorithm_class: Type, name: Optional[str] = None) -> None:
        """
        注册算法
        
        Args:
            algorithm_class: 算法类
            name: 算法名称（可选，默认使用类名）
        """
        name = name or algorithm_class.__name__
        cls._algorithms[name] = algorithm_class
    
    @classmethod
    def get(cls, name: str) -> Optional[Type]:
        """
        获取算法类
        
        Args:
            name: 算法名称
            
        Returns:
            算法类或None
        """
        return cls._algorithms.get(name)
    
    @classmethod
    def list_algorithms(cls) -> List[str]:
        """
        列出所有已注册的算法
        
        Returns:
            算法名称列表
        """
        return list(cls._algorithms.keys())
    
    @classmethod
    def unregister(cls, name: str) -> bool:
        """
        注销算法
        
        Args:
            name: 算法名称
            
        Returns:
            是否成功注销
        """
        if name in cls._algorithms:
            del cls._algorithms[name]
            return True
        return False