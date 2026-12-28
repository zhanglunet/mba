import io
import sys
import unittest
import urllib.error
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts' / 'watch-tools'))
import classify_candidates as mod

PROVIDER = ('openai', 'secret-key', 'https://example.com', 'model')


class RateLimitReasonTest(unittest.TestCase):
    def call(self, body):
        def refuse(*args, **kwargs):
            raise urllib.error.HTTPError('https://example.com', 429, 'Too Many Requests', {}, io.BytesIO(body))
        err = io.StringIO()
        with mock.patch.object(mod.urllib.request, 'urlopen', side_effect=refuse), \
                mock.patch.object(mod.time, 'sleep'), redirect_stderr(err), \
                self.assertRaises(urllib.error.HTTPError):
            mod.call_llm([], PROVIDER)
        return err.getvalue()

    def test_provider_reason_is_logged(self):
        log = self.call(b'{"error":{"code":"1308","message":"usage limit reached"}}')
        self.assertIn('1308', log)
        self.assertIn('usage limit reached', log)
        self.assertNotIn('secret-key', log)

    def test_long_multiline_reason_stays_on_one_short_line(self):
        log = self.call(b'x\n::warning::' + b'y' * 5000)
        self.assertTrue(all(len(line) < 500 for line in log.splitlines()))
        self.assertFalse(any(line.startswith('::') for line in log.splitlines()))


if __name__ == '__main__':
    unittest.main()
