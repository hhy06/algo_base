#!/usr/bin/env python3
"""
测试脚本 - 验证框架功能
"""

import json
import requests
from typing import Dict, Any

# 服务配置
BASE_URL = "http://localhost:5000"


def test_health_check():
    """测试健康检查"""
    print("=== 测试健康检查 ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_list_algorithms():
    """测试列出算法"""
    print("=== 测试列出算法 ===")
    response = requests.get(f"{BASE_URL}/api/algorithms")
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_average_algorithm():
    """测试平均值算法"""
    print("=== 测试平均值算法 ===")
    
    # 测试数据
    test_data = {
        "numbers": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "precision": 2
    }
    
    print(f"请求数据: {json.dumps(test_data, indent=2, ensure_ascii=False)}")
    
    response = requests.post(
        f"{BASE_URL}/api/average",
        json=test_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_validation_error():
    """测试验证错误"""
    print("=== 测试验证错误 ===")
    
    # 缺少必需字段
    test_data = {
        "precision": 2
    }
    
    print(f"请求数据: {json.dumps(test_data, indent=2, ensure_ascii=False)}")
    
    response = requests.post(
        f"{BASE_URL}/api/average",
        json=test_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_algorithm_not_found():
    """测试算法未找到"""
    print("=== 测试算法未找到 ===")
    
    test_data = {
        "numbers": [1, 2, 3]
    }
    
    print(f"请求数据: {json.dumps(test_data, indent=2, ensure_ascii=False)}")
    
    response = requests.post(
        f"{BASE_URL}/api/nonexistent",
        json=test_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


if __name__ == "__main__":
    try:
        test_health_check()
        test_list_algorithms()
        test_average_algorithm()
        test_validation_error()
        test_algorithm_not_found()
        
        print("所有测试完成！")
        
    except requests.exceptions.ConnectionError:
        print("错误: 无法连接到服务，请确保服务已启动")
        print("启动命令: python main.py")
    except Exception as e:
        print(f"测试过程中发生错误: {str(e)}")