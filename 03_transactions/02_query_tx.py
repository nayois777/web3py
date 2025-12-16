"""
02_query_tx.py - 查询交易

这个示例展示了如何查询以太坊交易的详细信息。
"""

from web3 import Web3
from datetime import datetime

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def get_transaction_by_hash(tx_hash):
    """根据交易哈希获取交易信息"""
    print("=" * 60)
    print("示例 1: 根据交易哈希获取交易信息")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    try:
        # 获取交易信息
        tx = w3.eth.get_transaction(tx_hash)
        
        print(f"交易哈希: {tx['hash'].hex()}")
        print(f"区块号: {tx['blockNumber']}")
        print(f"区块哈希: {tx['blockHash'].hex()}")
        print(f"交易索引: {tx['transactionIndex']}")
        print(f"从: {tx['from']}")
        print(f"到: {tx['to']}")
        print(f"金额: {w3.from_wei(tx['value'], 'ether')} ETH")
        print(f"Gas: {tx['gas']:,}")
        print(f"Gas 价格: {w3.from_wei(tx['gasPrice'], 'gwei')} Gwei")
        print(f"Nonce: {tx['nonce']}")
        print(f"输入数据: {tx['input'].hex()}")
        
        return tx
    except Exception as e:
        print(f"❌ 获取交易失败: {e}")
        return None


def get_transaction_receipt(tx_hash):
    """获取交易回执（包含执行结果）"""
    print("\n" + "=" * 60)
    print("示例 2: 获取交易回执")
    print("=" * 60)
    
    try:
        receipt = w3.eth.get_transaction_receipt(tx_hash)
        
        print(f"交易哈希: {receipt['transactionHash'].hex()}")
        print(f"区块号: {receipt['blockNumber']}")
        print(f"区块哈希: {receipt['blockHash'].hex()}")
        print(f"交易索引: {receipt['transactionIndex']}")
        print(f"Gas 使用量: {receipt['gasUsed']:,}")
        print(f"状态: {'✅ 成功' if receipt['status'] == 1 else '❌ 失败'}")
        print(f"合约地址: {receipt['contractAddress'] if receipt['contractAddress'] else 'N/A'}")
        print(f"日志数量: {len(receipt['logs'])}")
        
        # 显示日志
        if receipt['logs']:
            print(f"\n事件日志:")
            for i, log in enumerate(receipt['logs'][:3], 1):  # 只显示前 3 个
                print(f"  {i}. 地址: {log['address']}")
                print(f"     主题: {[topic.hex() for topic in log['topics']]}")
                print(f"     数据: {log['data'].hex()[:66]}...")
        
        return receipt
    except Exception as e:
        print(f"❌ 获取交易回执失败: {e}")
        return None


def wait_for_transaction(tx_hash, timeout=120):
    """等待交易确认"""
    print("\n" + "=" * 60)
    print("示例 3: 等待交易确认")
    print("=" * 60)
    
    print(f"交易哈希: {tx_hash.hex()}")
    print(f"等待确认（最多 {timeout} 秒）...")
    
    try:
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=timeout)
        
        print(f"✅ 交易已确认！")
        print(f"区块号: {receipt['blockNumber']}")
        print(f"状态: {'✅ 成功' if receipt['status'] == 1 else '❌ 失败'}")
        print(f"Gas 使用量: {receipt['gasUsed']:,}")
        
        return receipt
    except Exception as e:
        print(f"❌ 等待交易确认失败: {e}")
        return None


def get_transaction_count(address):
    """获取账户的交易计数"""
    print("\n" + "=" * 60)
    print("示例 4: 获取账户交易计数")
    print("=" * 60)
    
    address = w3.to_checksum_address(address)
    
    # 已确认的交易数
    confirmed_count = w3.eth.get_transaction_count(address)
    
    # 包括待处理的交易数
    pending_count = w3.eth.get_transaction_count(address, 'pending')
    
    print(f"账户地址: {address}")
    print(f"已确认交易数: {confirmed_count}")
    print(f"待处理交易数: {pending_count - confirmed_count}")
    print(f"总交易数: {pending_count}")
    
    return confirmed_count, pending_count


