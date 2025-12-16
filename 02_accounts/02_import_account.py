"""
02_import_account.py - 导入账户

这个示例展示了如何从私钥或助记词导入以太坊账户。
"""

from eth_account import Account
from web3 import Web3
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


def import_from_private_key(private_key):
    """从私钥导入账户"""
    print("=" * 60)
    print("方法 1: 从私钥导入账户")
    print("=" * 60)
    
    try:
        # 确保私钥格式正确（移除 0x 前缀如果有）
        if private_key.startswith('0x'):
            private_key = private_key[2:]
        
        # 从私钥创建账户
        account = Account.from_key(private_key)
        
        print(f"✅ 成功导入账户")
        print(f"地址: {account.address}")
        print(f"私钥长度: {len(private_key)} 字符")
        
        return account
    except Exception as e:
        print(f"❌ 导入失败: {e}")
        return None


def import_from_private_key_file(filepath):
    """从文件读取私钥并导入账户"""
    print("\n" + "=" * 60)
    print("方法 2: 从文件读取私钥")
    print("=" * 60)
    
    try:
        with open(filepath, 'r') as f:
            private_key = f.read().strip()
        
        # 移除可能的换行符和空格
        private_key = private_key.replace('\n', '').replace(' ', '')
        
        account = import_from_private_key(private_key)
        return account
    except FileNotFoundError:
        print(f"❌ 文件不存在: {filepath}")
        return None
    except Exception as e:
        print(f"❌ 读取文件失败: {e}")
        return None


def import_from_env():
    """从环境变量导入账户"""
    print("\n" + "=" * 60)
    print("方法 3: 从环境变量导入账户")
    print("=" * 60)
    
    # 从环境变量读取私钥
    private_key = os.getenv('PRIVATE_KEY')
    
    if not private_key:
        print("❌ 环境变量 PRIVATE_KEY 未设置")
        print("💡 提示: 创建 .env 文件并添加 PRIVATE_KEY=your_private_key")
        return None
    
    account = import_from_private_key(private_key)
    return account


def verify_imported_account(account, w3):
    """验证导入的账户"""
    print("\n" + "=" * 60)
    print("验证导入的账户")
    print("=" * 60)
    
    if not account:
        print("❌ 账户无效")
        return False
    
    try:
        # 检查地址格式
        is_valid = w3.is_address(account.address)
        print(f"地址格式有效: {is_valid}")
        
        # 获取账户余额（如果连接到网络）
        if w3.is_connected():
            balance = w3.eth.get_balance(account.address)
            balance_eth = w3.from_wei(balance, 'ether')
            print(f"账户余额: {balance_eth} ETH")
        
        # 获取交易计数
        if w3.is_connected():
            nonce = w3.eth.get_transaction_count(account.address)
            print(f"交易计数 (Nonce): {nonce}")
        
        return True
    except Exception as e:
        print(f"❌ 验证失败: {e}")
        return False


def create_example_env_file():
    """创建示例 .env 文件"""
    print("\n" + "=" * 60)
    print("创建示例 .env 文件")
    print("=" * 60)
    
    env_content = """# 以太坊私钥（不要提交到代码仓库！）
# 格式: 64 个十六进制字符，可以带或不带 0x 前缀
PRIVATE_KEY=your_private_key_here

# 网络 RPC 端点（可选）
# SEPOLIA_RPC=https://rpc.sepolia.org
# INFURA_API_KEY=your_infura_api_key
"""
    
    try:
        if not os.path.exists('.env'):
            with open('.env.example', 'w') as f:
                f.write(env_content)
            print("✅ 已创建 .env.example 文件")
            print("💡 复制 .env.example 为 .env 并填入你的私钥")
        else:
            print("⚠️  .env 文件已存在")
    except Exception as e:
        print(f"❌ 创建文件失败: {e}")


def main():
    """主函数"""
    print("\n" + "📥 导入以太坊账户示例" + "\n")
    
    # 连接到测试网络（用于验证）
    w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))
    
    # 方法 1: 直接使用私钥字符串
    # ⚠️ 警告：这里仅用于演示，实际应用中不要硬编码私钥
    print("💡 提示: 以下示例需要提供真实的私钥")
    print("💡 为了安全，这里不执行实际的导入操作")
    print("💡 你可以取消注释下面的代码并提供你的私钥进行测试\n")
    
    # 示例私钥格式（这是无效的，仅用于演示格式）
    example_private_key = "0" * 64  # 这不是真实私钥
    
    print("示例代码:")
    print(f"private_key = 'your_64_character_hex_string'")
    print(f"account = import_from_private_key(private_key)")
    
    # 取消注释下面的代码来实际测试
    # account = import_from_private_key("your_private_key_here")
    # verify_imported_account(account, w3)
    
    # 方法 2: 从环境变量导入
    print("\n" + "推荐方法: 使用环境变量")
    create_example_env_file()
    
    # 如果设置了环境变量，尝试导入
    account_from_env = import_from_env()
    if account_from_env:
        verify_imported_account(account_from_env, w3)
    
    print("\n" + "=" * 60)
    print("💡 安全提示:")
    print("1. 永远不要将私钥硬编码在代码中")
    print("2. 使用环境变量或加密存储来保存私钥")
    print("3. 将 .env 文件添加到 .gitignore")
    print("4. 不要将包含私钥的文件提交到代码仓库")
    print("5. 生产环境使用硬件钱包或专业密钥管理服务")
    print("=" * 60)
    
    print("\n" + "📝 使用步骤:")
    print("1. 创建 .env 文件")
    print("2. 添加 PRIVATE_KEY=your_private_key")
    print("3. 运行此脚本导入账户")
    print("4. 验证账户信息")


if __name__ == "__main__":
    main()

