"""
01_deploy_contract.py - 部署智能合约

这个示例展示了如何编译和部署智能合约到以太坊网络。
"""

from web3 import Web3
from eth_account import Account
import os
from dotenv import load_dotenv
import json

# 加载环境变量
load_dotenv()

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


# 一个简单的智能合约示例（Solidity）
SIMPLE_STORAGE_CONTRACT = """
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract SimpleStorage {
    uint256 public storedData;
    
    event ValueChanged(uint256 newValue);
    
    function set(uint256 x) public {
        storedData = x;
        emit ValueChanged(x);
    }
    
    function get() public view returns (uint256) {
        return storedData;
    }
}
"""


def compile_contract_solidity_code():
    """编译 Solidity 合约（需要 solc 编译器）"""
    print("=" * 60)
    print("编译智能合约")
    print("=" * 60)
    
    print("💡 提示: 实际编译需要使用 solc 编译器")
    print("💡 可以使用以下方法:")
    print("   1. 安装 solc: pip install py-solc-x")
    print("   2. 使用 Remix IDE 在线编译")
    print("   3. 使用 Hardhat 或 Truffle")
    print("   4. 使用已编译的字节码和 ABI")
    
    # 这里我们使用预编译的合约数据
    # 实际应用中，你应该从编译工具获取这些数据
    
    return None, None


def deploy_contract_from_bytecode(account, bytecode, abi):
    """从字节码部署合约"""
    print("\n" + "=" * 60)
    print("部署智能合约")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    # 检查账户余额
    balance = w3.eth.get_balance(account.address)
    balance_eth = w3.from_wei(balance, 'ether')
    print(f"部署账户: {account.address}")
    print(f"账户余额: {balance_eth} ETH")
    
    if balance_eth < 0.01:
        print("⚠️  余额可能不足，部署合约需要消耗 Gas")
    
    # 获取 Gas 价格
    gas_price = w3.eth.gas_price
    print(f"Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    
    # 估算 Gas（部署合约需要更多 Gas）
    try:
        estimated_gas = w3.eth.estimate_gas({
            'from': account.address,
            'data': bytecode
        })
        print(f"估算 Gas: {estimated_gas:,}")
    except Exception as e:
        print(f"⚠️  Gas 估算失败: {e}")
        estimated_gas = 500000  # 使用默认值
        print(f"使用默认 Gas: {estimated_gas:,}")
    
    # 获取 Nonce
    nonce = w3.eth.get_transaction_count(account.address)
    print(f"Nonce: {nonce}")
    
    # 构建部署交易
    transaction = {
        'from': account.address,
        'data': bytecode,
        'gas': estimated_gas,
        'gasPrice': gas_price,
        'nonce': nonce,
        'chainId': w3.eth.chain_id,
    }
    
    try:
        # 签名交易
        print(f"\n签名交易...")
        signed_txn = account.sign_transaction(transaction)
        
        # 发送交易
        print(f"发送部署交易...")
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"✅ 部署交易已发送！")
        print(f"交易哈希: {tx_hash.hex()}")
        
        # 等待确认
        print(f"等待交易确认...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=300)
        
        if receipt.status == 1:
            contract_address = receipt.contractAddress
            print(f"✅ 合约部署成功！")
            print(f"合约地址: {contract_address}")
            print(f"区块号: {receipt.blockNumber}")
            print(f"Gas 使用量: {receipt.gasUsed:,}")
            
            # 保存合约信息
            contract_info = {
                'address': contract_address,
                'abi': abi,
                'tx_hash': tx_hash.hex(),
                'block_number': receipt.blockNumber
            }
            
            return contract_info
        else:
            print(f"❌ 合约部署失败")
            return None
            
    except Exception as e:
        print(f"❌ 部署失败: {e}")
        return None


def deploy_contract_with_constructor(account, bytecode, abi, constructor_args):
    """部署带构造函数的合约"""
    print("\n" + "=" * 60)
    print("部署带构造函数的合约")
    print("=" * 60)
    
    # 如果有构造函数参数，需要编码
    # 这里简化处理，实际需要使用 Contract 类来编码
    
    print("💡 提示: 构造函数参数需要正确编码")
    print("💡 可以使用 Contract 类来构建完整的部署数据")
    
    return None


def save_contract_info(contract_info, filename="deployed_contract.json"):
    """保存合约信息到文件"""
    print("\n" + "=" * 60)
    print("保存合约信息")
    print("=" * 60)
    
    try:
        with open(filename, 'w') as f:
            json.dump(contract_info, f, indent=2)
        print(f"✅ 合约信息已保存到 {filename}")
    except Exception as e:
        print(f"❌ 保存失败: {e}")


def load_contract_info(filename="deployed_contract.json"):
    """从文件加载合约信息"""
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
    print("\n" + "📦 部署智能合约示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 从环境变量获取私钥
    private_key = os.getenv('PRIVATE_KEY')
    
    if not private_key:
        print("⚠️  未设置 PRIVATE_KEY 环境变量")
        print("💡 提示: 创建 .env 文件并添加 PRIVATE_KEY=your_private_key")
        print("\n演示模式: 展示部署流程（不会实际部署）")
        
        # 显示合约代码
        print("\n示例合约代码:")
        print(SIMPLE_STORAGE_CONTRACT)
        
        print("\n💡 要实际部署合约，你需要:")
        print("1. 编译合约获取字节码和 ABI")
        print("2. 设置 PRIVATE_KEY 环境变量")
        print("3. 确保账户有足够的测试 ETH")
        print("4. 使用 deploy_contract_from_bytecode 函数")
        
        return
    
    # 导入账户
    account = Account.from_key(private_key)
    print(f"使用账户: {account.address}")
    
    # 检查余额
    balance = w3.eth.get_balance(account.address)
    balance_eth = w3.from_wei(balance, 'ether')
    print(f"账户余额: {balance_eth} ETH")
    
    if balance_eth < 0.01:
        print("⚠️  余额可能不足，建议从水龙头获取测试 ETH")
        return
    
    # 示例：使用预编译的合约数据
    # 实际应用中，你需要先编译合约
    print("\n💡 提示: 要部署真实合约，需要:")
    print("1. 编译 Solidity 合约获取字节码和 ABI")
    print("2. 取消注释下面的代码并提供字节码和 ABI")
    
    # 示例字节码和 ABI（这是占位符，不是真实数据）
    # bytecode = "0x608060405234801561001057600080fd5b50..."
    # abi = [{"inputs": [...], "name": "set", ...}, ...]
    
    # 取消注释来实际部署
    # contract_info = deploy_contract_from_bytecode(account, bytecode, abi)
    # if contract_info:
    #     save_contract_info(contract_info)
    
    print("\n" + "=" * 60)
    print("💡 部署合约的步骤:")
    print("1. 编写 Solidity 合约代码")
    print("2. 使用 solc 或 Remix 编译合约")
    print("3. 获取字节码（bytecode）和 ABI")
    print("4. 使用 deploy_contract_from_bytecode 部署")
    print("5. 保存合约地址和 ABI 以便后续使用")
    print("=" * 60)
    
    print("\n" + "📝 推荐工具:")
    print("- Remix IDE: https://remix.ethereum.org/ (在线编译和部署)")
    print("- Hardhat: https://hardhat.org/ (本地开发框架)")
    print("- Truffle: https://trufflesuite.com/ (开发框架)")
    print("- py-solc-x: Python Solidity 编译器包装器")


if __name__ == "__main__":
    main()

