"""
02_batch_operations.py - 批量操作

这个示例展示了如何高效地执行批量操作。
"""

from web3 import Web3
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

# 连接到 Sepolia 测试网
w3 = Web3(Web3.HTTPProvider("https://rpc.sepolia.org"))


def batch_get_balances(addresses):
    """批量获取账户余额"""
    print("=" * 60)
    print("示例 1: 批量获取账户余额（串行）")
    print("=" * 60)
    
    start_time = time.time()
    balances = {}
    
    for address in addresses:
        try:
            balance = w3.eth.get_balance(address)
            balances[address] = balance
            print(f"{address}: {w3.from_wei(balance, 'ether')} ETH")
        except Exception as e:
            print(f"❌ 获取 {address} 余额失败: {e}")
            balances[address] = None
    
    elapsed_time = time.time() - start_time
    print(f"\n总耗时: {elapsed_time:.2f} 秒")
    print(f"平均每个: {elapsed_time / len(addresses):.2f} 秒")
    
    return balances


def batch_get_balances_parallel(addresses, max_workers=5):
    """并行批量获取账户余额"""
    print("\n" + "=" * 60)
    print(f"示例 2: 并行批量获取账户余额（{max_workers} 个线程）")
    print("=" * 60)
    
    start_time = time.time()
    balances = {}
    
    def get_balance(address):
        try:
            balance = w3.eth.get_balance(address)
            return address, balance
        except Exception as e:
            print(f"❌ 获取 {address} 余额失败: {e}")
            return address, None
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_address = {executor.submit(get_balance, addr): addr for addr in addresses}
        
        for future in as_completed(future_to_address):
            address, balance = future.result()
            balances[address] = balance
            if balance is not None:
                print(f"{address}: {w3.from_wei(balance, 'ether')} ETH")
    
    elapsed_time = time.time() - start_time
    print(f"\n总耗时: {elapsed_time:.2f} 秒")
    print(f"平均每个: {elapsed_time / len(addresses):.2f} 秒")
    
    return balances


def batch_get_transactions(tx_hashes):
    """批量获取交易信息"""
    print("\n" + "=" * 60)
    print("示例 3: 批量获取交易信息")
    print("=" * 60)
    
    start_time = time.time()
    transactions = {}
    
    for tx_hash in tx_hashes:
        try:
            tx = w3.eth.get_transaction(tx_hash)
            transactions[tx_hash] = tx
            print(f"{tx_hash.hex()[:20]}...: 区块 #{tx['blockNumber']}")
        except Exception as e:
            print(f"❌ 获取交易失败: {e}")
            transactions[tx_hash] = None
    
    elapsed_time = time.time() - start_time
    print(f"\n总耗时: {elapsed_time:.2f} 秒")
    
    return transactions


def batch_get_blocks(block_numbers):
    """批量获取区块信息"""
    print("\n" + "=" * 60)
    print("示例 4: 批量获取区块信息")
    print("=" * 60)
    
    start_time = time.time()
    blocks = {}
    
    for block_num in block_numbers:
        try:
            block = w3.eth.get_block(block_num)
            blocks[block_num] = block
            print(f"区块 #{block_num}: {len(block['transactions'])} 笔交易")
        except Exception as e:
            print(f"❌ 获取区块失败: {e}")
            blocks[block_num] = None
    
    elapsed_time = time.time() - start_time
    print(f"\n总耗时: {elapsed_time:.2f} 秒")
    
    return blocks


def batch_call_contract_functions(contract, function_calls):
    """批量调用合约函数"""
    print("\n" + "=" * 60)
    print("示例 5: 批量调用合约函数")
    print("=" * 60)
    
    start_time = time.time()
    results = {}
    
    for func_name, args in function_calls:
        try:
            func = contract.functions[func_name]
            if args:
                result = func(*args).call()
            else:
                result = func().call()
            results[func_name] = result
            print(f"{func_name}({args}): {result}")
        except Exception as e:
            print(f"❌ 调用 {func_name} 失败: {e}")
            results[func_name] = None
    
    elapsed_time = time.time() - start_time
    print(f"\n总耗时: {elapsed_time:.2f} 秒")
    
    return results


