"""
03_contract_events.py - 监听合约事件

这个示例展示了如何监听和处理智能合约事件。
"""

from web3 import Web3
from eth_account import Account
import os
from dotenv import load_dotenv
import json
import time

# 加载环境变量
load_dotenv()

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


# 示例合约 ABI
SIMPLE_STORAGE_ABI = [
    {
        "inputs": [{"internalType": "uint256", "name": "x", "type": "uint256"}],
        "name": "set",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "get",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "anonymous": False,
        "inputs": [{"indexed": False, "internalType": "uint256", "name": "newValue", "type": "uint256"}],
        "name": "ValueChanged",
        "type": "event"
    }
]


def get_past_events(contract, event_name, from_block=0, to_block='latest'):
    """获取历史事件"""
    print("=" * 60)
    print(f"获取历史事件: {event_name}")
    print("=" * 60)
    
    try:
        # 获取事件
        event = contract.events[event_name]
        
        # 查询历史事件
        events = event.get_logs(fromBlock=from_block, toBlock=to_block)
        
        print(f"找到 {len(events)} 个事件")
        
        for i, event_log in enumerate(events, 1):
            print(f"\n事件 {i}:")
            print(f"  区块号: {event_log.blockNumber}")
            print(f"  交易哈希: {event_log.transactionHash.hex()}")
            print(f"  日志索引: {event_log.logIndex}")
            print(f"  参数: {dict(event_log.args)}")
        
        return events
    except Exception as e:
        print(f"❌ 获取事件失败: {e}")
        return []


def get_events_from_receipt(receipt, contract, event_name):
    """从交易回执中获取事件"""
    print("\n" + "=" * 60)
    print(f"从交易回执获取事件: {event_name}")
    print("=" * 60)
    
    try:
        # 解析事件
        event = contract.events[event_name]
        events = event.process_receipt(receipt)
        
        print(f"找到 {len(events)} 个事件")
        
        for i, event_log in enumerate(events, 1):
            print(f"\n事件 {i}:")
            print(f"  区块号: {event_log.blockNumber}")
            print(f"  交易哈希: {event_log.transactionHash.hex()}")
            print(f"  参数: {dict(event_log.args)}")
        
        return events
    except Exception as e:
        print(f"❌ 处理事件失败: {e}")
        return []


def create_event_filter(contract, event_name, from_block='latest'):
    """创建事件过滤器"""
    print("\n" + "=" * 60)
    print(f"创建事件过滤器: {event_name}")
    print("=" * 60)
    
    try:
        event = contract.events[event_name]
        
        # 创建过滤器
        event_filter = event.create_filter(fromBlock=from_block)
        
        print(f"✅ 事件过滤器已创建")
        print(f"事件: {event_name}")
        print(f"起始区块: {from_block}")
        
        return event_filter
    except Exception as e:
        print(f"❌ 创建过滤器失败: {e}")
        return None


def monitor_events(event_filter, duration=60):
    """监听事件（轮询方式）"""
    print("\n" + "=" * 60)
    print(f"监听事件（持续 {duration} 秒）")
    print("=" * 60)
    
    if not event_filter:
        print("❌ 事件过滤器无效")
        return
    
    print("开始监听...")
    start_time = time.time()
    event_count = 0
    
    try:
        while time.time() - start_time < duration:
            # 获取新事件
            new_events = event_filter.get_new_entries()
            
            if new_events:
                event_count += len(new_events)
                print(f"\n检测到 {len(new_events)} 个新事件:")
                
                for event_log in new_events:
                    print(f"  区块: {event_log.blockNumber}, 参数: {dict(event_log.args)}")
            
            # 等待一段时间再检查
            time.sleep(5)
        
        print(f"\n监听结束，共检测到 {event_count} 个事件")
    except KeyboardInterrupt:
        print("\n监听已停止")
    except Exception as e:
        print(f"❌ 监听失败: {e}")


def filter_events_by_parameters(contract, event_name, filter_params, from_block=0, to_block='latest'):
    """根据参数过滤事件"""
    print("\n" + "=" * 60)
    print(f"根据参数过滤事件: {event_name}")
    print("=" * 60)
    
    try:
        event = contract.events[event_name]
        
        # 构建过滤器参数
        argument_filters = filter_params
        
        # 查询事件
        events = event.get_logs(
            fromBlock=from_block,
            toBlock=to_block,
            argument_filters=argument_filters
        )
        
        print(f"过滤条件: {filter_params}")
        print(f"找到 {len(events)} 个匹配的事件")
        
        for i, event_log in enumerate(events, 1):
            print(f"\n事件 {i}:")
            print(f"  区块号: {event_log.blockNumber}")
            print(f"  参数: {dict(event_log.args)}")
        
        return events
    except Exception as e:
        print(f"❌ 过滤事件失败: {e}")
        return []


def load_contract_from_file(filename="deployed_contract.json"):
    """从文件加载合约"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"❌ 加载失败: {e}")
        return None


def main():
    """主函数"""
    print("\n" + "📡 监听合约事件示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 尝试加载合约信息
    contract_info = load_contract_from_file()
    
    if contract_info:
        contract_address = contract_info['address']
        abi = contract_info['abi']
        
        print(f"使用合约: {contract_address}")
        
        # 创建合约实例
        contract = w3.eth.contract(address=contract_address, abi=abi)
        
        # 示例 1: 获取历史事件
        latest_block = w3.eth.block_number
        from_block = max(0, latest_block - 1000)  # 最近 1000 个区块
        
        get_past_events(contract, "ValueChanged", from_block=from_block)
        
        # 示例 2: 创建事件过滤器
        event_filter = create_event_filter(contract, "ValueChanged", from_block='latest')
        
        # 示例 3: 监听事件（可选，会持续运行）
        # monitor_events(event_filter, duration=60)
        
    else:
        print("💡 演示模式: 展示事件监听功能")
        print("\n示例代码:")
        print("""
# 1. 获取历史事件
events = contract.events.ValueChanged.get_logs(fromBlock=0, toBlock='latest')

# 2. 创建事件过滤器
event_filter = contract.events.ValueChanged.create_filter(fromBlock='latest')

# 3. 监听新事件
new_events = event_filter.get_new_entries()

# 4. 从交易回执获取事件
events = contract.events.ValueChanged.process_receipt(receipt)
        """)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 事件是合约发出的日志，存储在区块链上")
    print("2. 可以查询历史事件或监听新事件")
    print("3. 事件过滤器需要定期轮询（轮询方式）")
    print("4. WebSocket 连接支持实时事件订阅")
    print("5. 事件参数可以是 indexed（可搜索）或 non-indexed")
    print("=" * 60)
    
    print("\n" + "📝 事件监听方式:")
    print("1. 轮询方式: 定期调用 get_new_entries()")
    print("2. WebSocket: 使用 WebSocketProvider 实时订阅")
    print("3. 批量查询: 使用 get_logs() 查询历史事件")
    print("4. 参数过滤: 使用 argument_filters 过滤特定参数")


if __name__ == "__main__":
    main()

