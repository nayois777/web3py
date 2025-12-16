# Web3.py 学习项目

这是一个从零开始学习 Web3.py 的完整教程项目，适合有 Python 基础但刚接触区块链的开发者。

## 📚 项目结构

```
web3-python/
├── README.md                 # 项目说明文档
├── requirements.txt          # Python 依赖包
├── .gitignore               # Git 忽略文件
│
├── 01_basics/               # 基础入门
│   ├── 01_connect.py        # 连接到区块链网络
│   ├── 02_block_info.py     # 查询区块信息
│   ├── 03_account_info.py   # 查询账户信息
│   └── README.md            # 基础模块说明
│
├── 02_accounts/             # 账户管理
│   ├── 01_create_account.py # 创建新账户
│   ├── 02_import_account.py # 导入账户
│   ├── 03_sign_message.py   # 签名消息
│   └── README.md            # 账户模块说明
│
├── 03_transactions/         # 交易操作
│   ├── 01_send_eth.py       # 发送 ETH
│   ├── 02_query_tx.py       # 查询交易
│   ├── 03_gas_estimation.py # Gas 费用估算
│   └── README.md            # 交易模块说明
│
├── 04_smart_contracts/      # 智能合约
│   ├── 01_deploy_contract.py # 部署合约
│   ├── 02_call_contract.py   # 调用合约
│   ├── 03_contract_events.py # 监听合约事件
│   └── README.md            # 智能合约模块说明
│
└── 05_advanced/             # 高级功能
    ├── 01_event_filters.py  # 事件过滤器
    ├── 02_batch_operations.py # 批量操作
    ├── 03_custom_provider.py # 自定义 Provider
    └── README.md            # 高级功能说明
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境

大部分示例使用公共测试网络（如 Sepolia、Goerli），无需配置即可运行。

对于需要发送交易的示例，你需要：
- 一个以太坊账户（私钥）
- 测试网络的 ETH（可以从水龙头获取）

### 3. 学习路径

按照以下顺序学习：

1. **01_basics/** - 了解如何连接区块链、查询基本信息
2. **02_accounts/** - 学习账户的创建、导入和签名
3. **03_transactions/** - 掌握交易的发送和查询
4. **04_smart_contracts/** - 学习与智能合约交互
5. **05_advanced/** - 探索高级功能和最佳实践

## 📖 学习建议

1. **按顺序学习**：每个模块都建立在前一个模块的基础上
2. **动手实践**：运行每个示例代码，观察输出结果
3. **修改参数**：尝试修改代码中的参数，理解每个参数的作用
4. **阅读文档**：遇到不懂的概念，查阅 Web3.py 官方文档

## 🔗 重要资源

- [Web3.py 官方文档](https://web3py.readthedocs.io/)
- [以太坊官方文档](https://ethereum.org/zh/developers/)
- [Sepolia 测试网水龙头](https://sepoliafaucet.com/)
- [Goerli 测试网水龙头](https://goerlifaucet.com/)

## ⚠️ 注意事项

1. **私钥安全**：永远不要将私钥提交到代码仓库或分享给他人
2. **测试网络**：学习时使用测试网络，不要在主网操作
3. **Gas 费用**：发送交易需要消耗 Gas，确保账户有足够的 ETH
4. **网络延迟**：区块链操作可能需要等待，请耐心等待交易确认

## 🎯 学习目标

完成本教程后，你将能够：

- ✅ 理解区块链和以太坊的基本概念
- ✅ 使用 Web3.py 连接各种区块链网络
- ✅ 创建和管理以太坊账户
- ✅ 发送和查询交易
- ✅ 与智能合约交互
- ✅ 监听和处理区块链事件
- ✅ 使用高级功能优化你的应用

## 📝 许可证

本项目仅用于学习目的。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个学习项目！