def check_transaction_status(tx_hash):
    """检查交易状态"""
    print("\n" + "=" * 60)
    print("示例 5: 检查交易状态")
    print("=" * 60)
    
    try:
        # 尝试获取交易
        tx = w3.eth.get_transaction(tx_hash)
        
        if tx['blockNumber'] is None:
            print("⏳ 交易待处理中...")
            return "pending"
        
        # 获取交易回执
        receipt = w3.eth.get_transaction_receipt(tx_hash)
        
        if receipt['status'] == 1:
            print("✅ 交易成功")
            print(f"确认数: {w3.eth.block_number - receipt['blockNumber']}")
            return "success"
        else:
            print("❌ 交易失败")
            return "failed"
            
    except Exception as e:
        if "not found" in str(e).lower():
            print("❌ 交易不存在")
            return "not_found"
        else:
            print(f"❌ 检查失败: {e}")
            return "error"


def get_block_transactions(block_number):
    """获取区块中的所有交易"""
    print("\n" + "=" * 60)
    print(f"示例 6: 获取区块 #{block_number} 中的交易")
    print("=" * 60)
    
    try:
        block = w3.eth.get_block(block_number, full_transactions=True)
        
        print(f"区块号: {block['number']}")
        print(f"交易数量: {len(block['transactions'])}")
        
        if block['transactions']:
            print(f"\n交易列表:")
            for i, tx in enumerate(block['transactions'][:5], 1):  # 只显示前 5 个
                value_eth = w3.from_wei(tx['value'], 'ether')
                print(f"  {i}. {tx['hash'].hex()}")
                print(f"     从: {tx['from']}")
                print(f"     到: {tx['to']}")
                print(f"     金额: {value_eth} ETH")
        
        return block['transactions']
    except Exception as e:
        print(f"❌ 获取区块交易失败: {e}")
        return []


def main():
    """主函数"""
    print("\n" + "🔍 交易查询示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例交易哈希（Sepolia 测试网上的真实交易）
    # 你可以替换为任何交易哈希
    example_tx_hash = "0x0"  # 这不是真实交易哈希
    
    print("💡 提示: 要查询真实交易，请提供交易哈希")
    print("💡 可以从区块浏览器（如 Etherscan）获取交易哈希\n")
    
    # 示例 1: 根据哈希获取交易
    # 取消注释并填入真实交易哈希来测试
    # tx = get_transaction_by_hash(Web3.to_bytes(hexstr=example_tx_hash))
    
    # 示例 2: 获取交易回执
    # receipt = get_transaction_receipt(Web3.to_bytes(hexstr=example_tx_hash))
    
    # 示例 3: 等待交易确认
    # receipt = wait_for_transaction(Web3.to_bytes(hexstr=example_tx_hash))
    
    # 示例 4: 获取账户交易计数
    example_address = "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
    get_transaction_count(example_address)
    
    # 示例 5: 检查交易状态
    # status = check_transaction_status(Web3.to_bytes(hexstr=example_tx_hash))
    
    # 示例 6: 获取区块交易
    latest_block = w3.eth.block_number
    if latest_block > 0:
        get_block_transactions(latest_block)
    
    print("\n" + "=" * 60)
    print("💡 提示:")
    print("1. 交易哈希是唯一的，可以用于查询任何交易")
    print("2. 交易回执包含执行结果和事件日志")
    print("3. 交易状态: pending（待处理）、success（成功）、failed（失败）")
    print("4. 可以通过区块浏览器查看交易详情")
    print("5. 使用 wait_for_transaction_receipt 等待交易确认")
    print("=" * 60)
    
    print("\n" + "📝 使用方法:")
    print("1. 从区块浏览器获取交易哈希")
    print("2. 取消注释相应的示例代码")
    print("3. 运行脚本查询交易信息")


if __name__ == "__main__":
    main()

