"""
03_gas_estimation.py - Gas 费用估算

这个示例展示了如何估算和管理 Gas 费用。
"""

from web3 import Web3
from eth_account import Account

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def get_current_gas_price():
    """获取当前 Gas 价格"""
    print("=" * 60)
    print("示例 1: 获取当前 Gas 价格")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return None
    
    # 获取当前 Gas 价格
    gas_price = w3.eth.gas_price
    
    print(f"当前 Gas 价格: {gas_price:,} Wei")
    print(f"当前 Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    print(f"当前 Gas 价格: {w3.from_wei(gas_price, 'ether')} ETH")
    
    return gas_price


def estimate_gas_for_transfer(to_address, value):
    """估算简单转账的 Gas"""
    print("\n" + "=" * 60)
    print("示例 2: 估算简单转账的 Gas")
    print("=" * 60)
    
    # 创建测试账户
    test_account = Account.create()
    
    # 构建交易
    transaction = {
        'to': w3.to_checksum_address(to_address),
        'value': value,
        'from': test_account.address,
    }
    
    try:
        # 估算 Gas
        estimated_gas = w3.eth.estimate_gas(transaction)
        print(f"接收方: {to_address}")
        print(f"金额: {w3.from_wei(value, 'ether')} ETH")
        print(f"估算 Gas: {estimated_gas:,}")
        print(f"标准转账 Gas: 21,000")
        print(f"差异: {estimated_gas - 21000}")
        
        return estimated_gas
    except Exception as e:
        print(f"❌ 估算失败: {e}")
        return None


def estimate_gas_for_contract_call(contract_address, function_data, from_address):
    """估算合约调用的 Gas"""
    print("\n" + "=" * 60)
    print("示例 3: 估算合约调用的 Gas")
    print("=" * 60)
    
    transaction = {
        'to': w3.to_checksum_address(contract_address),
        'data': function_data,
        'from': from_address,
    }
    
    try:
        estimated_gas = w3.eth.estimate_gas(transaction)
        print(f"合约地址: {contract_address}")
        print(f"函数数据: {function_data.hex()[:20]}...")
        print(f"估算 Gas: {estimated_gas:,}")
        
        return estimated_gas
    except Exception as e:
        print(f"❌ 估算失败: {e}")
        return None


def calculate_transaction_cost(gas_limit, gas_price):
    """计算交易总成本"""
    print("\n" + "=" * 60)
    print("示例 4: 计算交易总成本")
    print("=" * 60)
    
    total_cost_wei = gas_limit * gas_price
    total_cost_eth = w3.from_wei(total_cost_wei, 'ether')
    total_cost_gwei = w3.from_wei(total_cost_wei, 'gwei')
    
    print(f"Gas 限制: {gas_limit:,}")
    print(f"Gas 价格: {w3.from_wei(gas_price, 'gwei')} Gwei")
    print(f"总成本: {total_cost_wei:,} Wei")
    print(f"总成本: {total_cost_gwei} Gwei")
    print(f"总成本: {total_cost_eth} ETH")
    
    return total_cost_wei


def get_gas_price_strategies():
    """获取不同的 Gas 价格策略"""
    print("\n" + "=" * 60)
    print("示例 5: Gas 价格策略")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return
    
    current_gas_price = w3.eth.gas_price
    current_gwei = w3.from_wei(current_gas_price, 'gwei')
    
    print(f"当前 Gas 价格: {current_gwei} Gwei")
    print(f"\n不同策略的 Gas 价格:")
    
    # 策略 1: 快速确认（+20%）
    fast_gas_price = int(current_gas_price * 1.2)
    print(f"  快速确认 (+20%): {w3.from_wei(fast_gas_price, 'gwei')} Gwei")
    
    # 策略 2: 标准确认（当前价格）
    standard_gas_price = current_gas_price
    print(f"  标准确认 (当前): {w3.from_wei(standard_gas_price, 'gwei')} Gwei")
    
    # 策略 3: 慢速确认（-20%）
    slow_gas_price = int(current_gas_price * 0.8)
    print(f"  慢速确认 (-20%): {w3.from_wei(slow_gas_price, 'gwei')} Gwei")
    
    # 计算不同策略的成本（以 21000 Gas 为例）
    gas_limit = 21000
    print(f"\n不同策略的交易成本 (Gas Limit: {gas_limit:,}):")
    print(f"  快速: {w3.from_wei(gas_limit * fast_gas_price, 'ether')} ETH")
    print(f"  标准: {w3.from_wei(gas_limit * standard_gas_price, 'ether')} ETH")
    print(f"  慢速: {w3.from_wei(gas_limit * slow_gas_price, 'ether')} ETH")


def optimize_gas_price():
    """优化 Gas 价格建议"""
    print("\n" + "=" * 60)
    print("示例 6: Gas 价格优化建议")
    print("=" * 60)
    
    if not w3.is_connected():
        print("❌ 未连接到网络")
        return
    
    current_gas_price = w3.eth.gas_price
    current_gwei = w3.from_wei(current_gas_price, 'gwei')
    
    print(f"当前 Gas 价格: {current_gwei} Gwei")
    print(f"\n优化建议:")
    
    # 根据 Gas 价格给出建议
    if current_gwei < 1:
        print("  ✅ Gas 价格很低，适合发送交易")
    elif current_gwei < 10:
        print("  ⚠️  Gas 价格中等，建议等待或使用标准价格")
    else:
        print("  ⚠️  Gas 价格较高，建议:")
        print("     - 等待网络拥堵缓解")
        print("     - 使用较低 Gas 价格（交易可能较慢确认）")
        print("     - 或使用较高 Gas 价格（快速确认但成本高）")
    
    # 估算不同 Gas 价格下的确认时间（示例）
    print(f"\n预估确认时间（仅供参考）:")
    print(f"  {current_gwei * 1.2:.2f} Gwei (快速): ~1-2 分钟")
    print(f"  {current_gwei:.2f} Gwei (标准): ~2-5 分钟")
    print(f"  {current_gwei * 0.8:.2f} Gwei (慢速): ~5-15 分钟")


def main():
    """主函数"""
    print("\n" + "⛽ Gas 费用估算示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例 1: 获取当前 Gas 价格
    current_gas_price = get_current_gas_price()
    
    # 示例 2: 估算简单转账的 Gas
    test_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
    estimate_gas_for_transfer(test_address, w3.to_wei(0.001, 'ether'))
    
    # 示例 3: 计算交易成本
    if current_gas_price:
        gas_limit = 21000
        calculate_transaction_cost(gas_limit, current_gas_price)
    
    # 示例 4: Gas 价格策略
    get_gas_price_strategies()
    
    # 示例 5: 优化建议
    optimize_gas_price()
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. Gas 价格会随网络拥堵程度波动")
    print("2. 简单转账通常需要 21,000 Gas")
    print("3. 合约调用需要更多 Gas，取决于操作复杂度")
    print("4. 设置过低的 Gas 价格可能导致交易长时间不确认")
    print("5. 设置过高的 Gas 价格会浪费资金")
    print("6. 可以使用区块浏览器查看推荐的 Gas 价格")
    print("=" * 60)
    
    print("\n" + "📝 Gas 单位换算:")
    print("1 ETH = 10^9 Gwei = 10^18 Wei")
    print("1 Gwei = 10^9 Wei")
    print("\n常见操作 Gas 消耗:")
    print("- 简单转账: ~21,000 Gas")
    print("- ERC-20 转账: ~65,000 Gas")
    print("- 合约部署: ~100,000+ Gas")


if __name__ == "__main__":
    main()

