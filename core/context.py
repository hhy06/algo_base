from datetime import datetime
from typing import Any, Dict, List, Optional


class RequestContext:
    """请求上下文，包含comment变量和元数据"""
    
    def __init__(self):
        self.comment: List[Dict[str, Any]] = []
        self.metadata: Dict[str, Any] = {}
        self._start_time = datetime.now()
    
    def add_comment(self, step: str, message: str, details: Optional[Dict] = None):
        """
        添加评论
        
        Args:
            step: 步骤名称
            message: 评论消息
            details: 详细信息（可选）
        """
        comment_entry = {
            "step": step,
            "message": message,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.comment.append(comment_entry)
    
    def add_metadata(self, key: str, value: Any):
        """
        添加元数据
        
        Args:
            key: 键名
            value: 值
        """
        self.metadata[key] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """
        转换为字典
        
        Returns:
            包含comment和metadata的字典
        """
        return {
            "comment": self.comment,
            "metadata": self.metadata
        }
    
    def get_duration(self) -> float:
        """
        获取处理时长（秒）
        
        Returns:
            处理时长
        """
        return (datetime.now() - self._start_time).total_seconds()