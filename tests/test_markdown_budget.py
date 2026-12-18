"""reports/latest.md is a one-page brief: it has to stay within MD_CHAR_BUDGET characters."""
import json
from pathlib import Path
import unittest

from harness_trends.markdown_report import MD_CHAR_BUDGET, render_markdown


class MarkdownBudgetTests(unittest.TestCase):
    def test_budget_is_the_agreed_cap(self):
        self.assertEqual(MD_CHAR_BUDGET, 5000)

    def test_current_markdown_issue_stays_within_budget(self):
        latest = Path('data/latest.json')
        if not latest.exists():
            self.skipTest('无当前快照（独立分发的副本内运行）')
        run = json.loads(latest.read_text())
        markdown = render_markdown(run, run.get('configuration'))
        self.assertLessEqual(len(markdown), MD_CHAR_BUDGET,
                             f'latest.md 共 {len(markdown)} 字符，超过上限；精简 features/insight/action/industry_briefing')
        report = Path('reports/latest.md')
        if report.exists():
            self.assertLessEqual(len(report.read_text()), MD_CHAR_BUDGET,
                                 'reports/latest.md 超过上限；重跑 run_report.py 或精简编辑内容')


if __name__ == '__main__':
    unittest.main()
