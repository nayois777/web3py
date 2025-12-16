"""
03_sign_message.py - 签名消息

这个示例展示了如何使用私钥对消息进行签名，以及如何验证签名。
"""

from eth_account import Account
from eth_account.messages import encode_defunct
from web3 import Web3
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 连接到测试网络
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def sign_message(account, message):
    """签名消息"""
    print("=" * 60)
    print("示例 1: 签名消息")
    print("=" * 60)
    
    print(f"原始消息: {message}")
    print(f"签名账户: {account.address}")
    
    # 编码消息（使用 EIP-191 标准格式）
    encoded_message = encode_defunct(text=message)
    
    # 签名消息
    signed_message = account.sign_message(encoded_message)
    
    print(f"\n签名结果:")
    print(f"  消息哈希: {signed_message.messageHash.hex()}")
    print(f"  签名 (r): {signed_message.signature.hex()[:64]}")
    print(f"  签名 (s): {signed_message.signature.hex()[64:128]}")
    print(f"  签名 (v): {signed_message.signature.hex()[128:]}")
    print(f"  完整签名: {signed_message.signature.hex()}")
    
    return signed_message


def verify_signature(message, signature, expected_address):
    """验证签名"""
    print("\n" + "=" * 60)
    print("示例 2: 验证签名")
    print("=" * 60)
    
    # 编码消息
    encoded_message = encode_defunct(text=message)
    
    # 恢复签名者地址
    recovered_address = Account.recover_message(encoded_message, signature=signature)
    
    print(f"原始消息: {message}")
    print(f"预期地址: {expected_address}")
    print(f"恢复地址: {recovered_address}")
    print(f"签名有效: {recovered_address.lower() == expected_address.lower()}")
    
    return recovered_address.lower() == expected_address.lower()


def sign_transaction_data(account, to_address, value, nonce, gas_price, gas_limit, chain_id):
    """签名交易数据（不发送）"""
    print("\n" + "=" * 60)
    print("示例 3: 签名交易数据")
    print("=" * 60)
    
    # 构建交易字典
    transaction = {
        'to': to_address,
        'value': value,  # Wei
        'gas': gas_limit,
        'gasPrice': gas_price,
        'nonce': nonce,
        'chainId': chain_id,
    }
    
    print(f"交易信息:")
    print(f"  从: {account.address}")
    print(f"  到: {to_address}")
    print(f"  金额: {w3.from_wei(value, 'ether')} ETH")
    print(f"  Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    print(f"  Gas 限制: {gas_limit}")
    print(f"  Nonce: {nonce}")
    print(f"  链 ID: {chain_id}")
    
    # 签名交易
    signed_txn = account.sign_transaction(transaction)
    
    print(f"\n签名结果:")
    print(f"  原始交易哈希: {signed_txn.hash.hex()}")
    print(f"  签名交易 (rawTransaction): {signed_txn.rawTransaction.hex()}")
    
    return signed_txn


def sign_typed_data_example(account):
    """签名结构化数据（EIP-712）示例"""
    print("\n" + "=" * 60)
    print("示例 4: 签名结构化数据 (EIP-712)")
    print("=" * 60)
    
    # EIP-712 结构化数据
    domain = {
        'name': 'MyDApp',
        'version': '1',
        'chainId': 11155111,  # Sepolia
        'verifyingContract': '0x0000000000000000000000000000000000000000',
    }
    
    message = {
        'from': {
            'name': 'Alice',
            'wallet': account.address
        },
        'to': {
            'name': 'Bob',
            'wallet': '0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb'
        },
        'contents': 'Hello, Bob!'
    }
    
    types = {
        'EIP712Domain': [
            {'name': 'name', 'type': 'string'},
            {'name': 'version', 'type': 'string'},
            {'name': 'chainId', 'type': 'uint256'},
            {'name': 'verifyingContract', 'type': 'address'},
        ],
        'Mail': [
            {'name': 'from', 'type': 'Person'},
            {'name': 'to', 'type': 'Person'},
            {'name': 'contents', 'type': 'string'},
        ],
        'Person': [
            {'name': 'name', 'type': 'string'},
            {'name': 'wallet', 'type': 'address'},
        ],
    }
    
    print(f"结构化数据:")
    print(f"  域: {domain}")
    print(f"  消息: {message}")
    
    # 签名结构化数据
    signed_message = account.sign_typed_data(domain, types, message)
    
    print(f"\n签名结果:")
    print(f"  消息哈希: {signed_message.messageHash.hex()}")
    print(f"  签名: {signed_message.signature.hex()}")
    
    return signed_message


def main():
    """主函数"""
    print("\n" + "✍️  消息签名示例" + "\n")
    
    # 创建或导入账户
    # 方法 1: 创建新账户（仅用于测试）
    print("💡 提示: 这里创建一个测试账户用于演示")
    print("💡 实际应用中，你应该从环境变量导入账户\n")
    
    test_account = Account.create()
    print(f"测试账户地址: {test_account.address}\n")
    
    # 示例 1: 签名简单消息
    message = "Hello, Web3.py!"
    signed = sign_message(test_account, message)
    
    # 示例 2: 验证签名
    verify_signature(message, signed.signature, test_account.address)
    
    # 示例 3: 签名交易数据
    if w3.is_connected():
        chain_id = w3.eth.chain_id
        gas_price = w3.eth.gas_price
        nonce = w3.eth.get_transaction_count(test_account.address)
        
        # 示例交易（不会实际发送）
        to_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
        value = w3.to_wei(0.001, 'ether')
        gas_limit = 21000
        
        signed_txn = sign_transaction_data(
            test_account,
            to_address,
            value,
            nonce,
            gas_price,
            gas_limit,
            chain_id
        )
        
        print("\n💡 提示: 这只是签名交易，并没有发送")
        print("💡 要发送交易，使用: w3.eth.send_raw_transaction(signed_txn.rawTransaction)")
    
    # 示例 4: 签名结构化数据
    sign_typed_data_example(test_account)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 消息签名用于身份验证，不消耗 Gas")
    print("2. 签名是确定性的，相同消息和私钥总是产生相同签名")
    print("3. 任何人都可以验证签名，但只有私钥持有者可以创建签名")
    print("4. EIP-712 结构化数据签名更安全，推荐用于 DApp")
    print("5. 交易签名后需要发送到网络才会执行")
    print("=" * 60)
    
    print("\n" + "📝 应用场景:")
    print("1. 用户登录验证")
    print("2. 数字资产所有权证明")
    print("3. 去中心化投票")
    print("4. 消息认证")


if __name__ == "__main__":
    main()

