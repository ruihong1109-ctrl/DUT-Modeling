"""Check the archive wire format without starting Blender. Requires NumPy."""
import importlib.util
import json
import numpy as np
from pathlib import Path
import struct
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


def load_capture():
    path = Path(__file__).resolve().parents[1] / 'src' / 'capture_stream.py'
    spec = importlib.util.spec_from_file_location('capture_stream', path)
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, {'bpy': SimpleNamespace(),
                                  'mathutils': SimpleNamespace(Vector=None, Matrix=None)}):
        spec.loader.exec_module(module)
    return module


class Fields:
    def __init__(self, n, **values):
        self.n, self.values = n, values

    def __len__(self):
        return self.n

    def foreach_get(self, name, array):
        array[:] = self.values[name]


class CaptureTest(unittest.TestCase):
    def test_mesh_bytes_and_linked_instances(self):
        capture = load_capture()
        mesh = SimpleNamespace(
            name='test', as_pointer=lambda: 42, get={}.get,
            vertices=Fields(3, co=[0,0,0, 1,0,0, 0,1,0],
                            normal=[0,0,1, -1,0,0, 0,1,0]),
            polygons=Fields(2, material_index=[0,1], use_smooth=[False,True]),
            loop_triangles=Fields(2, vertices=[0,1,2, 2,1,0], polygon_index=[1,0]))
        red = SimpleNamespace(name='red', diffuse_color=(1,0,0,1))
        obj = SimpleNamespace(data=mesh, material_slots=[
            SimpleNamespace(material=red), SimpleNamespace(material=None)])
        with tempfile.TemporaryDirectory() as folder:
            archive = capture.Archive(folder)
            with archive.bin, archive.index, archive.refs:
                self.assertEqual(archive.mesh(obj), 0)
                self.assertEqual(archive.mesh(obj), 0)
            expected = (struct.pack('<3fI', 0,0,0,511<<20)
                        + struct.pack('<3fI', 1,0,0,513)
                        + struct.pack('<3fI', 0,1,0,511<<10)
                        + struct.pack('<8I', 0,1,2,0x1aaaaaa, 2,1,0,0xff))
            self.assertEqual((Path(folder)/'geometry.bin').read_bytes(), expected)
            entry = json.loads((Path(folder)/'meshes.jsonl').read_text())
            self.assertEqual((entry['vertices'], entry['triangles'], entry['offset']), (3,2,0))
            np.testing.assert_array_equal(entry['hi'], [1,1,0])


if __name__ == '__main__':
    unittest.main()
