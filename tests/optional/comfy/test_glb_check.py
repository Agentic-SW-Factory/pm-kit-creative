"""optional/comfy/glb_check.py on small .glb files packed here.

usage: python -m unittest tests.optional.comfy.test_glb_check -v
"""
import contextlib
import io
import json
import os
import struct
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'optional', 'comfy'))
import glb_check as G  # noqa: E402

CORNERS = ((0, 0, 0), (1, 0, 0), (0, 1, 0))
GOOD = (CORNERS, ((0, 0), (1, 0), (0, 1)))
POINT = (CORNERS, ((0.5, 0.5),) * 3)
TINY = (CORNERS, ((0.5, 0.5), (0.5 + 5e-7, 0.5), (0.5, 0.5 + 5e-7)))     # UV area about 1e-13
SLIVER = (((0, 0, 0), (1e-3, 0, 0), (0, 1e-3, 0)), POINT[1])             # 1e-6 of CORNERS' surface
NO_SURFACE = (((0, 0, 0),) * 3, POINT[1])
NAN = (CORNERS, ((float('nan'),) * 2,) * 3)


class GlbCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = os.path.join(tmp.name, 'model.glb')

    def glb(self, *tris, indexed=True, image=b'', extensions=(), edit=None):
        """Write one mesh of material `paint`; each of `tris` is (3 positions, 3 UVs)."""
        n = 3 * len(tris)
        parts = [(b''.join(struct.pack('<3f', *p) for t in tris for p in t[0]), 'VEC3', 5126),
                 (b''.join(struct.pack('<2f', *p) for t in tris for p in t[1]), 'VEC2', 5126),
                 (struct.pack('<%dH' % n, *range(n)) + b'\0' * (2 * n % 4), 'SCALAR', 5123)]
        blob, views, accessors = b'', [], []
        for data, kind, component in parts:
            accessors.append({'bufferView': len(views), 'type': kind, 'componentType': component, 'count': n})
            views.append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(data)})
            blob += data
        prim = {'attributes': {'POSITION': 0, 'TEXCOORD_0': 1}, 'material': 0}
        if indexed:
            prim['indices'] = 2
        gltf = {'buffers': [{}], 'bufferViews': views, 'accessors': accessors, 'materials': [{'name': 'paint'}],
                'meshes': [{'name': 'box', 'primitives': [prim]}], 'extensionsUsed': list(extensions)}
        if image:
            gltf['images'] = [{'name': 'skin', 'bufferView': len(views)}]
            views.append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(image)})
            blob += image
        if edit:
            gltf = edit(gltf) or gltf
        text = json.dumps(gltf).encode()
        text += b' ' * (-len(text) % 4)
        blob += b'\0' * (-len(blob) % 4)
        with open(self.path, 'wb') as f:
            f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(text) + len(blob)))
            f.write(struct.pack('<I4s', len(text), b'JSON') + text)
            f.write(struct.pack('<I4s', len(blob), b'BIN\0') + blob)

    def run_check(self, *flags):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = G.main(list(flags) + [self.path])
        return code, out.getvalue() + err.getvalue()

    def test_collapsed_uvs_fail_by_their_share_of_the_surface(self):
        for name, tris, code, count in (('point', (GOOD, POINT), 1, '1 of 2'),
                                        ('tiny island', (TINY,), 1, '1 of 1'),
                                        ('sliver', (GOOD, SLIVER), 0, '1 of 2'),
                                        ('nan', (NAN,), 1, '1 of 1'),
                                        ('good', (GOOD,), 0, None), ('no surface', (NO_SURFACE,), 0, None)):
            with self.subTest(name):
                self.glb(*tris)
                got, text = self.run_check()
                self.assertEqual(got, code, text)
                if count:
                    self.assertIn('box/paint: %s triangles collapsed' % count, text)
        self.glb(GOOD, POINT, indexed=False)
        self.assertEqual(self.run_check()[0], 1)
        self.assertEqual(self.run_check('--flat', 'paint')[0], 0)

    def test_an_embedded_image_fails_unless_meant_and_is_printed(self):
        self.glb(GOOD, image=b'x' * 40)
        for flags, code in (((), 1), (('--images',), 0)):
            got, text = self.run_check(*flags)
            self.assertEqual(got, code, text)
            self.assertIn('embedded image skin, 40 bytes', text)

    def test_a_file_it_cannot_read_is_refused(self):
        def other_buffer(gltf):
            gltf['buffers'].append({})
            gltf['bufferViews'][0]['buffer'] = 1

        for name, kwargs in (('draco', {'extensions': ['KHR_draco_mesh_compression']}),
                             ('meshopt', {'extensions': ['KHR_meshopt_compression']}),
                             ('second buffer', {'edit': other_buffer}),
                             ('a list at the top', {'edit': lambda gltf: [gltf]}),
                             ('an image that is a string', {'edit': lambda gltf: dict(gltf, images=['skin'])})):
            with self.subTest(name):
                self.glb(GOOD, **kwargs)
                got, text = self.run_check()
                self.assertEqual(got, 2, text)
                self.assertIn('REFUSED:', text)


if __name__ == '__main__':
    unittest.main()
