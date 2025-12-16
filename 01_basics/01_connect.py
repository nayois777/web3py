"""
01_connect.py - 连接到区块链网络

这个示例展示了如何使用 Web3.py 连接到不同的以太坊网络。
"""

from web3 import Web3

def connect_to_public_rpc():
    """连接到公共 RPC 节点（无需 API Key）"""
    print("=" * 60)
    print("示例 1: 连接到公共 RPC 节点")
    print("=" * 60)
    
    # 使用公共 RPC 端点（可能较慢或不稳定）
    # Sepolia 测试网
    sepolia_rpc = "https://rpc.sepolia.org"
    
    # 创建 Web3 实例
    w3 = Web3(Web3.HTTPProvider(sepolia_rpc))
    
    # 检查连接状态
    if w3.is_connected():
        print(f"✅ 成功连接到 Sepolia 测试网")
        print(f"当前区块号: {w3.eth.block_number}")
        print(f"链 ID: {w3.eth.chain_id}")
    else:
        print("❌ 连接失败")
    
    return w3


def connect_to_infura():
    """连接到 Infura 节点（需要 API Key）"""
    print("\n" + "=" * 60)
    print("示例 2: 连接到 Infura（需要 API Key）")
    print("=" * 60)
    
    # 注意：实际使用时，应该从环境变量读取 API Key
    # 这里使用占位符，你需要替换为真实的 API Key
    INFURA_API_KEY = "YOUR_INFURA_API_KEY"
    
    # Infura 端点格式
    infura_url = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"
    
    try:
        w3 = Web3(Web3.HTTPProvider(infura_url))
        if w3.is_connected():
            print(f"✅ 成功连接到 Infura Sepolia 测试网")
            print(f"当前区块号: {w3.eth.block_number}")
        else:
            print("❌ 连接失败（可能是 API Key 无效）")
    except Exception as e:
        print(f"❌ 连接出错: {e}")
        print("💡 提示: 如果没有 Infura API Key，可以跳过这个示例")


def connect_to_local():
    """连接到本地节点（如 Ganache）"""
    print("\n" + "=" * 60)
    print("示例 3: 连接到本地节点（Ganache）")
    print("=" * 60)
    
    # Ganache 默认地址和端口
    # 如果使用不同的端口，请修改这里
    local_url = "http://127.0.0.1:8545"
    
    print(f"尝试连接到: {local_url}")
    print("💡 提示: 请确保 Ganache 正在运行")
    
    try:
        w3 = Web3(Web3.HTTPProvider(local_url))
        
        if w3.is_connected():
            print(f"✅ 成功连接到本地 Ganache 节点")
            print(f"当前区块号: {w3.eth.block_number}")
            print(f"链 ID: {w3.eth.chain_id}")
            
            # 获取账户列表（Ganache 默认创建 10 个账户）
            accounts = w3.eth.accounts
            print(f"可用账户数量: {len(accounts)}")
            
            if accounts:
                print(f"\n前 3 个账户地址:")
                for i, account in enumerate(accounts[:3], 1):
                    balance = w3.eth.get_balance(account)
                    balance_eth = Web3.from_wei(balance, 'ether')
                    print(f"  {i}. {account}")
                    print(f"     余额: {balance_eth} ETH")
            
            return w3
        else:
            print("❌ 连接失败")
            print("💡 请检查:")
            print("   1. Ganache 是否正在运行")
            print("   2. 端口号是否正确（默认 8545）")
            print("   3. 查看 GANACHE_GUIDE.md 了解如何启动 Ganache")
            return None
    except Exception as e:
        print(f"❌ 连接出错: {e}")
        print("💡 请确保 Ganache 正在运行")
        print("💡 查看 GANACHE_GUIDE.md 了解详细设置步骤")
        return None


def get_network_info(w3):
    """获取网络信息"""
    print("\n" + "=" * 60)
    print("网络信息")
    print("=" * 60)
    
    try:
        # 获取当前区块号
        block_number = w3.eth.block_number
        print(f"当前区块号: {block_number}")
        
        # 获取链 ID
        chain_id = w3.eth.chain_id
        print(f"链 ID: {chain_id}")
        
        # 获取 Gas 价格（单位: Wei）
        gas_price = w3.eth.gas_price
        print(f"当前 Gas 价格: {gas_price} Wei")
        print(f"当前 Gas 价格: {Web3.from_wei(gas_price, 'gwei')} Gwei")
        
        # 获取最新区块
        latest_block = w3.eth.get_block('latest')
        print(f"最新区块哈希: {latest_block['hash'].hex()}")
        print(f"区块时间戳: {latest_block['timestamp']}")
        
    except Exception as e:
        print(f"❌ 获取网络信息失败: {e}")


def main():
    """主函数"""
    print("\n" + "🔗 Web3.py 连接示例" + "\n")
    
    # 首先尝试连接本地 Ganache（推荐用于本地测试）
    print("💡 提示: 优先尝试连接本地 Ganache（如果已启动）")
    w3 = connect_to_local()
    
    # 如果本地连接失败，尝试公共 RPC
    if not w3 or not w3.is_connected():
        print("\n" + "=" * 60)
        print("本地连接失败，尝试连接公共测试网...")
        print("=" * 60)
        w3 = connect_to_public_rpc()
    
    # 获取网络信息
    if w3 and w3.is_connected():
        get_network_info(w3)
    
    # 示例 2: Infura（可选）
    # connect_to_infura()
    
    print("\n" + "=" * 60)
    print("💡 提示:")
    print("1. 本地开发推荐使用 Ganache（免费、快速、无需网络）")
    print("2. 查看 GANACHE_GUIDE.md 了解如何设置 Ganache")
    print("3. 公共 RPC 节点可能较慢，生产环境建议使用 Infura 或 Alchemy")
    print("4. 获取 Infura API Key: https://infura.io/")
    print("5. 获取 Alchemy API Key: https://www.alchemy.com/")
    print("=" * 60)


if __name__ == "__main__":
    main()

