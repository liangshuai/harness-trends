from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import tempfile
import unittest

from harness_trends import vendor_feeds
from harness_trends.vendor_feeds import default_window, in_window, looks_coding, parse_feed, scan

RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel><title>Vendor</title>
<item><title><![CDATA[Sierra completes 3 months of work in 2 days with Codex]]></title>
<link>https://example.com/sierra</link><pubDate>Fri, 04 Dec 2026 17:00:00 GMT</pubDate></item>
<item><title>Honoring human rights defenders</title><link>https://example.com/rights</link>
<pubDate>Thu, 10 Dec 2026 02:00:00 GMT</pubDate></item>
<item><title>Posted before the window</title><link>https://example.com/old</link>
<pubDate>Wed, 03 Dec 2026 23:59:00 GMT</pubDate></item>
<item><title>Undated announcement</title><link>https://example.com/undated</link></item>
</channel></rss>"""

ATOM = """<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><title>Vendor</title>
<entry><title>Copilot Fusion</title><link href="https://example.com/fusion"/>
<published>2026-12-07T16:54:29.000Z</published><updated>2026-12-09T10:00:00Z</updated></entry>
</feed>"""


class VendorFeedTests(unittest.TestCase):
    def test_rss_items_keep_only_dated_ones_inside_the_window(self):
        start, end = date(2026, 12, 4), date(2026, 12, 10)
        items = in_window(parse_feed(RSS), start, end)
        self.assertEqual([i['title'] for i in items],
                         ['Sierra completes 3 months of work in 2 days with Codex',
                          'Honoring human rights defenders'])
        # undated items are never silently treated as in-window
        self.assertNotIn('Undated announcement', [i['title'] for i in items])
        self.assertEqual(items[0]['published'], datetime(2026, 12, 4, 17, tzinfo=timezone.utc))

    def test_atom_namespaces_link_href_and_published_beats_updated(self):
        self.assertEqual(parse_feed(ATOM),
                         [{'title': 'Copilot Fusion', 'link': 'https://example.com/fusion',
                           'published': datetime(2026, 12, 7, 16, 54, 29, tzinfo=timezone.utc)}])

    def test_bytes_input_and_unparsable_date(self):
        items = parse_feed(RSS.encode('utf-8'))
        self.assertEqual(len(items), 4)
        self.assertIsNone(items[3]['published'])
        self.assertIsNone(vendor_feeds._parse_date('not a date'))
        self.assertIsNone(vendor_feeds._parse_date(''))

    def test_window_covers_the_whole_end_day_and_nothing_after(self):
        start, end = date(2026, 12, 4), date(2026, 12, 10)
        def item(title, stamp):
            return {'title': title, 'link': '', 'published': datetime.fromisoformat(stamp)}
        items = [item('late', '2026-12-10T23:59:00+00:00'), item('next', '2026-12-11T00:00:00+00:00'),
                 item('first', '2026-12-04T00:00:00+00:00'), item('before', '2026-12-03T23:59:00+00:00')]
        self.assertEqual([i['title'] for i in in_window(items, start, end)], ['late', 'first'])

    def test_coding_hint_marks_titles_without_deciding(self):
        self.assertTrue(looks_coding('Sierra completes 3 months of work in 2 days with Codex'))
        self.assertTrue(looks_coding('Harness Adapters for All, Now!'))
        self.assertTrue(looks_coding('Qwen4 编程模型开源'))
        self.assertFalse(looks_coding('Honoring human rights defenders'))

    def test_scan_reports_a_failing_feed_and_keeps_going(self):
        start, end = date(2026, 12, 4), date(2026, 12, 10)
        feeds = [('A', 'https://a.example/rss'), ('B', 'https://b.example/rss')]
        def fake_fetch(url):
            if url == feeds[0][1]:
                raise OSError('timed out')
            return RSS
        original = vendor_feeds.FEEDS
        vendor_feeds.FEEDS = feeds
        try:
            results = scan(start, end, fetch=fake_fetch)
        finally:
            vendor_feeds.FEEDS = original
        self.assertTrue(results[0]['status'].startswith('拉取失败'))
        self.assertEqual(results[0]['items'], [])
        self.assertEqual(results[1]['status'], 'ok')
        self.assertEqual(len(results[1]['items']), 2)

    def test_default_window_follows_the_snapshot_then_falls_back_to_beijing_yesterday(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            start, end = default_window(root)
            self.assertEqual((end - start).days, 6)
            beijing_yesterday = (datetime.now(timezone.utc) + timedelta(hours=8)).date() - timedelta(days=1)
            self.assertLessEqual(end, beijing_yesterday)
            (root / 'data').mkdir()
            (root / 'data' / 'latest.json').write_text(
                json.dumps({'window': {'start': '2026-12-04', 'end': '2026-12-10'}}))
            self.assertEqual(default_window(root), (date(2026, 12, 4), date(2026, 12, 10)))


if __name__ == '__main__':
    unittest.main()
