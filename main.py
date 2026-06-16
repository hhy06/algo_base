#!/usr/bin/env python3
"""
Python算法服务框架 - 主入口文件
"""

import os
import sys

from config import Config
from core.service import create_app
from core.registry import AlgorithmRegistry
from utils.logger import setup_logger, get_logger

# 设置日志
logger = setup_logger(
    name="algo_service",
    log_file=Config.LOG_FILE,
    level=Config.LOG_LEVEL
)


def register_algorithms():
    """注册所有算法"""
    # 导入示例算法（会自动注册）
    from algo.examples import AverageAlgorithm, FibonacciAlgorithm
    
    # 列出已注册的算法
    algorithms = AlgorithmRegistry.list_algorithms()
    logger.info(f"已注册算法: {algorithms}")


def main():
    """主函数"""
    try:
        # 注册算法
        register_algorithms()
        
        # 创建Flask应用
        app = create_app(Config)
        
        # 启动服务
        logger.info(f"启动算法服务，监听 {Config.HOST}:{Config.PORT}")
        app.run(
            host=Config.HOST,
            port=Config.PORT,
            debug=Config.DEBUG
        )
        
    except Exception as e:
        logger.error(f"服务启动失败: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()