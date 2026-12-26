"""Render a searchable VitePress page from the public snapshot only."""
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/.vitepress/snapshot.json'
PAGE = ROOT / 'docs/dev/current.md'


def ver(row):
    return 'v' + row['version'] if row['version'] else '未标注'


def render(data):
    moment = datetime.fromisoformat(data['updatedAt'].replace('Z', '+00:00'))
    local = moment.astimezone(timezone(timedelta(hours=8)))
    branches = data['branches']
    tags = data['tags']
    default = data['defaultBranch']
    capture = data.get('captureRun')
    if capture and (not capture.isascii() or not capture.isdecimal()):
        raise ValueError('Expected a numeric workflow run ID.')
    origin = ([f"这份数据来自[云端采集记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/runs/{capture})。"
               "计划每 10 分钟检查一次。分支和版本未变时，页面保留上次更新日期。", ''] if capture else [])
    lines = [
        '---', 'editLink: false', '---', '',
        '# 远端分支与版本动态', '',
        f"数据更新于 **{local:%Y-%m-%d %H:%M}**（北京时间）。共 **{len(branches)}** 条远端分支、"
        f"**{len(tags)}** 个版本标签。", '',
        *origin,
        '第一次使用可先看[负责人怎么管项目](./project)。需要核对本地补丁时，查看[历史版本记录](./versions#patches)。', '',
        '## 最近一次变化 {#changes}', '',
        *['- ' + item for item in data['changes']], '',
        '## 远端分支 {#branches}', '',
        f"比较基准为 `{default}`。领先表示该分支独有的提交，落后表示默认分支独有的提交。", '',
        '| 分支与短提交号 | 版本与构建号 | 领先 / 落后 |',
        '| --- | --- | --- |'
    ]
    for row in branches:
        build = ' · ' + row['build'] if row['build'] else ''
        status = '（版本字段不一致）' if row['consistent'] is False else ''
        lines.append(f"| `{row['name']}` · `{row['sha']}` | {ver(row)}{build}{status} | {row['ahead']} / {row['behind']} |")
    lines += [
        '', '版本优先取自版本定义，缺少定义时尝试读取包版本。只有默认占位版本的旧分支标为「未标注」。', '',
        '## 版本标签 {#versions}', '',
        '标签对应的提交与同号开发分支可以不同。附注标签已解析到提交。', '',
        '| 标签 | 提交 | 触屏版本 |', '| --- | --- | --- |'
    ]
    for row in tags:
        lines.append(f"| `{row['name']}` | `{row['sha']}` | {ver(row)} |")
    if not tags:
        lines.append('| 暂无版本标签 | — | — |')
    lines += ['', '## 主要分支对比 {#compare}', '',
              '下表统计 Git 对两侧提交模拟合并时出现文本冲突的文件数。合并后的功能行为仍要经过[离线验证](./validation)。', '']
    for pair in data['comparisons']:
        lines += [f"### {pair['left']} 与 {pair['right']}", '']
        if pair['base']:
            lines.append(f"共同基线 `{pair['base']}`，左侧独有 {pair['a']} 个提交，右侧独有 {pair['b']} 个提交。"
                         f"预检发现 **{pair['conflicts']}** 个文件冲突。")
        else:
            lines.append('两条分支没有共同祖先。')
        lines.append('')
    if not data['comparisons']:
        lines += ['本次没有可配对的主线、功能线或部署线。', '']
    lines += ['[查看历史冲突处理示例](./integration) · [了解文档同步方式](./release#snapshot)', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    content = render(json.loads(SNAPSHOT.read_text(encoding='utf8')))
    if '--check' in sys.argv:
        if not PAGE.exists() or PAGE.read_text(encoding='utf8') != content:
            sys.exit('Snapshot and current.md differ. Run python scripts/render.py.')
    else:
        PAGE.write_text(content, encoding='utf8', newline='\n')
