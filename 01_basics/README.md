# 01 基础入门模块

这个模块将帮助你了解 Web3.py 的基础知识，包括如何连接到区块链网络、查询区块和账户信息。

## 📚 学习内容

1. **连接到区块链网络** - 学习如何连接到不同的以太坊网络
2. **查询区块信息** - 了解如何获取区块的详细信息
3. **查询账户信息** - 学习如何查看账户余额和交易历史

## 🔑 核心概念

### 什么是 Web3.py？

Web3.py 是一个用于与以太坊区块链交互的 Python 库。它允许你：
- 连接到以太坊节点
- 查询区块链数据
- 发送交易
- 与智能合约交互

### Provider（提供者）

Provider 是 Web3.py 与区块链网络通信的接口。常见的 Provider 类型：
- **HTTPProvider**: 通过 HTTP 连接到节点（如 Infura、Alchemy）
- **WebSocketProvider**: 通过 WebSocket 连接（支持实时订阅）
- **IPCProvider**: 通过本地 IPC 连接（需要本地节点）

### 网络类型

- **主网（Mainnet）**: 真实的以太坊网络，使用真实的 ETH
- **测试网（Testnet）**: 用于测试的网络，如 Sepolia、Goerli
- **本地网络**: 本地运行的节点，如 Ganache、Hardhat

## 🚀 运行示例

```bash
# 运行连接示例
python 01_connect.py

# 运行区块查询示例
python 02_block_info.py

# 运行账户查询示例
python 03_account_info.py
```

## 📝 练习

完成基础模块后，尝试：
1. 连接到不同的测试网络
2. 查询不同区块的信息
3. 查看多个账户的余额

