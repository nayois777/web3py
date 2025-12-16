"""
01_create_account.py - 创建新账户

这个示例展示了如何创建新的以太坊账户。
"""

from eth_account import Account
from web3 import Web3
import secrets


def create_account_with_eth_account():
    """使用 eth_account 库创建账户"""
    print("=" * 60)
    print("方法 1: 使用 eth_account 库创建账户")
    print("=" * 60)
    
    # 创建新账户
    account = Account.create()
    
    print(f"私钥: {account.key.hex()}")
    print(f"地址: {account.address}")
    
    return account


def create_account_with_secrets():
    """使用 secrets 模块生成随机私钥"""
    print("\n" + "=" * 60)
    print("方法 2: 使用 secrets 模块生成私钥")
    print("=" * 60)
    
    # 生成 32 字节的随机私钥
    private_key = secrets.token_hex(32)
    
    # 从私钥创建账户
    account = Account.from_key(private_key)
    
    print(f"私钥: {private_key}")
    print(f"地址: {account.address}")
    
    return account


def create_account_with_extra_entropy():
    """使用额外熵创建账户（更安全）"""
    print("\n" + "=" * 60)
    print("方法 3: 使用额外熵创建账户")
    print("=" * 60)
    
    # 提供额外的随机性
    extra_entropy = secrets.token_bytes(32)
    account = Account.create(extra_entropy)
    
    print(f"私钥: {account.key.hex()}")
    print(f"地址: {account.address}")
    
    return account


def verify_account(account):
    """验证账户的有效性"""
    print("\n" + "=" * 60)
    print("验证账户")
    print("=" * 60)
    
    w3 = Web3()
    
    # 验证地址格式
    is_valid = w3.is_address(account.address)
    print(f"地址格式有效: {is_valid}")
    
    # 验证私钥长度
    private_key_hex = account.key.hex()
    print(f"私钥长度: {len(private_key_hex)} 字符 (应该是 64)")
    
    # 从私钥重新创建账户，验证一致性
    recovered_account = Account.from_key(private_key_hex)
    print(f"地址一致性: {recovered_account.address == account.address}")
    
    return is_valid and len(private_key_hex) == 64


def save_account_info(account, filename="account_info.txt"):
    """保存账户信息到文件（仅用于测试）"""
    print("\n" + "=" * 60)
    print("保存账户信息（仅用于测试）")
    print("=" * 60)
    
    # ⚠️ 警告：实际应用中，永远不要以明文保存私钥
    info = f"""账户信息
==========
地址: {account.address}
私钥: {account.key.hex()}

⚠️ 警告：这是测试账户，不要用于生产环境！
⚠️ 警告：不要将私钥分享给任何人！
⚠️ 警告：不要将包含私钥的文件提交到代码仓库！
"""
    
    try:
        with open(filename, 'w') as f:
            f.write(info)
        print(f"✅ 账户信息已保存到 {filename}")
        print("⚠️  请妥善保管此文件，不要泄露私钥！")
    except Exception as e:
        print(f"❌ 保存失败: {e}")


def main():
    """主函数"""
    print("\n" + "🔐 创建以太坊账户示例" + "\n")
    
    # 方法 1: 使用 eth_account（推荐）
    account1 = create_account_with_eth_account()
    
    # 验证账户
    verify_account(account1)
    
    # 方法 2: 使用 secrets
    account2 = create_account_with_secrets()
    
    # 方法 3: 使用额外熵
    account3 = create_account_with_extra_entropy()
    
    # 保存账户信息（可选，仅用于测试）
    # save_account_info(account1)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 私钥是账户的唯一凭证，丢失后无法恢复")
    print("2. 永远不要将私钥分享给任何人")
    print("3. 生产环境使用硬件钱包或专业密钥管理服务")
    print("4. 测试账户可以用于测试网络，不要在主网使用")
    print("5. 建议使用助记词（mnemonic）来备份账户")
    print("=" * 60)
    
    print("\n" + "📝 下一步:")
    print("1. 保存好私钥（安全的地方）")
    print("2. 在测试网络获取一些测试 ETH")
    print("3. 尝试导入账户（见 02_import_account.py）")


if __name__ == "__main__":
    main()

