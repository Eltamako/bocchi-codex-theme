"""Build identical ZIP bytes from the verified release tree and Windows runtime."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import zlib


VERSION = '2.17.0'
PREFIX = 'Bocchi-Codex-Theme/'
WALLPAPERS = ['night-stage', 'color-portraits', 'backstage', 'floating-bocchi',
              'winter-night', 'headphone-evening']
SOURCE_EXTRAS = ('.github/workflows/tests.yml', 'tools/test-renderer.mjs')


def read(root, name, expected=None):
    relative = PurePosixPath(name)
    assert not relative.is_absolute() and relative.parts and '..' not in relative.parts
    assert '\\' not in name and ':' not in name
    data = (root / name).read_bytes()
    assert expected is None or sha256(data).hexdigest() == expected.lower(), name
    return data


def pack(output, entries):
    with ZipFile(output, 'x') as archive:
        for name, data in sorted(entries.items()):
            info = ZipInfo(PREFIX + name, (2026, 12, 3, 0, 0, 0))
            info.create_system = 0
            info.external_attr = 32
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(output) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == {PREFIX + name for name in entries}
        for name, data in entries.items():
            assert archive.read(PREFIX + name) == data, name
    return f'{sha256(output.read_bytes()).hexdigest()}  {output.name}'


def build(source, node, output):
    assert zlib.ZLIB_RUNTIME_VERSION == '1.3.1', zlib.ZLIB_RUNTIME_VERSION
    checksum_file = read(source, 'CHECKSUMS.sha256')
    expected = dict(row.split('  ', 1)[::-1] for row in checksum_file.decode('utf-8-sig').splitlines())
    assert len(expected) == 126 == len(checksum_file.splitlines())
    assert len({name.casefold() for name in expected}) == len(expected)
    assert not any(
        name.startswith(('.github/', 'macos/', '.local/', 'dist/')) or
        'tea-time' in name or name.endswith(('.command', '/macos-app.mjs', '/macos-identity.mjs', '/node-darwin-arm64'))
        for name in expected
    )
    runtime_files = {name: read(source, name, checksum) for name, checksum in expected.items()}
    runtime_files['CHECKSUMS.sha256'] = checksum_file
    release = json.loads(runtime_files['release.json'].decode('utf-8-sig'))
    assert (release['releaseVersion'], release['themeVersion'], release['launcherVersion']) == (VERSION, VERSION, '1.3.2')
    assert (release['appVersion'], release['packageVersion']) == ('26.1123.101703', '26.1123.13983.0')
    catalog = json.loads(runtime_files['theme/wallpapers.json'].decode('utf-8-sig'))
    assert [item['id'] for item in catalog['wallpapers']] == WALLPAPERS
    binary = node.read_bytes()
    assert sha256(binary).hexdigest() == release['nodeSha256'].lower()
    assert 'engine/node.exe' not in runtime_files
    source_files = {**runtime_files, **{name: read(source, name) for name in SOURCE_EXTRAS}}
    source_files['CHECKSUMS-source.sha256'] = ''.join(
        f'{sha256(data).hexdigest()}  {name}\n' for name, data in sorted(source_files.items())
    ).encode('utf-8')
    output.mkdir(parents=True, exist_ok=False)
    stem = f'Bocchi-Codex-Theme-{VERSION}'
    sums = [
        pack(output / f'{stem}-windows-x64.zip', {**runtime_files, 'engine/node.exe': binary}),
        pack(output / f'{stem}-source.zip', source_files),
    ]
    (output / 'SHA256SUMS.txt').write_bytes(('\n'.join(sums) + '\n').encode('ascii'))
    print('\n'.join(sums))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('node', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    build(args.source, args.node, args.output)

