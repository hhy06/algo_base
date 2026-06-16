from flask import Flask, request, jsonify

from .context import RequestContext
from .validator import Validator
from .registry import AlgorithmRegistry


def create_app(config=None):
    """
    创建Flask应用
    
    Args:
        config: 配置对象（可选）
        
    Returns:
        Flask应用实例
    """
    app = Flask(__name__)
    
    if config:
        app.config.from_object(config)
    
    @app.route('/api/<algorithm_name>', methods=['POST'])
    def run_algorithm(algorithm_name: str):
        """运行指定算法"""
        context = RequestContext()
        
        try:
            # 1. 获取请求数据
            data = request.get_json()
            if not data:
                context.add_comment("接收请求", "请求体为空")
                return jsonify({
                    "success": False,
                    "error": "请求体必须为JSON格式",
                    **context.to_dict()
                }), 400
            
            context.add_comment("接收请求", f"接收到JSON数据")
            
            # 2. 获取算法实例
            algorithm_class = AlgorithmRegistry.get(algorithm_name)
            if not algorithm_class:
                context.add_comment("算法查找失败", f"算法 {algorithm_name} 未注册")
                return jsonify({
                    "success": False,
                    "error": f"算法 {algorithm_name} 未找到",
                    "available_algorithms": AlgorithmRegistry.list_algorithms(),
                    **context.to_dict()
                }), 404
            
            algorithm = algorithm_class()
            context.add_comment("算法实例化", f"创建 {algorithm_name} 实例")
            
            # 3. 验证输入数据
            if hasattr(algorithm, 'input_schema') and algorithm.input_schema:
                is_valid, result = Validator.validate(data, algorithm.input_schema)
                if not is_valid:
                    context.add_comment("数据验证失败", result)
                    return jsonify({
                        "success": False,
                        "error": "数据验证失败",
                        "details": result,
                        **context.to_dict()
                    }), 400
                context.add_comment("数据验证通过", "输入数据符合schema")
            
            # 4. 运行验证逻辑
            validated_data = algorithm.validate_input(data, context)
            context.add_comment("验证完成", "自定义验证通过")
            
            # 5. 处理数据
            processed_data = algorithm.process(validated_data, context)
            context.add_comment("数据处理完成", "数据已预处理")
            
            # 6. 运行算法
            result = algorithm.run(processed_data, context)
            context.add_comment("算法执行完成", "算法返回结果")
            
            # 7. 格式化输出
            output = algorithm.format_output(result, context)
            context.add_comment("输出格式化", "结果已格式化为JSON")
            
            # 8. 添加处理时长
            context.add_metadata("processing_time", context.get_duration())
            
            # 9. 返回结果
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
    
    @app.route('/api/algorithms', methods=['GET'])
    def list_algorithms():
        """列出所有可用算法"""
        algorithms = AlgorithmRegistry.list_algorithms()
        return jsonify({
            "success": True,
            "algorithms": algorithms
        })
    
    @app.route('/health', methods=['GET'])
    def health_check():
        """健康检查"""
        return jsonify({
            "status": "healthy",
            "algorithms": AlgorithmRegistry.list_algorithms()
        })
    
    return app