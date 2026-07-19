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
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging' --risk medium --format csv
python -m src.main --batch-jsonl examples/input.txt --format jsonl
```

## 示例
```bash
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging' --risk medium
```

命令会输出简洁报告，可用于本地自动化或 CI。
面向批量运营时，可用 `--batch-jsonl` 按行读取 listing，并用 `--format csv|jsonl` 导出审核队列。
当 AI 辅助 listing 的风险为 medium/high，或未声明具体编辑内容时，会标记 `requires_review`。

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
