import json
from pathlib import Path
import tempfile
import unittest

from harness_trends.collect import Client, redact_secrets


class RedactionTests(unittest.TestCase):
    def test_credential_shaped_tokens_are_blanked_with_a_readable_prefix(self):
        text = 'key = "zpka_' + 'a1B2' * 8 + '" token sk-ant-' + 'x9' * 14 + ' and ghp_' + 'q' * 36
        out = redact_secrets(text)
        self.assertEqual(out, 'key = "[REDACTED zpka]" token [REDACTED sk] and [REDACTED gh]')
        self.assertNotIn('a1B2a1B2', out)

    def test_ordinary_text_and_non_strings_pass_through(self):
        for text in ('sk-learn tutorial', 'module_scss-module__31gGDq', 'hf_small_model', '', None, 7):
            self.assertEqual(redact_secrets(text), text)

    def test_scrub_rewrites_an_older_cache_file_in_place(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            client = Client(root, root / 'raw')
            secret = 'zpka_' + 'k' * 30
            envelope = {'url': 'https://example.com/page', 'fetched_unix': 1.0, 'status': 200,
                        'body': 'token ' + secret, 'has_next': False, 'last_page': None}
            (client.cache / 'abc.json').write_text(json.dumps(envelope))
            cleaned = client._scrub('abc', envelope)
            self.assertEqual(cleaned['body'], 'token [REDACTED zpka]')
            self.assertNotIn(secret, (client.cache / 'abc.json').read_text())
            clean = {'url': 'https://example.com/other', 'fetched_unix': 1.0, 'status': 200,
                     'body': 'no secrets here', 'has_next': False, 'last_page': None}
            self.assertIs(client._scrub('zzz', clean), clean)


if __name__ == '__main__':
    unittest.main()
