"""
03_custom_provider.py - 自定义 Provider

这个示例展示了如何创建和使用自定义 Provider。
"""

from web3 import Web3
from web3.providers import BaseProvider
from web3.middleware import geth_poa_middleware
import requests
import json


class CustomHTTPProvider(BaseProvider):
    """自定义 HTTP Provider 示例"""
    
    def __init__(self, endpoint_url, timeout=10, headers=None):
        self.endpoint_url = endpoint_url
        self.timeout = timeout
        self.headers = headers or {}
        self.headers.setdefault('Content-Type', 'application/json')
    
    def make_request(self, method, params):
        """实现请求方法"""
        payload = {
            'jsonrpc': '2.0',
            'method': method,
            'params': params or [],
            'id': 1
        }
        
        try:
            response = requests.post(
                self.endpoint_url,
                json=payload,
                headers=self.headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {'error': str(e)}


def create_custom_provider():
    """创建自定义 Provider"""
    print("=" * 60)
    print("示例 1: 创建自定义 Provider")
    print("=" * 60)
    
    # 使用自定义 Provider
    custom_provider = CustomHTTPProvider("https://rpc.sepolia.org")
    w3 = Web3(custom_provider)
    
    if w3.is_connected():
        print("✅ 使用自定义 Provider 连接成功")
        print(f"当前区块号: {w3.eth.block_number}")
    else:
        print("❌ 连接失败")
    
    return w3


def add_middleware_example():
    """添加中间件示例"""
    print("\n" + "=" * 60)
    print("示例 2: 添加中间件")
    print("=" * 60)
    
    w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))
    
    # 添加 PoA 中间件（用于 BSC、Polygon 等网络）
    # w3.middleware_onion.inject(geth_poa_middleware, layer=0)
    
    print("💡 提示: 中间件可以修改请求和响应")
    print("💡 常用中间件:")
    print("  - geth_poa_middleware: 用于 PoA 网络")
    print("  - pythonic_middleware: 转换数据类型")
    print("  - validation_middleware: 验证请求")
    
    return w3


def create_provider_with_retry():
    """创建带重试功能的 Provider"""
    print("\n" + "=" * 60)
    print("示例 3: 带重试功能的 Provider")
    print("=" * 60)
    
    import time
    
    class RetryProvider(CustomHTTPProvider):
        def __init__(self, endpoint_url, max_retries=3, retry_delay=1):
            super().__init__(endpoint_url)
            self.max_retries = max_retries
            self.retry_delay = retry_delay
        
        def make_request(self, method, params):
            for attempt in range(self.max_retries):
                try:
                    result = super().make_request(method, params)
                    if 'error' not in result:
                        return result
                except Exception as e:
                    if attempt < self.max_retries - 1:
                        print(f"  重试 {attempt + 1}/{self.max_retries}...")
                        time.sleep(self.retry_delay)
                    else:
                        return {'error': str(e)}
            return {'error': 'Max retries exceeded'}
    
    retry_provider = RetryProvider("https://rpc.sepolia.org", max_retries=3)
    w3 = Web3(retry_provider)
    
    if w3.is_connected():
        print("✅ 带重试功能的 Provider 连接成功")
    else:
        print("❌ 连接失败")
    
    return w3


def create_provider_with_logging():
    """创建带日志功能的 Provider"""
    print("\n" + "=" * 60)
    print("示例 4: 带日志功能的 Provider")
    print("=" * 60)
    
    class LoggingProvider(CustomHTTPProvider):
        def make_request(self, method, params):
            print(f"📤 请求: {method}")
            if params:
                print(f"   参数: {json.dumps(params, indent=2)}")
            
            result = super().make_request(method, params)
            
            if 'error' in result:
                print(f"❌ 错误: {result['error']}")
            else:
                print(f"✅ 成功")
            
            return result
    
    logging_provider = LoggingProvider("https://rpc.sepolia.org")
    w3 = Web3(logging_provider)
    
    if w3.is_connected():
        print("✅ 带日志功能的 Provider 连接成功")
        # 执行一个请求以查看日志
        block_number = w3.eth.block_number
        print(f"当前区块号: {block_number}")
    else:
        print("❌ 连接失败")
    
    return w3


def use_multiple_providers():
    """使用多个 Provider（故障转移）"""
    print("\n" + "=" * 60)
    print("示例 5: 多 Provider 故障转移")
    print("=" * 60)
    
    providers = [
        "https://rpc.sepolia.org",
        "https://sepolia.infura.io/v3/YOUR_KEY",  # 需要替换为真实 Key
        "https://eth-sepolia.g.alchemy.com/v2/YOUR_KEY",  # 需要替换为真实 Key
    ]
    
    w3 = None
    for provider_url in providers:
        try:
            print(f"尝试连接: {provider_url[:50]}...")
            w3 = Web3(Web3.HTTPProvider(provider_url))
            if w3.is_connected():
                print(f"✅ 连接成功: {provider_url[:50]}...")
                break
        except Exception as e:
            print(f"❌ 连接失败: {e}")
            continue
    
    if w3 and w3.is_connected():
        print(f"当前区块号: {w3.eth.block_number}")
    else:
        print("❌ 所有 Provider 都连接失败")
    
    return w3


def create_websocket_provider_example():
    """WebSocket Provider 示例"""
    print("\n" + "=" * 60)
    print("示例 6: WebSocket Provider")
    print("=" * 60)
    
    print("💡 WebSocket Provider 支持实时事件订阅")
    print("💡 示例代码:")
    print("""
from web3 import Web3

# 创建 WebSocket Provider
ws_provider = Web3.WebSocketProvider("wss://sepolia.infura.io/ws/v3/YOUR_KEY")
w3 = Web3(ws_provider)

# WebSocket 支持实时订阅
# 比 HTTP 轮询更高效
    """)
    
    print("💡 优势:")
    print("  - 实时事件推送")
    print("  - 减少延迟")
    print("  - 更高效的资源使用")


def main():
    """主函数"""
    print("\n" + "🔧 自定义 Provider 示例" + "\n")
    
    # 示例 1: 创建自定义 Provider
    create_custom_provider()
    
    # 示例 2: 添加中间件
    add_middleware_example()
    
    # 示例 3: 带重试功能的 Provider
    create_provider_with_retry()
    
    # 示例 4: 带日志功能的 Provider
    create_provider_with_logging()
    
    # 示例 5: 多 Provider 故障转移
    use_multiple_providers()
    
    # 示例 6: WebSocket Provider
    create_websocket_provider_example()
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 自定义 Provider 可以实现特定需求")
    print("2. 中间件可以修改请求和响应")
    print("3. 故障转移可以提高可靠性")
    print("4. WebSocket Provider 适合实时应用")
    print("5. 注意 Provider 的性能和限制")
    print("=" * 60)
    
    print("\n" + "📝 Provider 类型:")
    print("- HTTPProvider: 标准 HTTP 连接")
    print("- WebSocketProvider: WebSocket 连接（实时）")
    print("- IPCProvider: 本地 IPC 连接")
    print("- 自定义 Provider: 实现特定功能")


if __name__ == "__main__":
    main()

