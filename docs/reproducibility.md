# 复现说明

本项目同时保留官方附件、论文结果、历史脚本和核心 Python 模块。由于参赛阶段脚本以快速求解为目标，部分路径和中间表仍保留当时的工作习惯，因此复现分为两层：核心模型复现和完整论文链路复现。

## 环境

建议使用 Python 3.10 或更高版本。

安装依赖：

```bash
python3 -m pip install -r requirements.txt
```

依赖主要用于：

- `pandas`、`openpyxl`、`xlsxwriter`：Excel 数据读写。
- `matplotlib`、`seaborn`：图表绘制。
- `scipy`、`scikit-learn`：统计检验、回归和优化相关计算。
- `pytest`：可选测试工具。

## 核心模型运行

品类级模拟退火模型位于 `src/fresh_supply_chain/category_pricing.py`。

运行：

```bash
PYTHONPATH=src python3 -m fresh_supply_chain.category_pricing --seed 2023 --iterations 200
```

输出字段：

- `category`：蔬菜品类。
- `price`：模型建议售价。
- `predicted_quantity`：由价格-销量函数得到的预测销量。
- `profit`：对应利润。

运行标准库测试：

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

如已安装 `pytest`，也可以运行：

```bash
PYTHONPATH=src python3 -m pytest
```

## 历史脚本

历史脚本位于 `scripts/legacy/`，按问题归档：

```text
scripts/legacy/question1/   # 数据聚合、按日/月/周提取、相关性准备
scripts/legacy/question2/   # 成本计算、回归、Pearson/Spearman、模拟退火
scripts/legacy/question3/   # 可售单品筛选、单品优化、模拟退火
```

注意事项：

- 部分脚本仍包含 `C:\Users\28645\Desktop\...` 或 `D:\python国赛C题\...` 等历史绝对路径。
- 部分脚本依赖 `data/processed/` 中的中间结果表，或依赖参赛时临时生成的工作簿。
- 直接运行历史脚本前，需要先把输入输出路径改为当前项目路径。

## 数据目录

```text
Problem_C/          # 官方题目与原始附件
data/processed/     # 已归档的中间表和结果表
figures/            # 论文图表
reports/            # 论文 PDF 和 DOCX
```

完整重跑建议顺序：

1. 从 `Problem_C/附件1.xlsx` 到 `附件4.xlsx` 读取官方数据。
2. 先复现单品编码映射、销售记录清洗和低频单品筛选。
3. 运行问题一相关脚本，生成按日、按月、按周和季节聚合表。
4. 运行问题二相关脚本，完成成本计算、回归拟合、ARIMA 成本预测和品类模拟退火。
5. 运行问题三相关脚本，完成可售单品筛选和单品级模拟退火。
6. 与 `reports/`、`figures/`、`data/processed/` 中归档结果对照。

## 复现边界

本仓库保留了论文主要结果和支撑材料，但不是一个完全自动化的数据流水线工程。当前可直接稳定运行的是 `src/fresh_supply_chain/` 下整理后的核心模型与测试；历史脚本用于保存参赛求解过程和中间计算逻辑。
