# 快速开始指南

欢迎使用 Web3.py 学习项目！这个指南将帮助你快速上手。

## 🚀 5 分钟快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行第一个示例

```bash
cd 01_basics
python 01_connect.py
```

你应该看到类似这样的输出：
```
✅ 成功连接到 Sepolia 测试网
当前区块号: 12345678
链 ID: 11155111
```

### 3. 查看账户信息

```bash
python 03_account_info.py
```

## 📚 学习路径

### 第 1 周：基础入门

**目标**: 理解区块链基础概念，学会连接和查询

1. **01_basics/** - 基础模块
   - `01_connect.py` - 连接到区块链网络
   - `02_block_info.py` - 查询区块信息
   - `03_account_info.py` - 查询账户信息

**练习**:
- 连接到不同的测试网络
- 查询不同区块的信息
- 查看多个账户的余额

### 第 2 周：账户管理

**目标**: 掌握账户的创建、导入和签名

2. **02_accounts/** - 账户管理
   - `01_create_account.py` - 创建新账户
   - `02_import_account.py` - 导入账户
   - `03_sign_message.py` - 签名消息

**练习**:
- 创建多个账户并保存
- 从私钥恢复账户
- 验证签名的有效性

### 第 3 周：交易操作

**目标**: 学会发送交易和管理 Gas

3. **03_transactions/** - 交易操作
   - `01_send_eth.py` - 发送 ETH
   - `02_query_tx.py` - 查询交易
   - `03_gas_estimation.py` - Gas 费用估算

**前置要求**:
- 需要测试网络的 ETH（从水龙头获取）

**练习**:
- 发送不同金额的交易
- 查询交易确认状态
- 优化 Gas 费用设置

### 第 4 周：智能合约

**目标**: 学会与智能合约交互

4. **04_smart_contracts/** - 智能合约
   - `01_deploy_contract.py` - 部署合约
   - `02_call_contract.py` - 调用合约
   - `03_contract_events.py` - 监听合约事件

**前置要求**:
- 了解 Solidity 基础（推荐）
- 有测试网络的 ETH

**练习**:
- 部署自己的简单合约
- 调用不同的合约函数
- 监听和过滤合约事件

### 第 5 周：高级功能

**目标**: 掌握高级功能和最佳实践

5. **05_advanced/** - 高级功能
   - `01_event_filters.py` - 事件过滤器
   - `02_batch_operations.py` - 批量操作
   - `03_custom_provider.py` - 自定义 Provider

**练习**:
- 实现复杂的事件过滤逻辑
- 优化批量操作的性能
- 创建自己的 Provider 中间件

## 🔧 配置环境

### 使用环境变量（推荐）

1. 创建 `.env` 文件：
```bash
PRIVATE_KEY=your_private_key_here
```

2. 安装 python-dotenv（已包含在 requirements.txt）：
```bash
pip install python-dotenv
```

3. 代码中会自动加载：
```python
from dotenv import load_dotenv
load_dotenv()
```

### 获取测试网络 ETH

1. **Sepolia 测试网**:
   - 水龙头: https://sepoliafaucet.com/
   - 需要 GitHub 账号或 Twitter 账号

2. **Goerli 测试网**:
   - 水龙头: https://goerlifaucet.com/
   - 需要 Alchemy 账号

## 📖 学习建议

### 对于初学者

1. **按顺序学习**: 每个模块都建立在前一个的基础上
2. **动手实践**: 运行每个示例代码，观察输出
3. **修改参数**: 尝试修改代码中的参数，理解每个参数的作用
4. **阅读注释**: 代码中有详细的中文注释

### 对于有经验的开发者

1. **快速浏览**: 了解每个模块的功能
2. **深入阅读**: 查看代码实现细节
3. **扩展功能**: 基于示例代码开发自己的功能
4. **最佳实践**: 学习代码中的最佳实践

## ❓ 常见问题

### Q: 连接失败怎么办？

A: 检查以下几点：
1. 网络连接是否正常
2. RPC 端点是否可用
3. 是否使用了正确的网络地址

### Q: 如何获取私钥？

A: 
- 测试环境：可以使用 `01_create_account.py` 创建
- 生产环境：使用硬件钱包或专业密钥管理服务

### Q: 交易一直待处理？

A: 
1. 检查 Gas 价格是否设置合理
2. 检查账户余额是否足够
3. 等待网络确认（可能需要几分钟）

### Q: 如何部署智能合约？

A: 
1. 使用 Remix IDE 在线编译和部署（最简单）
2. 使用 Hardhat 或 Truffle 本地开发
3. 使用 py-solc-x 在 Python 中编译

## 🎯 下一步

完成基础学习后，你可以：

1. **开发 DApp**: 使用 Web3.py 开发去中心化应用
2. **自动化交易**: 实现交易机器人
3. **数据分析**: 分析区块链数据
4. **智能合约测试**: 编写合约测试脚本

## 📚 推荐资源

- [Web3.py 官方文档](https://web3py.readthedocs.io/)
- [以太坊官方文档](https://ethereum.org/zh/developers/)
- [Solidity 文档](https://docs.soliditylang.org/)
- [Remix IDE](https://remix.ethereum.org/) - 在线 Solidity 编辑器

## 🤝 获取帮助

- 查看代码注释和 README
- 查阅 Web3.py 官方文档
- 在 GitHub 上提交 Issue

祝学习愉快！🚀

