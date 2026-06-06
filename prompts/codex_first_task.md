# 给 Codex 的第一条任务

请先阅读当前仓库中的以下文件：

- README.md
- AGENTS.md
- docs/project_memory.md
- docs/writing_rules.md
- docs/outline.md

不要急着写完整项目计划书。

你的第一项任务是整理项目工程结构并检查项目是否完整：

1. 检查当前目录结构是否适合承载“SkyDispatch-LCAS 低空物流无人机动态调度与三维避冲突优化系统”项目。
2. 检查 docs/、data/、src/、figures/、references/、prompts/ 是否完整。
3. 检查 `data/nodes_template.csv` 和 `data/routes_template.csv` 是否能被 `src/build_2d_map.py` 与 `src/build_3d_route.py` 正常读取。
4. 尝试运行：
   - `python src/build_2d_map.py`
   - `python src/build_3d_route.py`
   - `python src/scheduler.py`
5. 如果运行失败，请修复代码。
6. 如果运行成功，请在 README.md 中补充实际运行结果说明。
7. 请不要编造真实地理坐标。
8. 请不要把仿真数据写成真实数据。
9. 所有不确定内容必须标注“可能 / 待确认”。

完成后，请输出：

1. 修改了哪些文件。
2. 运行了哪些命令。
3. 生成了哪些图片。
4. 下一步建议。
