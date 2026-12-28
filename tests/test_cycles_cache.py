import os
from pathlib import Path
import sys
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))


class CyclesCacheTest(unittest.TestCase):
    def test_cache_override(self):
        preferences = NS(devices=[], refresh_devices=lambda: None)
        bpy = NS(context=NS(preferences=NS(addons={'cycles': NS(preferences=preferences)})))
        with patch.dict(sys.modules, {'bpy': bpy, 'mathutils': NS(Vector=None)}):
            import light
            for env, expected in [({}, True), ({'DUT_PERSISTENT_DATA':'0'}, False),
                                  ({'DUT_PERSISTENT_DATA':'on'}, True),
                                  ({'DUT_PERSISTENT_DATA':'Off', 'CPU_ONLY':'2'}, False)]:
                scene = NS(render=NS(use_persistent_data=not expected), cycles=NS())
                with self.subTest(env=env), patch.dict(os.environ, env, clear=True):
                    light.engine(scene)
                    self.assertIs(scene.render.use_persistent_data, expected)
            with patch.dict(os.environ, DUT_PERSISTENT_DATA='maybe'), self.assertRaises(ValueError):
                light.engine(scene)


if __name__ == '__main__':
    unittest.main()
