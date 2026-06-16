import jsonschema
from typing import Any, Dict, Tuple


class Validator:
    """JSON Schema验证器"""
    
    @staticmethod
    def validate(data: Any, schema: Dict) -> Tuple[bool, Any]:
        """
        验证数据是否符合schema
        
        Args:
            data: 要验证的数据
            schema: JSON Schema
            
        Returns:
            (是否有效, 验证后的数据或错误信息)
        """
        try:
            jsonschema.validate(data, schema)
            return True, data
        except jsonschema.ValidationError as e:
            return False, str(e)
        except jsonschema.SchemaError as e:
            return False, f"Schema错误: {str(e)}"
    
    @staticmethod
    def validate_required_fields(data: Dict, required_fields: list) -> Tuple[bool, str]:
        """
        验证必需字段是否存在
        
        Args:
            data: 要验证的数据
            required_fields: 必需字段列表
            
        Returns:
            (是否有效, 错误信息或空字符串)
        """
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            return False, f"缺少必需字段: {', '.join(missing_fields)}"
        return True, ""