# AI Listing Disclosure Badge Maker

## 解决的痛点
Marketplaces and real-estate teams need a simple, auditable way to disclose AI-generated or AI-edited listing media.

## 为什么现在值得做
HN discussed NYC requiring landlords/realtors to disclose AI in listings; disclosure tooling is timely beyond real estate.

## 安装与运行
无需第三方依赖，Python 3.9+ 即可运行。

```bash
python -m src.main --help
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging'
```

## 示例
```bash
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging'
```

命令会输出简洁报告，可用于本地自动化或 CI。

## 自检
```bash
python tests/test_main.py
```

## 路线图
- 增加更丰富的输入模板。
- 增加适合 CI 的 JSON / SARIF 等导出。
- 基于社区反馈补充真实案例。

## 许可证
MIT
