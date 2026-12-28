"""Exercise the checkpoint path without a renderer or the capture directory."""
import importlib.util
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch


class ResumeTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)
        path = Path(__file__).resolve().parents[1] / 'src/projector.py'
        spec = importlib.util.spec_from_file_location('projector', path)
        self.job = importlib.util.module_from_spec(spec)
        workbook = SimpleNamespace(OUT=self.out, ROOT=self.out, BODY=4, W=10, H=10,
                                   RATE=1, parts=lambda: [(1,1,2,0,2,'a'), (2,2,3,2,4,'b')])
        mocks = {'workbook': workbook, 'cv2': Mock(), 'numpy': Mock()}
        with patch.dict(sys.modules, mocks):
            spec.loader.exec_module(self.job)
        self.job.stock = Mock(return_value=([], [], []))
        self.job.frames = Mock(return_value=[(i,) for i in range(4)])
        self.job.checksize = Mock(return_value=True)
        self.job.assemble = Mock()
        for slot in (1, 2):
            for ext in ('mp4','json'):
                (self.out/f'part{slot:02d}.{ext}').touch()

    def test_completed(self):
        self.job.produce([])
        self.assertEqual(self.job.checksize.call_count, 2)
        self.job.stock.assert_not_called()
        self.job.frames.assert_not_called()
        self.job.assemble.assert_not_called()

    def test_partial(self):
        (self.out/'part02.json').unlink()
        self.job.produce([])
        self.job.stock.assert_called_once()
        self.job.frames.assert_called_once()
        self.job.assemble.assert_called_once()
        self.assertEqual(self.job.assemble.call_args.args[-1], [(2,), (3,)])

    def test_invalid_checkpoint_still_fails(self):
        self.job.checksize.side_effect = ValueError('bad dimensions')
        with self.assertRaisesRegex(ValueError, 'bad dimensions'):
            self.job.produce([2])
        self.job.stock.assert_not_called()

    def test_sample_never_uses_final_checkpoint(self):
        with patch.object(Path, 'mkdir'):
            self.job.produce([1], sample=[0, 1])
        self.job.assemble.assert_called_once()
        self.job.checksize.assert_not_called()


if __name__ == '__main__':
    unittest.main()