def batch_send_transactions_prepare(account, transactions_data):
    """批量准备交易（不发送）"""
    print("\n" + "=" * 60)
    print("示例 6: 批量准备交易")
    print("=" * 60)
    
    prepared_transactions = []
    nonce = w3.eth.get_transaction_count(account.address)
    
    for tx_data in transactions_data:
        transaction = {
            'to': tx_data['to'],
            'value': tx_data['value'],
            'gas': tx_data.get('gas', 21000),
            'gasPrice': w3.eth.gas_price,
            'nonce': nonce,
            'chainId': w3.eth.chain_id,
        }
        
        # 签名交易
        signed_txn = account.sign_transaction(transaction)
        prepared_transactions.append(signed_txn)
        
        nonce += 1
        print(f"准备交易 {nonce}: {tx_data['to']} - {w3.from_wei(tx_data['value'], 'ether')} ETH")
    
    print(f"\n✅ 已准备 {len(prepared_transactions)} 笔交易")
    print("💡 提示: 批量发送交易需要按顺序发送，确保 Nonce 正确")
    
    return prepared_transactions


def compare_performance():
    """比较串行和并行性能"""
    print("\n" + "=" * 60)
    print("性能比较: 串行 vs 并行")
    print("=" * 60)
    
    # 示例地址列表
    test_addresses = [
        "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
        "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb",
        "0x8ba1f109551bD432803012645Hac136c22C9c8C",
    ] * 3  # 重复 3 次以增加测试量
    
    print(f"测试地址数量: {len(test_addresses)}")
    
    # 串行执行
    print("\n--- 串行执行 ---")
    start_serial = time.time()
    batch_get_balances(test_addresses)
    serial_time = time.time() - start_serial
    
    # 并行执行
    print("\n--- 并行执行 (5 线程) ---")
    start_parallel = time.time()
    batch_get_balances_parallel(test_addresses, max_workers=5)
    parallel_time = time.time() - start_parallel
    
    # 性能提升
    speedup = serial_time / parallel_time if parallel_time > 0 else 0
    print(f"\n性能提升: {speedup:.2f}x")
    print(f"时间节省: {serial_time - parallel_time:.2f} 秒")


def main():
    """主函数"""
    print("\n" + "⚡ 批量操作示例" + "\n")
    
    if not w3.is_connected():
        print("❌ 未连接到网络，请检查网络连接")
        return
    
    # 示例地址列表
    test_addresses = [
        "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
        "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb",
    ]
    
    # 示例 1: 串行批量获取余额
    batch_get_balances(test_addresses)
    
    # 示例 2: 并行批量获取余额
    batch_get_balances_parallel(test_addresses, max_workers=3)
    
    # 示例 3: 性能比较
    compare_performance()
    
    # 示例 4: 批量获取区块
    latest_block = w3.eth.block_number
    if latest_block >= 5:
        block_numbers = list(range(latest_block - 4, latest_block + 1))
        batch_get_blocks(block_numbers)
    
    print("\n" + "=" * 60)
    print("💡 重要提示:")
    print("1. 批量操作可以显著提高效率")
    print("2. 并行操作适合独立的查询操作")
    print("3. 交易操作需要按顺序执行（Nonce）")
    print("4. 注意不要超过 RPC 节点的请求限制")
    print("5. 大量操作建议使用批处理 API（如果支持）")
    print("=" * 60)
    
    print("\n" + "📝 优化建议:")
    print("- 使用线程池并行执行独立操作")
    print("- 批量查询时使用适当的分页")
    print("- 缓存频繁查询的数据")
    print("- 使用 WebSocket 连接减少延迟")
    print("- 考虑使用索引服务（如 The Graph）")


if __name__ == "__main__":
    main()

