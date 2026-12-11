"""List what head vendors published on official channels inside the report window.

The AI Coding industry briefing leads with first-party posts (OpenAI, Anthropic, GitHub, Google,
Cursor, JetBrains, Hugging Face...) rather than community chatter. This module is a reading list
only: it fetches each official feed, keeps the items dated inside the window and marks the ones
whose title looks AI-Coding-related. Nothing here enters the report as a number, and the mark is a
keyword hint — the final pick is made by the editor against the briefing's topic gate.

Usage: python3 -m harness_trends.vendor_feeds [--start YYYY-MM-DD] [--end YYYY-MM-DD]
"""
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import argparse
import json
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET

# 官方源（有 RSS/Atom，可直接扫描；顺序即检索优先级，头部 SOTA 厂商在前）
FEEDS = [
    ('OpenAI News', 'https://openai.com/news/rss.xml'),
    ('GitHub Blog', 'https://blog.github.com/feed/'),
    ('Google Developers Blog', 'https://blog.google/technology/developers/rss/'),
    ('Google Blog (all)', 'https://blog.google/rss/'),
    ('Cursor Changelog', 'https://cursor.com/changelog/rss.xml'),
    ('JetBrains Blog', 'https://blog.jetbrains.com/feed/'),
    ('Hugging Face Blog', 'https://huggingface.co/blog/feed.xml'),
    ('Google DeepMind Blog', 'https://deepmind.google/blog/rss.xml'),
    ('VS Code Releases', 'https://code.visualstudio.com/feed.xml'),
]
# 无稳定 RSS 的官方源：只列提醒，需人工打开按窗口核对
PAGES = [
    ('Anthropic News', 'https://www.anthropic.com/news'),
    ('Anthropic Engineering', 'https://www.anthropic.com/engineering'),
    ('Claude Code Changelog', 'https://code.claude.com/docs/en/changelog'),
    ('Codex Changelog', 'https://learn.chatgpt.com/docs/changelog'),
    ('Pi Changelog', 'https://pi.dev/changelog'),
    ('DeepSeek Harness Releases', 'https://github.com/deepseek-ai/deepseek-harness/releases'),
    ('阿里云开发者社区', 'https://developer.aliyun.com/'),
    ('Qoder 官网', 'https://qoder.com/blog'),
    ('Qwen 官方博客', 'https://qwen.ai/blog'),
    ('腾讯云 CodeBuddy', 'https://www.codebuddy.cn/blog'),
    ('Trae 更新日志', 'https://docs.trae.ai/ide/changelog?_lang=zh'),
    ('Kiro Changelog', 'https://kiro.dev/changelog'),
]
# 仅用于给标题打「疑似 AI Coding」标记；取舍由编辑按主题门槛判断
CODING_HINTS = ('codex', 'claude code', 'copilot', 'coding', 'code', 'harness', 'developer', ' ide',
                'cursor', 'antigravity', 'gemini cli', 'swe-bench', 'programming',
                '编程', '编码', '代码', '智能体')


def _local(tag):
    """Namespace-agnostic element name: {ns}item -> item."""
    return tag.rsplit('}', 1)[-1]


def _parse_date(value):
    """RFC 822 (RSS pubDate) or ISO 8601 (Atom); naive stamps are read as UTC. None when unparsable."""
    value = (value or '').strip()
    if not value:
        return None
    try:
        stamp = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        try:
            stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
        except ValueError:
            return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp.astimezone(timezone.utc)


def parse_feed(raw):
    """RSS <item> / Atom <entry> nodes -> [{'title','link','published'}]; an undated item keeps None."""
    if isinstance(raw, str):
        raw = raw.encode('utf-8')
    items = []
    for node in ET.fromstring(raw).iter():
        if _local(node.tag) not in ('item', 'entry'):
            continue
        title = link = published = updated = None
        for child in node:
            name = _local(child.tag)
            if name == 'title':
                title = ' '.join((child.text or '').split())
            elif name == 'link':
                link = (child.get('href') or child.text or '').strip()
            elif name in ('pubDate', 'published') and published is None:
                published = _parse_date(child.text)
            elif name == 'updated' and updated is None:
                updated = _parse_date(child.text)
        items.append({'title': title or '', 'link': link, 'published': published or updated})
    return items


def in_window(items, start, end):
    """Items published in [start 00:00, end+1 day 00:00) UTC — the report window bounds."""
    low = datetime(start.year, start.month, start.day, tzinfo=timezone.utc)
    high = datetime(end.year, end.month, end.day, tzinfo=timezone.utc) + timedelta(days=1)
    return [i for i in items if i['published'] and low <= i['published'] < high]


def looks_coding(title):
    lowered = title.lower()
    return any(hint in lowered for hint in CODING_HINTS)


def fetch(url, timeout=20):
    request = urllib.request.Request(url, headers={'User-Agent': 'harness-trends vendor feed scan'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def default_window(root):
    """The window of the current snapshot; without one, the same default as run_report (Beijing yesterday)."""
    latest = root / 'data' / 'latest.json'
    if latest.exists():
        try:
            window = json.loads(latest.read_text())['window']
            return date.fromisoformat(window['start']), date.fromisoformat(window['end'])
        except (OSError, ValueError, KeyError):
            pass
    end = (datetime.now(timezone.utc) + timedelta(hours=8)).date() - timedelta(days=1)
    return end - timedelta(days=6), end


def scan(start, end, fetch=fetch):
    """Every feed's in-window items; one failing feed never stops the scan."""
    results = []
    for name, url in FEEDS:
        try:
            items = in_window(parse_feed(fetch(url)), start, end)
            status = 'ok'
        except Exception as error:  # network, timeout, malformed XML: report and move on
            items, status = [], f'拉取失败：{str(error)[:80]}'
        results.append({'name': name, 'url': url, 'status': status, 'items': items})
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--start', type=date.fromisoformat, help='窗口起始日，默认取当前快照窗口')
    parser.add_argument('--end', type=date.fromisoformat, help='窗口结束日，默认取当前快照窗口')
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    start, end = default_window(root)
    if args.start and args.end:
        start, end = args.start, args.end
    print(f'头部厂商官方源窗口内发文：{start} — {end}（* 为标题疑似 AI Coding，仅作提示）')
    for result in scan(start, end):
        print(f"* {result['name']}  {result['url']}")
        if result['status'] != 'ok':
            print(f"    {result['status']}")
        for item in sorted(result['items'], key=lambda i: i['published']):
            mark = '*' if looks_coding(item['title']) else ' '
            print(f"  {item['published']:%m-%d} {mark} {item['title'][:100]}  {item['link']}")
        if result['status'] == 'ok' and not result['items']:
            print('    （窗口内无发文）')
    print('需人工核对的官方源（无稳定 RSS）：')
    for name, url in PAGES:
        print(f'  {name}  {url}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
