import os
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from render_threads import render_threads


class ThreadCapTest(unittest.TestCase):
    def test_unset_keeps_default(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(render_threads(), 6)
            self.assertEqual(render_threads(3), 3)

    def test_cap_cannot_increase_the_requested_threads(self):
        with patch.dict(os.environ, DUT_BLENDER_THREADS='2'):
            self.assertEqual(render_threads(), 2)
            self.assertEqual(render_threads(1), 1)
        with patch.dict(os.environ, DUT_BLENDER_THREADS='99'):
            self.assertEqual(render_threads(), 6)

    def test_cpu_only_uses_the_lower_limit(self):
        scene = SimpleNamespace(render=SimpleNamespace(), cycles=SimpleNamespace())
        with patch.dict(sys.modules, {'bpy': SimpleNamespace(), 'mathutils': SimpleNamespace(Vector=None)}):
            import light
            with patch.dict(os.environ, CPU_ONLY='5', DUT_BLENDER_THREADS='2'):
                light.engine(scene)
                self.assertEqual(scene.render.threads, 2)
                self.assertEqual(scene.cycles.device, 'CPU')
                self.assertFalse(scene.cycles.denoising_use_gpu)
            with patch.dict(os.environ, CPU_ONLY='0'), self.assertRaises(ValueError):
                light.engine(scene)

    def test_invalid_caps(self):
        for bad in ('0', '-1', '', 'abc'):
            with patch.dict(os.environ, DUT_BLENDER_THREADS=bad), self.assertRaises(ValueError):
                render_threads()


if __name__ == '__main__':
    unittest.main()
