"""
test_with_ganache.py - 使用 Ganache 进行本地测试

这个示例专门用于演示如何与本地 Ganache 节点交互。
运行前请确保 Ganache 正在运行！
"""

from web3 import Web3
from eth_account import Account

# Ganache 默认地址
GANACHE_URL = "http://127.0.0.1:8545"

def connect_to_ganache():
    """连接到 Ganache"""
    print("=" * 60)
    print("连接到本地 Ganache 节点")
    print("=" * 60)
    
    w3 = Web3(Web3.HTTPProvider(GANACHE_URL))
    
    if w3.is_connected():
        print(f"✅ 成功连接到 Ganache")
        print(f"当前区块号: {w3.eth.block_number}")
        print(f"链 ID: {w3.eth.chain_id}")
        return w3
    else:
        print("❌ 连接失败")
        print("\n请确保:")
        print("1. Ganache 正在运行")
        print("2. 端口号是 8545（或修改代码中的端口）")
        print("3. 查看 GANACHE_GUIDE.md 了解如何启动 Ganache")
        return None


def get_ganache_accounts(w3):
    """获取 Ganache 的测试账户"""
    print("\n" + "=" * 60)
    print("获取 Ganache 测试账户")
    print("=" * 60)
    
    accounts = w3.eth.accounts
    print(f"Ganache 创建了 {len(accounts)} 个测试账户")
    
    print(f"\n账户列表:")
    for i, account in enumerate(accounts, 1):
        balance = w3.eth.get_balance(account)
        balance_eth = w3.from_wei(balance, 'ether')
        print(f"  {i}. {account}")
        print(f"     余额: {balance_eth} ETH")
    
    return accounts


def send_test_transaction(w3, from_account, to_address, amount_eth):
    """发送测试交易"""
    print("\n" + "=" * 60)
    print("发送测试交易")
    print("=" * 60)
    
    # 检查余额
    from_balance = w3.eth.get_balance(from_account.address)
    from_balance_eth = w3.from_wei(from_balance, 'ether')
    
    print(f"发送方: {from_account.address}")
    print(f"发送方余额: {from_balance_eth} ETH")
    print(f"接收方: {to_address}")
    print(f"发送金额: {amount_eth} ETH")
    
    if from_balance_eth < amount_eth:
        print("❌ 余额不足")
        return None
    
    # 构建交易
    transaction = {
        'to': to_address,
        'value': w3.to_wei(amount_eth, 'ether'),
        'gas': 21000,
        'gasPrice': w3.eth.gas_price,
        'nonce': w3.eth.get_transaction_count(from_account.address),
        'chainId': w3.eth.chain_id,
    }
    
    try:
        # 签名交易
        signed_txn = from_account.sign_transaction(transaction)
        
        # 发送交易
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"✅ 交易已发送")
        print(f"交易哈希: {tx_hash.hex()}")
        
        # 等待确认（Ganache 中交易立即确认）
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if receipt.status == 1:
            print(f"✅ 交易成功确认")
            print(f"区块号: {receipt.blockNumber}")
            print(f"Gas 使用量: {receipt.gasUsed}")
        else:
            print("❌ 交易失败")
        
        return receipt
    except Exception as e:
        print(f"❌ 发送交易失败: {e}")
        return None


def main():
    """主函数"""
    print("\n" + "🧪 Ganache 本地测试示例" + "\n")
    
    # 连接到 Ganache
    w3 = connect_to_ganache()
    
    if not w3:
        print("\n" + "=" * 60)
        print("无法连接到 Ganache")
        print("=" * 60)
        print("\n请按照以下步骤操作:")
        print("1. 下载并安装 Ganache: https://trufflesuite.com/ganache/")
        print("2. 启动 Ganache（点击 Quickstart）")
        print("3. 确保端口是 8545（默认）")
        print("4. 重新运行此脚本")
        print("\n或查看 GANACHE_GUIDE.md 了解详细说明")
        return
    
    # 获取测试账户
    accounts = get_ganache_accounts(w3)
    
    if len(accounts) < 2:
        print("❌ Ganache 账户不足，需要至少 2 个账户")
        return
    
    # 使用第一个账户作为发送方
    # 注意：在 Ganache 中，你需要从 Ganache 界面获取私钥
    print("\n" + "=" * 60)
    print("💡 重要提示")
    print("=" * 60)
    print("要发送交易，你需要:")
    print("1. 从 Ganache 界面复制账户的私钥")
    print("2. 使用以下代码导入账户:")
    print("   from eth_account import Account")
    print("   private_key = '从 Ganache 复制的私钥'")
    print("   account = Account.from_key(private_key)")
    print("\n或者直接使用 w3.eth.accounts[0] 作为发送方地址")
    print("（但需要 Ganache 的私钥来签名交易）")
    
    # 示例：显示如何获取账户信息
    print("\n" + "=" * 60)
    print("账户使用示例")
    print("=" * 60)
    print(f"账户 0 地址: {accounts[0]}")
    print(f"账户 1 地址: {accounts[1]}")
    print(f"\n要发送交易，从 Ganache 复制账户 0 的私钥，然后:")
    print("""
# 导入账户
from eth_account import Account
private_key = '从 Ganache 复制的私钥'
account = Account.from_key(private_key)

# 发送交易
send_test_transaction(w3, account, accounts[1], 1.0)
    """)
    
    print("\n" + "=" * 60)
    print("✅ Ganache 连接成功！")
    print("=" * 60)
    print("现在你可以:")
    print("1. 使用测试账户进行开发")
    print("2. 部署智能合约到本地网络")
    print("3. 测试交易和合约交互")
    print("4. 所有操作都是免费的，无需真实 ETH")


if __name__ == "__main__":
    main()

