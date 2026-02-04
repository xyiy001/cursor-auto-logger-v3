---
name: project-maintainer
description: "V3.1 Automated Log Keeper"
version: 3.1
---

# 📒 SYSTEM AUTO-PILOT: PROJECT MAINTAINER
> **ROOT PATH**: `<YOUR_SKILL_PATH>`
> **ENGINE**: Python 3 (Local)

## 🧠 AUTOMATIC WORKFLOW
当用户说“完成”、“记下来”、“下一步”或检测到任务完成时：

**STEP 1: CLASSIFY (分类)**
- **FEAT**: 新功能
- **FIX**: 修复 Bug
- **REFACTOR**: 重构
- **PLAN**: 计划

**STEP 2: EXECUTE (记录)**
- **必须**使用 Python 脚本写入，严禁手动编辑 Markdown 文件。
- **Command**: `python "<YOUR_SKILL_PATH>/scripts/log_manager.py" record --cat <TYPE> --summary "<SUMMARY>" --content "<CONTENT>"`

**STEP 3: FEEDBACK (反馈)**
- 告诉用户：“✅ 已归档至 PROJECT_LOG.md”。
