"""Read and validate a review ZIP without extraction, dependencies, RPC or signing."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def verify(path, expected_sha):
    if sha(Path(path).read_bytes()) != expected_sha:
        raise ValueError('Archive differs from supplied SHA-256')
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if len(names) != len(set(names)):
            raise ValueError('Duplicate ZIP entries')
        for info in z.infolist():
            p = PurePosixPath(info.filename)
            if p.is_absolute() or '..' in p.parts or '\\' in info.filename:
                raise ValueError('Unsafe ZIP path')
            if ((info.external_attr >> 16) & 0o170000) == 0o120000:
                raise ValueError('ZIP symlink')
        manifest = json.loads(z.read('MANIFEST.json'))
        if set(names) != set(manifest) | {'MANIFEST.json'}:
            raise ValueError('Unexpected or missing ZIP member')
        for name, expected in manifest.items():
            if sha(z.read(name)) != expected:
                raise ValueError('File hash mismatch: ' + name)
        report = json.loads(z.read('evidence/verification.json'))
        rows = json.loads(z.read('evidence/source-manifest.json'))
        canonical = json.dumps(rows, sort_keys=True, separators=(',', ':')).encode()
        if sha(canonical) != report['finalSourceManifestSha256']:
            raise ValueError('Source evidence mismatch')
        for row in rows:
            if sha(z.read('source/' + row['path'])) != row['sha256']:
                raise ValueError('Source changed since recorded tests')
        binary = z.read('artifact/rewards_program.so')
        if sha(binary) != report['sbfBuild']['sha256'] or len(binary) != report['sbfBuild']['bytes']:
            raise ValueError('Binary evidence mismatch')
        for name, expected in report['logDigests'].items():
            if sha(z.read('evidence/' + name)) != expected:
                raise ValueError('Log evidence mismatch')
        return {'integrity': 'PASS', 'sourceFiles': len(rows), 'programId': report['programId'],
                'binarySha256': sha(binary), 'independentAudit': False, 'networkUsed': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive')
    parser.add_argument('--sha256', required=True, help='Expected hash received via a trusted channel')
    args = parser.parse_args()
    print(json.dumps(verify(args.archive, args.sha256), indent=2))
