"""
02_call_contract.py - 调用智能合约

这个示例展示了如何与已部署的智能合约交互，包括读取和写入操作。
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


# 示例合约 ABI（SimpleStorage 合约）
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
        "inputs": [],
        "name": "storedData",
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


def create_contract_instance(contract_address, abi):
    """创建合约实例"""
    print("=" * 60)
    print("创建合约实例")
    print("=" * 60)
    
    contract_address = w3.to_checksum_address(contract_address)
    
    # 创建合约实例
    contract = w3.eth.contract(address=contract_address, abi=abi)
    
    print(f"合约地址: {contract_address}")
    print(f"✅ 合约实例已创建")
    
    return contract


def call_view_function(contract, function_name, *args):
    """调用视图函数（读取操作，不消耗 Gas）"""
    print("\n" + "=" * 60)
    print(f"调用视图函数: {function_name}")
    print("=" * 60)
    
    try:
        # 获取函数
        func = contract.functions[function_name]
        
        # 调用函数（使用 call()）
        if args:
            result = func(*args).call()
        else:
            result = func().call()
        
        print(f"函数: {function_name}")
        if args:
            print(f"参数: {args}")
        print(f"结果: {result}")
        
        return result
    except Exception as e:
        print(f"❌ 调用失败: {e}")
        return None


def send_transaction_function(account, contract, function_name, *args, value=0):
    """调用状态改变函数（写入操作，消耗 Gas）"""
    print("\n" + "=" * 60)
    print(f"调用状态改变函数: {function_name}")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    try:
        # 获取函数
        func = contract.functions[function_name]
        
        # 构建交易
        if args:
            transaction = func(*args).build_transaction({
                'from': account.address,
                'nonce': w3.eth.get_transaction_count(account.address),
                'gasPrice': w3.eth.gas_price,
                'value': value,
                'chainId': w3.eth.chain_id,
            })
        else:
            transaction = func().build_transaction({
                'from': account.address,
                'nonce': w3.eth.get_transaction_count(account.address),
                'gasPrice': w3.eth.gas_price,
                'value': value,
                'chainId': w3.eth.chain_id,
            })
        
        # 估算 Gas
        try:
            estimated_gas = w3.eth.estimate_gas(transaction)
            transaction['gas'] = estimated_gas
            print(f"估算 Gas: {estimated_gas:,}")
        except Exception as e:
            print(f"⚠️  Gas 估算失败: {e}")
            transaction['gas'] = 100000  # 使用默认值
        
        print(f"函数: {function_name}")
        if args:
            print(f"参数: {args}")
        print(f"Gas 价格: {w3.from_wei(transaction['gasPrice'], 'gwei')} Gwei")
        
        # 签名交易
        print(f"\n签名交易...")
        signed_txn = account.sign_transaction(transaction)
        
        # 发送交易
        print(f"发送交易...")
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"✅ 交易已发送！")
        print(f"交易哈希: {tx_hash.hex()}")
        
        # 等待确认
        print(f"等待交易确认...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        
        if receipt.status == 1:
            print(f"✅ 交易成功确认！")
            print(f"区块号: {receipt.blockNumber}")
            print(f"Gas 使用量: {receipt.gasUsed:,}")
            return receipt
        else:
            print(f"❌ 交易失败")
            return None
            
    except Exception as e:
        print(f"❌ 调用失败: {e}")
        return None


def get_contract_info(contract):
    """获取合约信息"""
    print("\n" + "=" * 60)
    print("合约信息")
    print("=" * 60)
    
    print(f"合约地址: {contract.address}")
    print(f"合约代码: {contract.bytecode[:50]}...")
    print(f"\n可用函数:")
    for func_name in contract.functions:
        func = contract.functions[func_name]
        print(f"  - {func_name}")
        if func.abi:
            print(f"    类型: {func.abi.get('stateMutability', 'unknown')}")
    
    print(f"\n可用事件:")
    for event_name in contract.events:
        print(f"  - {event_name}")


def load_contract_from_file(filename="deployed_contract.json"):
    """从文件加载合约"""
    try:
        with open(filename, 'r') as f:
            contract_info = json.load(f)
        return contract_info
    except FileNotFoundError:
        print(f"⚠️  文件不存在: {filename}")
        return None
    except Exception as e:
        print(f"❌ 加载失败: {e}")
        return None


def main():
    """主函数"""
    print("\n" + "📞 调用智能合约示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例合约地址（你需要替换为实际部署的合约地址）
    # 这里使用一个占位符地址
    example_contract_address = "0x0000000000000000000000000000000000000000"
    
    print("💡 提示: 要调用真实合约，需要:")
    print("1. 已部署的合约地址")
    print("2. 合约的 ABI")
    print("3. 有足够余额的账户（用于写入操作）")
    
    # 尝试从文件加载合约信息
    contract_info = load_contract_from_file()
    
    if contract_info:
        contract_address = contract_info['address']
        abi = contract_info['abi']
        
        print(f"\n从文件加载合约: {contract_address}")
        
        # 创建合约实例
        contract = create_contract_instance(contract_address, abi)
        
        # 获取合约信息
        get_contract_info(contract)
        
        # 示例 1: 调用视图函数（读取）
        print("\n" + "=" * 60)
        print("示例: 调用视图函数")
        print("=" * 60)
        call_view_function(contract, "get")
        call_view_function(contract, "storedData")
        
        # 示例 2: 调用状态改变函数（写入）
        # 需要账户和私钥
        private_key = os.getenv('PRIVATE_KEY')
        if private_key:
            account = Account.from_key(private_key)
            print("\n" + "=" * 60)
            print("示例: 调用状态改变函数")
            print("=" * 60)
            # 取消注释来实际调用
            # send_transaction_function(account, contract, "set", 42)
        else:
            print("\n⚠️  未设置 PRIVATE_KEY，跳过写入操作示例")
    else:
        print("\n💡 演示模式: 展示如何调用合约")
        
        # 使用示例地址创建合约实例（仅用于演示）
        if example_contract_address != "0x0000000000000000000000000000000000000000":
            contract = create_contract_instance(example_contract_address, SIMPLE_STORAGE_ABI)
            get_contract_info(contract)
        else:
            print("\n示例代码:")
            print("""
# 1. 创建合约实例
contract = w3.eth.contract(address=contract_address, abi=abi)

# 2. 调用视图函数（读取）
result = contract.functions.get().call()

# 3. 调用状态改变函数（写入）
transaction = contract.functions.set(42).build_transaction({...})
signed_txn = account.sign_transaction(transaction)
tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
            """)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 视图函数（view/pure）使用 .call()，不消耗 Gas")
    print("2. 状态改变函数需要发送交易，消耗 Gas")
    print("3. 调用前确保账户有足够余额")
    print("4. 使用正确的 ABI 才能正确调用函数")
    print("5. 参数类型必须匹配合约定义")
    print("=" * 60)
    
    print("\n" + "📝 常见操作:")
    print("- 读取合约状态: contract.functions.functionName().call()")
    print("- 写入合约状态: contract.functions.functionName(args).transact({...})")
    print("- 发送 ETH 到合约: 在 transaction 中设置 'value' 字段")


if __name__ == "__main__":
    main()

