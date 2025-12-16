"""
01_event_filters.py - 高级事件过滤器

这个示例展示了如何使用高级事件过滤技术。
"""

from web3 import Web3
from web3.middleware import geth_poa_middleware
import json

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))

# 如果是 PoA 网络（如 BSC），需要添加中间件
# w3.middleware_onion.inject(geth_poa_middleware, layer=0)


def create_block_filter():
    """创建区块过滤器"""
    print("=" * 60)
    print("示例 1: 创建区块过滤器")
    print("=" * 60)
    
    try:
        # 创建新区块过滤器
        block_filter = w3.eth.filter('latest')
        
        print("✅ 区块过滤器已创建")
        print("监听新区块...")
        
        # 获取新区块（轮询方式）
        new_blocks = block_filter.get_new_entries()
        print(f"检测到 {len(new_blocks)} 个新区块")
        
        for block_hash in new_blocks[:3]:  # 只显示前 3 个
            block = w3.eth.get_block(block_hash)
            print(f"  区块 #{block['number']}: {block_hash.hex()}")
        
        return block_filter
    except Exception as e:
        print(f"❌ 创建过滤器失败: {e}")
        return None


def create_pending_transaction_filter():
    """创建待处理交易过滤器"""
    print("\n" + "=" * 60)
    print("示例 2: 创建待处理交易过滤器")
    print("=" * 60)
    
    try:
        # 创建待处理交易过滤器
        pending_tx_filter = w3.eth.filter('pending')
        
        print("✅ 待处理交易过滤器已创建")
        print("监听待处理交易...")
        
        # 获取新交易
        new_transactions = pending_tx_filter.get_new_entries()
        print(f"检测到 {len(new_transactions)} 笔待处理交易")
        
        for tx_hash in new_transactions[:3]:  # 只显示前 3 个
            try:
                tx = w3.eth.get_transaction(tx_hash)
                print(f"  交易: {tx_hash.hex()}")
                print(f"    从: {tx['from']}")
                print(f"    到: {tx['to']}")
                print(f"    金额: {w3.from_wei(tx['value'], 'ether')} ETH")
            except Exception as e:
                print(f"  交易: {tx_hash.hex()} (获取详情失败)")
        
        return pending_tx_filter
    except Exception as e:
        print(f"❌ 创建过滤器失败: {e}")
        return None


def create_custom_event_filter(contract_address, topics):
    """创建自定义事件过滤器（使用 topics）"""
    print("\n" + "=" * 60)
    print("示例 3: 创建自定义事件过滤器")
    print("=" * 60)
    
    try:
        # 创建日志过滤器
        # topics 参数用于过滤特定事件
        log_filter = w3.eth.filter({
            'fromBlock': 'latest',
            'toBlock': 'latest',
            'address': contract_address,
            'topics': topics
        })
        
        print(f"✅ 自定义事件过滤器已创建")
        print(f"合约地址: {contract_address}")
        print(f"Topics: {topics}")
        
        # 获取新日志
        new_logs = log_filter.get_new_entries()
        print(f"检测到 {len(new_logs)} 个新日志")
        
        return log_filter
    except Exception as e:
        print(f"❌ 创建过滤器失败: {e}")
        return None


def filter_events_by_address_range(contract_addresses, from_block, to_block):
    """根据地址范围过滤事件"""
    print("\n" + "=" * 60)
    print("示例 4: 根据地址范围过滤事件")
    print("=" * 60)
    
    try:
        # 创建过滤器，支持多个地址
        log_filter = w3.eth.filter({
            'fromBlock': from_block,
            'toBlock': to_block,
            'address': contract_addresses,  # 可以是单个地址或地址列表
        })
        
        logs = log_filter.get_all_entries()
        print(f"找到 {len(logs)} 个日志")
        
        return logs
    except Exception as e:
        print(f"❌ 过滤失败: {e}")
        return []


def monitor_multiple_events(event_filters, duration=60):
    """同时监听多个事件"""
    print("\n" + "=" * 60)
    print(f"示例 5: 同时监听多个事件（持续 {duration} 秒）")
    print("=" * 60)
    
    import time
    
    print(f"监听 {len(event_filters)} 个事件过滤器...")
    start_time = time.time()
    total_events = 0
    
    try:
        while time.time() - start_time < duration:
            for i, event_filter in enumerate(event_filters, 1):
                if event_filter:
                    new_events = event_filter.get_new_entries()
                    if new_events:
                        total_events += len(new_events)
                        print(f"过滤器 {i}: 检测到 {len(new_events)} 个新事件")
            
            time.sleep(5)
        
        print(f"\n监听结束，共检测到 {total_events} 个事件")
    except KeyboardInterrupt:
        print("\n监听已停止")
    except Exception as e:
        print(f"❌ 监听失败: {e}")


def get_all_logs_with_pagination(from_block, to_block, page_size=1000):
    """分页获取所有日志"""
    print("\n" + "=" * 60)
    print("示例 6: 分页获取所有日志")
    print("=" * 60)
    
    all_logs = []
    current_block = from_block
    
    try:
        while current_block <= to_block:
            end_block = min(current_block + page_size - 1, to_block)
            
            print(f"获取区块 {current_block} 到 {end_block} 的日志...")
            
            log_filter = w3.eth.filter({
                'fromBlock': current_block,
                'toBlock': end_block,
            })
            
            logs = log_filter.get_all_entries()
            all_logs.extend(logs)
            
            print(f"  找到 {len(logs)} 个日志")
            
            current_block = end_block + 1
        
        print(f"\n总共找到 {len(all_logs)} 个日志")
        return all_logs
    except Exception as e:
        print(f"❌ 获取日志失败: {e}")
        return []


def main():
    """主函数"""
    print("\n" + "🔍 高级事件过滤器示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例 1: 创建区块过滤器
    block_filter = create_block_filter()
    
    # 示例 2: 创建待处理交易过滤器
    pending_tx_filter = create_pending_transaction_filter()
    
    # 示例 3: 创建自定义事件过滤器
    # 需要提供真实的合约地址和 topics
    example_contract = "0x0000000000000000000000000000000000000000"
    example_topics = [None]  # None 表示匹配所有事件
    # create_custom_event_filter(example_contract, example_topics)
    
    # 示例 4: 分页获取日志
    latest_block = w3.eth.block_number
    if latest_block > 100:
        from_block = latest_block - 100
        get_all_logs_with_pagination(from_block, latest_block, page_size=50)
    
    # 示例 5: 同时监听多个事件（可选）
    # filters = [block_filter, pending_tx_filter]
    # monitor_multiple_events(filters, duration=30)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 过滤器需要定期轮询才能获取新事件")
    print("2. WebSocket 连接支持实时事件推送")
    print("3. 大量日志查询建议使用分页")
    print("4. Topics 用于高效过滤特定事件")
    print("5. 过滤器会占用资源，使用后记得清理")
    print("=" * 60)
    
    print("\n" + "📝 过滤器类型:")
    print("- 区块过滤器: 监听新区块")
    print("- 待处理交易过滤器: 监听待处理交易")
    print("- 日志过滤器: 监听合约事件")
    print("- 自定义过滤器: 使用 topics 和地址过滤")


if __name__ == "__main__":
    main()

