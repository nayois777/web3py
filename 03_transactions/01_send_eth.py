"""
01_send_eth.py - 发送 ETH

这个示例展示了如何构建和发送以太坊交易。
"""

from web3 import Web3
from eth_account import Account
import os
from dotenv import load_dotenv
import time

# 加载环境变量
load_dotenv()

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def check_balance(address):
    """检查账户余额"""
    balance = w3.eth.get_balance(address)
    balance_eth = w3.from_wei(balance, 'ether')
    return balance, balance_eth


def send_eth(from_account, to_address, amount_eth):
    """发送 ETH 交易"""
    print("=" * 60)
    print("发送 ETH 交易")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    # 检查发送方余额
    from_balance, from_balance_eth = check_balance(from_account.address)
    print(f"发送方地址: {from_account.address}")
    print(f"发送方余额: {from_balance_eth} ETH")
    
    if from_balance_eth < amount_eth:
        print(f"❌ 余额不足！需要 {amount_eth} ETH，但只有 {from_balance_eth} ETH")
        return None
    
    # 检查接收方地址
    if not w3.is_address(to_address):
        print(f"❌ 无效的接收方地址: {to_address}")
        return None
    
    to_address = w3.to_checksum_address(to_address)
    print(f"接收方地址: {to_address}")
    print(f"发送金额: {amount_eth} ETH")
    
    # 获取当前 Gas 价格
    gas_price = w3.eth.gas_price
    print(f"当前 Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    
    # 估算 Gas 限制（简单转账通常是 21000）
    gas_limit = 21000
    
    # 估算总费用
    estimated_cost = gas_limit * gas_price
    estimated_cost_eth = w3.from_wei(estimated_cost, 'ether')
    print(f"估算 Gas 费用: {estimated_cost_eth} ETH")
    
    # 检查余额是否足够支付交易费用
    total_needed = w3.to_wei(amount_eth, 'ether') + estimated_cost
    if from_balance < total_needed:
        print(f"❌ 余额不足支付交易费用！")
        print(f"   需要: {w3.from_wei(total_needed, 'ether')} ETH")
        print(f"   拥有: {from_balance_eth} ETH")
        return None
    
    # 获取 Nonce
    nonce = w3.eth.get_transaction_count(from_account.address)
    print(f"Nonce: {nonce}")
    
    # 构建交易
    transaction = {
        'to': to_address,
        'value': w3.to_wei(amount_eth, 'ether'),
        'gas': gas_limit,
        'gasPrice': gas_price,
        'nonce': nonce,
        'chainId': w3.eth.chain_id,
    }
    
    print(f"\n交易信息:")
    print(f"  从: {from_account.address}")
    print(f"  到: {to_address}")
    print(f"  金额: {amount_eth} ETH")
    print(f"  Gas: {gas_limit}")
    print(f"  Gas Price: {w3.from_wei(gas_price, 'gwei')} Gwei")
    print(f"  Nonce: {nonce}")
    
    try:
        # 签名交易
        print(f"\n签名交易...")
        signed_txn = from_account.sign_transaction(transaction)
        
        # 发送交易
        print(f"发送交易...")
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"✅ 交易已发送！")
        print(f"交易哈希: {tx_hash.hex()}")
        
        # 等待交易确认
        print(f"\n等待交易确认...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        
        if receipt.status == 1:
            print(f"✅ 交易成功确认！")
            print(f"区块号: {receipt.blockNumber}")
            print(f"Gas 使用量: {receipt.gasUsed}")
            print(f"交易哈希: {receipt.transactionHash.hex()}")
        else:
            print(f"❌ 交易失败")
        
        return receipt
        
    except Exception as e:
        print(f"❌ 发送交易失败: {e}")
        return None


def send_eth_with_custom_gas(from_account, to_address, amount_eth, gas_price_gwei=None, gas_limit=None):
    """使用自定义 Gas 设置发送 ETH"""
    print("\n" + "=" * 60)
    print("使用自定义 Gas 设置发送 ETH")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    # 设置 Gas 价格
    if gas_price_gwei is None:
        gas_price = w3.eth.gas_price
    else:
        gas_price = w3.to_wei(gas_price_gwei, 'gwei')
    
    # 设置 Gas 限制
    if gas_limit is None:
        gas_limit = 21000
    
    print(f"Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    print(f"Gas 限制: {gas_limit}")
    
    # 构建交易（与 send_eth 类似，但使用自定义 Gas）
    to_address = w3.to_checksum_address(to_address)
    nonce = w3.eth.get_transaction_count(from_account.address)
    
    transaction = {
        'to': to_address,
        'value': w3.to_wei(amount_eth, 'ether'),
        'gas': gas_limit,
        'gasPrice': gas_price,
        'nonce': nonce,
        'chainId': w3.eth.chain_id,
    }
    
    try:
        signed_txn = from_account.sign_transaction(transaction)
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"✅ 交易已发送！")
        print(f"交易哈希: {tx_hash.hex()}")
        
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        return receipt
    except Exception as e:
        print(f"❌ 发送交易失败: {e}")
        return None


def main():
    """主函数"""
    print("\n" + "💸 发送 ETH 交易示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 从环境变量获取私钥
    private_key = os.getenv('PRIVATE_KEY')
    
    if not private_key:
        print("⚠️  未设置 PRIVATE_KEY 环境变量")
        print("💡 提示: 创建 .env 文件并添加 PRIVATE_KEY=your_private_key")
        print("\n演示模式: 创建一个测试账户（不会实际发送交易）")
        
        # 创建测试账户用于演示
        test_account = Account.create()
        print(f"\n测试账户地址: {test_account.address}")
        print(f"测试账户私钥: {test_account.key.hex()}")
        print("\n⚠️  这是演示账户，没有余额，无法发送真实交易")
        print("💡 要发送真实交易，请:")
        print("   1. 设置 PRIVATE_KEY 环境变量")
        print("   2. 确保账户有足够的测试 ETH")
        print("   3. 取消注释下面的代码")
        return
    
    # 导入账户
    from_account = Account.from_key(private_key)
    print(f"使用账户: {from_account.address}")
    
    # 检查余额
    balance, balance_eth = check_balance(from_account.address)
    print(f"账户余额: {balance_eth} ETH")
    
    if balance_eth < 0.001:
        print("⚠️  余额不足，建议从水龙头获取测试 ETH")
        print("💡 Sepolia 水龙头: https://sepoliafaucet.com/")
        return
    
    # 接收方地址（可以修改为你自己的地址）
    to_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
    
    # 发送金额（ETH）
    amount = 0.001
    
    print(f"\n准备发送 {amount} ETH 到 {to_address}")
    print("⚠️  这是真实交易，将消耗 Gas 费用")
    
    # 取消注释下面的代码来实际发送交易
    # receipt = send_eth(from_account, to_address, amount)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 发送交易需要消耗 Gas，确保账户有足够余额")
    print("2. 交易一旦发送无法撤销")
    print("3. 使用测试网络进行练习")
    print("4. 交易确认可能需要几分钟")
    print("5. 可以通过区块浏览器查看交易详情")
    print("=" * 60)
    
    print("\n" + "📝 下一步:")
    print("1. 确保账户有足够的测试 ETH")
    print("2. 取消注释 send_eth 调用")
    print("3. 运行脚本发送交易")
    print("4. 在区块浏览器查看交易状态")


if __name__ == "__main__":
    main()

