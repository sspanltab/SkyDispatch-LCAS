# SkyDispatch-LCAS

## 项目名称

SkyDispatch-LCAS 低空物流无人机动态调度与三维避冲突优化系统。

## 项目定位

本项目面向“低空经济场景下的物流无人机调度算法”参赛命题，研究场景设定为校外商圈 / 校园前置仓至高校校园多落点的低空即时配送微网络。当前具体场景围绕北京物资学院及其周边区域展开。

## 当前核心任务

1. 构建校园低空物流配送场景。
2. 设计订单—无人机—配送节点的动态调度逻辑。
3. 建立二维校园配送网络示意模型。
4. 建立三维低空航路与避冲突示意模型。
5. 形成项目计划书 / 专业论文式文本。
6. 解释代码设计、符号设计、图表生成逻辑与算法流程。

## 重要说明

- 本仓库中的节点坐标、订单、无人机数量、飞行高度等均为仿真建模数据或模板数据，不代表真实运营数据。
- 北京物资学院及周边真实地理结构需要以用户提供的高德地图 / 卫星图 / 校园内部图为依据进一步校正。
- “富河大街”名称必须正确标注，不得误写。
- 打码区域不是校园内部，不得作为校内配送节点。
- 2D / 3D 图必须由代码生成，而不是直接画装饰图。

## 目录结构

```text
SkyDispatch-LCAS/
├─ README.md
├─ AGENTS.md
├─ requirements.txt
├─ docs/
│  ├─ project_memory.md
│  ├─ outline.md
│  ├─ writing_rules.md
│  ├─ chapter_1_background.md
│  └─ chapter_structure.md
├─ data/
│  ├─ assumptions.md
│  ├─ nodes_template.csv
│  └─ routes_template.csv
├─ src/
│  ├─ build_2d_map.py
│  ├─ build_3d_route.py
│  ├─ scheduler.py
│  └─ utils.py
├─ figures/
├─ references/
│  └─ source_collection_guide.md
├─ prompts/
│  └─ codex_first_task.md
└─ .agents/
   └─ skills/
      └─ project-plan-writing/
         └─ SKILL.md
```

## 运行方式

安装依赖：

```bash
pip install -r requirements.txt
```

生成二维示意图：

```bash
python src/build_2d_map.py
```

生成三维航路图：

```bash
python src/build_3d_route.py
```

运行调度算法示例：

```bash
python src/scheduler.py
```

## 给 Codex 的使用方式

进入 Codex 后，先让它阅读：

- README.md
- AGENTS.md
- docs/project_memory.md
- docs/writing_rules.md
- prompts/codex_first_task.md

然后再让它分任务执行，不要一开始直接写完整项目计划书。
