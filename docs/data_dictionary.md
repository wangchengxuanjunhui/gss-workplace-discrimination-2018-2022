# 数据字典：GSS 2018/2022 职场歧视与缺勤、心理健康

> 2026-12-21｜数据文件：`_src/cluster/paper-radar/_cache/2018.dta`（2,348 行×1,146 列）、`2022.dta`（4,149 行×1,297 列）
> 来源：GSS Data Explorer（https://gss.norc.org），公共使用 Stata 文件；本轮直接读取核对。

## 1. 暴露变量（Quality of Working Life 模块）

| 变量 | 2018 Stata 标签 | 2022 codebook 题干（Release 4） | 编码 |
|---|---|---|---|
| `wkracism` | R feels discriminated because of race | "Do you feel in any way discriminated against on your job because of your race or ethnic origin?" | 1=Yes，2=No；D/N/I/S 记缺失 |
| `wksexism` | R feels discriminated because of gender | "Do you feel in any way discriminated against on your job because of your gender?" | 同上 |
| `wkageism` | R feels discriminated because of age | "Do you feel in any way discriminated against on your job because of your age?" | 同上 |

- 2022 codebook（Release 4，2024-11-21）全样本未加权计数：wkracism 1=166、2=2,182；wksexism 1=178、2=2,166；wkageism 1=155、2=1,799（全样本 n=3,544）。
- 限定"在职且 wtssnrps 有效"后：2018 三题有效 n=1,410–1,412（1= 80/95/125）；2022 三题有效 n=1,948–1,954（1= 105/137/155）。

## 2. 结局变量

| 变量 | 标签 | 取值 | 派生 |
|---|---|---|---|
| `misswork` | Miss work for health past 30 days | 0–30 天 | `missed_work_any = misswork > 0`，0–30 外记缺失 |
| `mntlhlth` | Days of poor mental health past 30 days | 0–30 天 | `poor_mh_any = mntlhlth > 0`，0–30 外记缺失 |

## 3. 权重与抽样设计

| 变量 | 用途 |
|---|---|
| `wtssnrps` | 主分析权重（GSS Methodological Report #137：事后分层、无应答调整；2018 与 2022 baseline） |
| `wtssps_as` | 2022 合并样本（AmeriSpeak oversample）敏感性权重（Methodological Report #138） |
| `vstrat` / `vpsu` | 分层与 PSU，Taylor 线性化夹心标准误 |

## 4. 协变量

| 变量 | 处理 |
|---|---|
| `wrkstat` | 1–3（在职/有工作）为在职样本 |
| `age` | 18–89 岁 |
| `sex` | 2=Female → `female=1` |
| `race` + `hispanic` | 非西裔白人（参照）、非西裔黑人、西裔、非西裔其他 |
| `degree` | 0–4 |
| `hrs1` | 1–89 小时/周 |
| `wrkslf` | 1=自雇 → `self_employed=1`（本稿采用 GSS 正确编码；上一稿曾用 2 的反向编码，二分类加截距下 OR/CI 不变） |
| `health` | 4=Poor → `poor_health=1` |
| `depress` | 1=Yes（过去 12 个月抑郁）→ `depressed=1` |

## 5. 样本口径

| 年份 | 在职且权重>0 | 三暴露有效 | 结局有效 | 说明 |
|---|---|---|---|---|
| 2018 | 1,446 | 1,410–1,412 | 1,401–1,409 | baseline |
| 2022 | 2,036 | 1,948–1,954 | 1,888–1,917 | baseline（wtssnrps） |
| 2022 合并 | 2,444 | — | — | 仅敏感性分析（wtssps_as） |

- 缺失处理：暴露/结局保留为缺失；完整病例用于各模型；方差估计用域分析（非域行 score=0）避免 lonely PSU（与 GSS 职场侵害稿一致）。
