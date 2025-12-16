"""
02_block_info.py - 查询区块信息

这个示例展示了如何查询以太坊区块的详细信息。
"""

from web3 import Web3
from datetime import datetime

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def get_latest_block():
    """获取最新区块信息"""
    print("=" * 60)
    print("示例 1: 获取最新区块")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return
    
    # 获取最新区块号
    latest_block_number = w3.eth.block_number
    print(f"最新区块号: {latest_block_number}")
    
    # 获取最新区块的完整信息
    latest_block = w3.eth.get_block('latest')
    
    print(f"\n区块详细信息:")
    print(f"  区块号: {latest_block['number']}")
    print(f"  区块哈希: {latest_block['hash'].hex()}")
    print(f"  父区块哈希: {latest_block['parentHash'].hex()}")
    print(f"  时间戳: {latest_block['timestamp']}")
    print(f"  时间: {datetime.fromtimestamp(latest_block['timestamp'])}")
    print(f"  矿工地址: {latest_block['miner']}")
    print(f"  Gas 限制: {latest_block['gasLimit']:,}")
    print(f"  Gas 使用量: {latest_block['gasUsed']:,}")
    print(f"  交易数量: {len(latest_block['transactions'])}")
    
    return latest_block


def get_block_by_number(block_number):
    """根据区块号获取区块信息"""
    print("\n" + "=" * 60)
    print(f"示例 2: 获取区块 #{block_number} 的信息")
    print("=" * 60)
    
    try:
        block = w3.eth.get_block(block_number)
        
        print(f"区块号: {block['number']}")
        print(f"区块哈希: {block['hash'].hex()}")
        print(f"时间: {datetime.fromtimestamp(block['timestamp'])}")
        print(f"交易数量: {len(block['transactions'])}")
        
        # 显示前 5 个交易哈希
        if block['transactions']:
            print(f"\n前 5 个交易哈希:")
            for i, tx_hash in enumerate(block['transactions'][:5]):
                print(f"  {i+1}. {tx_hash.hex()}")
        
        return block
    except Exception as e:
        print(f"❌ 获取区块失败: {e}")
        return None


def get_block_by_hash(block_hash):
    """根据区块哈希获取区块信息"""
    print("\n" + "=" * 60)
    print("示例 3: 根据区块哈希获取区块信息")
    print("=" * 60)
    
    try:
        block = w3.eth.get_block(block_hash)
        print(f"区块号: {block['number']}")
        print(f"区块哈希: {block['hash'].hex()}")
        print(f"时间: {datetime.fromtimestamp(block['timestamp'])}")
        return block
    except Exception as e:
        print(f"❌ 获取区块失败: {e}")
        return None


def get_block_range(start_block, end_block):
    """获取区块范围内的信息"""
    print("\n" + "=" * 60)
    print(f"示例 4: 获取区块范围 {start_block} - {end_block} 的信息")
    print("=" * 60)
    
    latest = w3.eth.block_number
    
    # 确保范围有效
    if start_block > latest:
        print(f"❌ 起始区块号 {start_block} 大于最新区块号 {latest}")
        return
    
    if end_block > latest:
        end_block = latest
        print(f"⚠️  结束区块号已调整为最新区块号: {end_block}")
    
    print(f"\n区块范围统计:")
    total_gas_used = 0
    total_transactions = 0
    
    for block_num in range(start_block, end_block + 1):
        try:
            block = w3.eth.get_block(block_num)
            total_gas_used += block['gasUsed']
            total_transactions += len(block['transactions'])
        except Exception as e:
            print(f"⚠️  获取区块 {block_num} 失败: {e}")
    
    print(f"  区块数量: {end_block - start_block + 1}")
    print(f"  总交易数: {total_transactions}")
    print(f"  总 Gas 使用量: {total_gas_used:,}")


def main():
    """主函数"""
    print("\n" + "📦 区块信息查询示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例 1: 获取最新区块
    latest_block = get_latest_block()
    
    if latest_block:
        # 示例 2: 获取前 10 个区块的信息
        if latest_block['number'] >= 10:
            get_block_by_number(latest_block['number'] - 10)
        
        # 示例 3: 根据哈希获取区块
        get_block_by_hash(latest_block['hash'])
        
        # 示例 4: 获取区块范围信息
        if latest_block['number'] >= 5:
            get_block_range(latest_block['number'] - 5, latest_block['number'])
    
    print("\n" + "=" * 60)
    print("💡 提示:")
    print("1. 区块号从 0 开始递增")
    print("2. 每个区块包含多个交易")
    print("3. 区块哈希是唯一的，可以用于验证区块完整性")
    print("4. 时间戳是 Unix 时间戳（秒）")
    print("=" * 60)


if __name__ == "__main__":
    main()

