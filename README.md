# Cursor Project Maintainer (Auto-Logger V3)

基于 Python 的 Cursor 技能：监听代码/任务变更，自动维护 `PROJECT_LOG.md`。

---

## 核心功能

- **监听代码变更** → 在你说「完成」「记下来」「下一步」或任务完成时触发。
- **自动更新 `PROJECT_LOG.md`**：写入索引行 + 详细记录块，支持 FEAT / FIX / REFACTOR / PLAN 等分类。
- **无硬编码路径**：脚本使用 `os.getcwd()`，始终在**当前工作目录**下读写 `PROJECT_LOG.md`，适配任意项目路径。

---

## 配置方法

1. **下载本仓库**，放到本地目录（例如 `.cursor/skills/project-maintainer`）。
2. **复制技能根目录的绝对路径**（例如 `D:/my/cursor/skills/project-maintainer`）。
3. **填入 Cursor 全局规则**：在 Cursor 的全局规则或项目规则中引用本技能，并将技能内出现的 `<YOUR_SKILL_PATH>` 替换为上述路径。
4. **享受全自动日志**：在任意项目目录下，当 AI 执行记录时，会调用 `python "<YOUR_SKILL_PATH>/scripts/log_manager.py" record ...`，在当前项目根目录生成/更新 `PROJECT_LOG.md`。

---

## 依赖

- **Python 3**（仅用标准库：`argparse`、`datetime`、`os`、`sys`），无需 `pip install`。

---

## 命令行示例

在项目根目录下执行：

```bash
python scripts/log_manager.py record --cat FEAT --summary "新增登录模块" --content "完成登录页与鉴权逻辑"
```

会在当前目录生成或追加到 `PROJECT_LOG.md`。
