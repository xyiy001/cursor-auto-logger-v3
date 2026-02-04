import argparse
import datetime
import os
import sys

# Windows 控制台 UTF-8 输出
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

LOG_FILENAME = "PROJECT_LOG.md"

def get_log_path():
    # 优先找当前目录
    return os.path.join(os.getcwd(), LOG_FILENAME)

def auto_record(category, summary, content):
    path = get_log_path()
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # 图标映射
    icons = {
        "FEAT": "✨", "FIX": "🐛", "REFACTOR": "♻️", "DOCS": "📚", "PLAN": "📌", "Perf": "⚡"
    }
    icon = icons.get(category.upper(), "🔹")
    
    # 如果内容为空，自动生成一点占位符
    if not content:
        content = f"Update related to {summary}"

    # 1. 确保文件存在
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(f"# 项目日志 (PROJECT_LOG)\n\n## 一、历史更新索引\n| 日期 | 更新内容摘要 |\n|---|---|\n")
            f.write(f"| {today} | {icon} 初始化日志文件 |\n\n## 二、详细记录\n")

    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 2. 插入索引 (插在表格头下方)
    # 寻找表格分隔符 |---|
    separator_index = -1
    for i, line in enumerate(lines):
        if "|---" in line or "| --" in line:
            separator_index = i
            break
            
    new_index_row = f"| {today} | {icon} {summary} |\n"
    
    if separator_index != -1:
        lines.insert(separator_index + 1, new_index_row)
    else:
        # 没找到表格，追加到头部（兜底）
        lines.insert(0, f"| 日期 | 更新内容摘要 |\n|---|---|\n{new_index_row}\n")

    # 3. 追加详情 (插到文件最末尾)
    detail_block = f"\n### {timestamp} {category.upper()} - {summary}\n{content}\n---\n"
    lines.append(detail_block)

    # 4. 写入
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print(f"✅ Auto-Log Success: [{category}] {summary}")

if __name__ == "__main__":
    # 处理参数，支持换行符转义
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["record"])
    parser.add_argument("--cat", default="UPDATE")
    parser.add_argument("--summary", required=True)
    parser.add_argument("--content", required=True)
    
    args = parser.parse_args()
    
    # 还原换行符
    clean_content = args.content.replace("\\n", "\n")

    if args.command == "record":
        auto_record(args.cat, args.summary, clean_content)
