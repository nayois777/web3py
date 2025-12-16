"""
03_account_info.py - 查询账户信息

这个示例展示了如何查询以太坊账户的余额和交易信息。
"""

from web3 import Web3

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def get_account_balance(address):
    """获取账户余额"""
    print("=" * 60)
    print("示例 1: 获取账户余额")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return
    
    # 检查地址格式
    if not w3.is_address(address):
        print(f"❌ 无效的地址格式: {address}")
        return
    
    # 转换为校验和地址（包含大小写）
    checksum_address = w3.to_checksum_address(address)
    print(f"账户地址: {checksum_address}")
    
    # 获取余额（单位: Wei）
    balance_wei = w3.eth.get_balance(checksum_address)
    
    # 转换为 ETH
    balance_eth = w3.from_wei(balance_wei, 'ether')
    
    print(f"余额 (Wei): {balance_wei:,}")
    print(f"余额 (ETH): {balance_eth}")
    
    return balance_wei, balance_eth


def get_transaction_count(address):
    """获取账户的交易计数（Nonce）"""
    print("\n" + "=" * 60)
    print("示例 2: 获取账户交易计数（Nonce）")
    print("=" * 60)
    
    checksum_address = w3.to_checksum_address(address)
    
    # 获取交易计数（包括待处理的交易）
    transaction_count = w3.eth.get_transaction_count(checksum_address)
    
    # 获取待处理的交易计数
    pending_count = w3.eth.get_transaction_count(checksum_address, 'pending')
    
    print(f"账户地址: {checksum_address}")
    print(f"已确认交易数: {transaction_count}")
    print(f"待处理交易数: {pending_count - transaction_count}")
    print(f"总交易数（包括待处理）: {pending_count}")
    
    return transaction_count


def get_transaction_history(address, limit=5):
    """获取账户的交易历史（简化版）"""
    print("\n" + "=" * 60)
    print(f"示例 3: 获取账户最近的 {limit} 笔交易")
    print("=" * 60)
    
    checksum_address = w3.to_checksum_address(address)
    
    # 注意：直接查询交易历史比较复杂，这里展示一个简化版本
    # 实际应用中，建议使用区块浏览器 API 或索引服务
    
    latest_block = w3.eth.block_number
    
    print(f"账户地址: {checksum_address}")
    print(f"扫描最新 {limit * 10} 个区块...")
    
    transactions_found = []
    
    # 扫描最近的区块
    for block_num in range(latest_block, max(0, latest_block - limit * 10), -1):
        try:
            block = w3.eth.get_block(block_num, full_transactions=True)
            
            for tx in block['transactions']:
                # 检查是否是发送方或接收方
                if tx['from'] and tx['from'].lower() == checksum_address.lower():
                    transactions_found.append({
                        'hash': tx['hash'].hex(),
                        'block': block_num,
                        'from': tx['from'],
                        'to': tx['to'],
                        'value': tx['value'],
                        'type': '发送'
                    })
                elif tx['to'] and tx['to'].lower() == checksum_address.lower():
                    transactions_found.append({
                        'hash': tx['hash'].hex(),
                        'block': block_num,
                        'from': tx['from'],
                        'to': tx['to'],
                        'value': tx['value'],
                        'type': '接收'
                    })
                
                if len(transactions_found) >= limit:
                    break
            
            if len(transactions_found) >= limit:
                break
        except Exception as e:
            continue
    
    if transactions_found:
        print(f"\n找到 {len(transactions_found)} 笔交易:")
        for i, tx in enumerate(transactions_found, 1):
            value_eth = w3.from_wei(tx['value'], 'ether')
            print(f"\n{i}. {tx['type']}交易")
            print(f"   交易哈希: {tx['hash']}")
            print(f"   区块号: {tx['block']}")
            print(f"   金额: {value_eth} ETH")
            print(f"   从: {tx['from']}")
            print(f"   到: {tx['to']}")
    else:
        print("未找到交易记录")
        print("💡 提示: 可以使用区块浏览器查看完整交易历史")


def validate_address(address):
    """验证地址格式"""
    print("\n" + "=" * 60)
    print("示例 4: 验证地址格式")
    print("=" * 60)
    
    print(f"原始地址: {address}")
    
    # 检查是否为有效地址
    is_valid = w3.is_address(address)
    print(f"是否为有效地址: {is_valid}")
    
    if is_valid:
        # 转换为校验和地址
        checksum = w3.to_checksum_address(address)
        print(f"校验和地址: {checksum}")
        
        # 转换为小写
        lower = address.lower()
        print(f"小写地址: {lower}")
        
        # 所有格式都指向同一个账户
        balance1 = w3.eth.get_balance(checksum)
        balance2 = w3.eth.get_balance(lower)
        print(f"余额验证: {balance1 == balance2}")


def main():
    """主函数"""
    print("\n" + "👤 账户信息查询示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 使用一些知名的测试账户地址（这些地址可能有余额）
    # 你也可以替换为任何以太坊地址
    
    # Vitalik Buterin 的地址（主网，这里仅作示例）
    test_addresses = [
        "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",  # 示例地址
        "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb",  # 另一个示例
    ]
    
    # 使用第一个地址进行演示
    address = test_addresses[0]
    
    # 示例 1: 获取余额
    get_account_balance(address)
    
    # 示例 2: 获取交易计数
    get_transaction_count(address)
    
    # 示例 3: 获取交易历史
    get_transaction_history(address, limit=3)
    
    # 示例 4: 验证地址格式
    validate_address(address)
    
    print("\n" + "=" * 60)
    print("💡 提示:")
    print("1. 地址不区分大小写，但建议使用校验和格式")
    print("2. 1 ETH = 10^18 Wei")
    print("3. Nonce 是账户发送的交易计数，从 0 开始")
    print("4. 查询交易历史建议使用区块浏览器 API（如 Etherscan）")
    print("5. 可以访问 https://sepolia.etherscan.io/ 查看账户详情")
    print("=" * 60)
    
    print("\n" + "🔍 尝试查询其他地址:")
    print("你可以修改代码中的 address 变量，查询任何以太坊地址的信息")


if __name__ == "__main__":
    main()

