#!/usr/bin/env python3
"""Check an exported .glb for UVs collapsed to a point or line and for images embedded in it.

  python glb_check.py [--flat MATERIAL]... [--images] MODEL.glb ...

FAILs: a primitive whose triangles of TEXCOORD_0 area at most 1e-8 hold more than 1e-5 of its 3D
surface (below that, their count is only printed), and each embedded image unless --images says the
glb carries its textures. --flat MATERIAL: collapsed on purpose (flat colour from one texel).
Untextured materials are not skipped by themselves: exported glbs may carry no textures because the
engine assigns them, so such a skip would miss a bad unwrap or pack.

Exit codes: 0 passed, 1 any FAIL, 2 refused (not a .glb, or an encoding this does not read).
"""
import argparse
import base64
import json
import math
import struct
import sys

UV_ZERO = 1e-8
SURFACE_SHARE = 1e-5
COMPRESSED = {'KHR_draco_mesh_compression', 'EXT_meshopt_compression', 'KHR_meshopt_compression'}
INDICES, FLOAT = {5121: 'B', 5123: 'H', 5125: 'I'}, {5126: 'f'}


class Unreadable(Exception):
    """Why the file cannot be checked."""


def load(path):
    """(the JSON chunk, the binary chunk) of the .glb at `path`."""
    with open(path, 'rb') as f:
        data = f.read()
    if data[:4] != b'glTF' or data[16:20] != b'JSON':
        raise Unreadable('not a binary glTF (.glb)')
    if len(data) < struct.unpack_from('<I', data, 8)[0]:
        raise Unreadable('the file is truncated')
    size = struct.unpack_from('<I', data, 12)[0]
    gltf = json.loads(data[20:20 + size])
    packed = COMPRESSED.intersection(gltf.get('extensionsUsed', []))
    if packed:
        raise Unreadable('compressed (%s): export it uncompressed' % ', '.join(sorted(packed)))
    return gltf, data[28 + size:]


def read(gltf, blob, index, width, types):
    """The accessor's values, one tuple each."""
    acc = gltf['accessors'][index]
    view = gltf['bufferViews'][acc['bufferView']] if 'bufferView' in acc else None
    if (not view or 'sparse' in acc or acc['componentType'] not in types
            or view['buffer'] or 'uri' in gltf['buffers'][0]):   # only the glb's own BIN chunk
        raise Unreadable('accessor %d is sparse, outside the file or of an unread type' % index)
    fmt = '<%d%s' % (width, types[acc['componentType']])
    stride = view.get('byteStride', struct.calcsize(fmt))
    start = view.get('byteOffset', 0) + acc.get('byteOffset', 0)
    return [struct.unpack_from(fmt, blob, start + i * stride) for i in range(acc['count'])]


def area(a, b, c):
    u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
    return 0.5 * math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def collapsed(gltf, blob, prim):
    """(collapsed triangles, all triangles, the collapsed ones' share of the 3D surface)."""
    pos = read(gltf, blob, prim['attributes']['POSITION'], 3, FLOAT)
    uv = [(u, v, 0) for u, v in read(gltf, blob, prim['attributes']['TEXCOORD_0'], 2, FLOAT)]
    order = ([i for i, in read(gltf, blob, prim['indices'], 1, INDICES)]
             if 'indices' in prim else range(len(pos)))
    count, surface, lost = 0, 0.0, 0.0
    for k in range(0, len(order), 3):
        a, b, c = order[k:k + 3]
        size = area(pos[a], pos[b], pos[c])
        surface += size
        if not area(uv[a], uv[b], uv[c]) > UV_ZERO:   # NaN is collapsed too
            count, lost = count + 1, lost + size
    return count, len(order) // 3, lost / surface if surface else None


def check(path, flat, images_meant):
    """Print what is wrong with one file; 1 when something FAILs, else 0."""
    gltf, blob = load(path)
    failed = False
    for i, image in enumerate(gltf.get('images', [])):
        if 'bufferView' in image:
            size = gltf['bufferViews'][image['bufferView']]['byteLength']
        elif image.get('uri', '').startswith('data:'):
            size = len(base64.b64decode(image['uri'].split(',', 1)[1]))
        else:
            continue
        failed = failed or not images_meant
        print('%s %s: embedded image %s, %d bytes'
              % ('INFO' if images_meant else 'FAIL', path, image.get('name', '#%d' % i), size))
    for i, mesh in enumerate(gltf.get('meshes', [])):
        for prim in mesh['primitives']:
            mode = prim.get('mode', 4)
            material = (gltf['materials'][prim['material']].get('name', '#%d' % prim['material'])
                        if 'material' in prim else '(none)')
            if mode < 4 or material in flat:   # points and lines have no area
                continue
            if mode != 4:
                raise Unreadable('a triangle strip or fan')
            where = '%s: %s/%s' % (path, mesh.get('name', '#%d' % i), material)
            if 'TEXCOORD_0' not in prim['attributes']:
                print('INFO %s: no UVs' % where)
                continue
            count, total, share = collapsed(gltf, blob, prim)
            if not count or share is None:
                continue
            text = '%s: %d of %d triangles collapsed' % (where, count, total)
            if share > SURFACE_SHARE:
                failed = True
                print('FAIL %s, %.3g of the surface' % (text, share))
            else:
                print('INFO %s' % text)
    if not failed:
        print('PASS %s' % path)
    return int(failed)


def main(argv=None):
    ap = argparse.ArgumentParser(prog='glb_check.py', description=__doc__.split('\n\n')[0])
    ap.add_argument('files', nargs='+', metavar='MODEL.glb')
    ap.add_argument('--flat', action='append', default=[], metavar='MATERIAL',
                    help='a material whose UVs are collapsed on purpose')
    ap.add_argument('--images', action='store_true', help='the glb is meant to carry its images')
    args = ap.parse_args(argv)
    worst = 0
    for path in args.files:
        try:
            worst = max(worst, check(path, args.flat, args.images))
        except (Unreadable, OSError, ValueError, LookupError, TypeError, AttributeError, struct.error) as e:
            print('REFUSED: %s: %s' % (path, e), file=sys.stderr)
            worst = 2
    return worst


if __name__ == '__main__':
    sys.exit(main())
