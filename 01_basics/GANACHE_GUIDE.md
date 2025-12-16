# Ganache 本地开发指南

## 什么是 Ganache？

**Ganache** 是一个用于本地以太坊开发的工具，它可以：

1. **创建本地区块链网络** - 在你的电脑上运行一个完整的以太坊节点
2. **提供测试账户** - 自动创建多个账户，每个账户都有测试 ETH
3. **快速确认交易** - 交易立即确认，无需等待
4. **免费使用** - 完全免费，不需要真实的 ETH
5. **便于调试** - 可以查看所有交易和区块的详细信息

## 为什么使用 Ganache？

- ✅ **免费测试** - 不需要从水龙头获取测试 ETH
- ✅ **快速开发** - 交易立即确认，提高开发效率
- ✅ **完全控制** - 可以重置网络、挖矿等
- ✅ **隐私安全** - 所有操作都在本地，不会泄露到公共网络

## 安装 Ganache

### 方法 1: 桌面版（推荐初学者）

1. 访问 https://trufflesuite.com/ganache/
2. 下载 Ganache 桌面版
3. 安装并运行
4. 点击 "Quickstart" 创建一个新的工作区

### 方法 2: 命令行版（CLI）

```bash
npm install -g ganache
```

然后运行：
```bash
ganache
```

### 方法 3: 使用 Python 库（最简单）

```bash
pip install ganache
```

## 使用 Ganache

### 桌面版使用步骤

1. **启动 Ganache**
   - 打开 Ganache 应用
   - 点击 "Quickstart" 或 "New Workspace"
   - 设置工作区名称（可选）
   - 点击 "Save Workspace"

2. **查看账户信息**
   - Ganache 会自动创建 10 个测试账户
   - 每个账户有 100 ETH（测试币）
   - 可以看到每个账户的地址和私钥

3. **复制 RPC 地址**
   - 默认地址：`http://127.0.0.1:8545`
   - 端口可能不同，请查看 Ganache 界面

### 命令行版使用步骤

```bash
# 启动 Ganache（默认端口 8545）
ganache

# 或指定端口
ganache --port 8545

# 指定账户数量
ganache --accounts 10

# 指定每个账户的 ETH 数量
ganache --defaultBalanceEther 100
```

## 连接到 Ganache

Ganache 启动后，默认地址是：`http://127.0.0.1:8545`

在你的 Python 代码中：

```python
from web3 import Web3

# 连接到本地 Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if w3.is_connected():
    print("✅ 成功连接到 Ganache")
    print(f"当前区块号: {w3.eth.block_number}")
```

## 获取测试账户

Ganache 会显示所有测试账户的私钥，你可以：

1. **从 Ganache 界面复制**
   - 打开 Ganache
   - 点击账户查看详情
   - 复制私钥

2. **使用代码获取**（如果使用命令行版）
   ```python
   # Ganache 默认第一个账户的私钥
   # 查看 Ganache 启动时的输出
   ```

## 常见问题

### Q: 连接失败怎么办？

A: 检查以下几点：
1. Ganache 是否正在运行
2. 端口号是否正确（默认 8545）
3. 防火墙是否阻止了连接

### Q: 如何重置网络？

A: 在 Ganache 中：
- 点击 "Reset" 按钮
- 或关闭并重新启动 Ganache

### Q: 如何查看交易历史？

A: 在 Ganache 界面中：
- 点击 "Transactions" 标签
- 可以看到所有交易详情

## 下一步

现在你可以：
1. 使用 Ganache 进行本地测试
2. 部署智能合约到本地网络
3. 测试交易和合约交互
4. 调试你的 DApp

祝开发顺利！🚀

