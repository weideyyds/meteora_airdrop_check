# meteora.ag项目的Met代币空投批量查询工具

这是一个用于批量查询Met代币空投分配数据的Python工具。
官方查询使用网站 https://met.meteora.ag/

## 功能特点

- 从 `address.txt` 文件中批量读取地址
- 调用 Meteora API 查询每个地址的空投分配数据
- 提取并显示 `allocationAmount` 值
- 支持查询结果保存到JSON和CSV文件
- CSV文件只包含地址和空投数量，便于数据分析
- 包含错误处理和请求延迟控制

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

1. 在 `address.txt` 文件中添加要查询的地址，每行一个地址：
   ```
   DNfuF1L62WWyW3pNakVkyGGFzVVhj4Yr52jSmdTyeBHm
   另一个地址示例
   第三个地址示例
   ```

2. 运行脚本：
   ```bash
   python main.py
   ```

## 输出说明

程序会显示：
- 每个地址的注册状态
- 每个地址的分配数量 (allocationAmount)
- 查询结果摘要统计
- 将详细结果保存到 `airdrop_results.json` 文件
- 将简化结果保存到 `airdrop_results.csv` 文件（只包含地址和空投数量）

## API说明

使用的API端点：`https://nft-distribution-api.meteora.ag/breakdown/{address}`

返回数据格式：
```json
{
  "registered": true,
  "allocationAmount": 692.419317,
  "jupStakers": 0,
  "points": {
    "lpStimulus2024": 0,
    "lpStimulus2025": 622.999317,
    "launchpoolsStimulus": 0
  },
  "medals": {
    "welcomeBonus": 69.42,
    "binArrayCreators": 0,
    "longTermLP": 0,
    "dlmmBeta": 0,
    "dcRoleHolders": 0,
    "dbcCreators": 0,
    "launchPadEcosystem": 0,
    "lpArmy": 0,
    "meteorites": 0
  },
  "others": {
    "mercurial": 0,
    "m3m3": 0
  }
}
```

## 注意事项

- 程序会在请求之间添加1秒延迟，避免请求过于频繁
- 支持处理网络错误和API错误
- 结果会自动保存到JSON文件中
