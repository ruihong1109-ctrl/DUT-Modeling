import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from takes import readlog


class ReadlogTest(unittest.TestCase):
    def test_log_records(self):
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / 'objects.jsonl'
            for ending in ['\n', '\r\n', '\r']:
                for suffix in ['', ending]:
                    log.write_bytes(('{"name":"湖"}' + ending + '{"id":1}' + suffix).encode())
                    self.assertEqual(readlog(log), [{'name':'湖'}, {'id':1}])
            log.write_bytes(b'')
            self.assertEqual(readlog(log), [])
            log.write_bytes(b'{}\n\n{}')
            with self.assertRaises(json.JSONDecodeError):
                readlog(log)


if __name__ == '__main__':
    unittest.main()
