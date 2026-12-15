#!/usr/bin/env python3
"""Read-only checksum test for the two extracted volumes. Python 3.10+.
With no arguments the adjacent source directory is checked. You can pass
one or more extracted archive roots (each must contain SHA256SUMS.txt).
An internally consistent package is not a digital signature.
"""
from pathlib import Path,PurePosixPath
import hashlib,re,sys
def digest(path):
    h=hashlib.sha256()
    with path.open('rb')as f:
        for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
    return h.hexdigest()
def test(path):
    folder=Path(path).resolve(strict=True)
    if not folder.is_dir():raise ValueError('Not a directory: '+str(folder))
    manifest=folder/'SHA256SUMS.txt'
    if not manifest.is_file()or manifest.is_symlink():raise ValueError('A regular SHA256SUMS.txt is required.')
    seen=set()
    for line in manifest.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():continue
        wanted,sep,name=line.partition('  ')
        relative=PurePosixPath(name)
        if not sep or not re.fullmatch('[0-9a-f]{64}',wanted)or not name or name in seen:
            raise ValueError('Invalid entry in SHA256SUMS.txt.')
        if relative.is_absolute()or'..'in relative.parts or '\\'in name or ':'in name:
            raise ValueError('Only ordinary relative filenames are permitted.')
        seen.add(name)
        file=folder.joinpath(*relative.parts)
        if file.is_symlink()or not file.is_file()or not file.resolve().is_relative_to(folder):
            raise ValueError('File missing or not a regular file: '+name)
        if digest(file)!=wanted:
            raise ValueError('Checksum mismatch: '+name)
    if not seen:raise ValueError('Empty checksum file.')
    print('OK:',folder.name,'|',len(seen),'files verified. SHA-256.')
if __name__=='__main__':
    try:
        for path in sys.argv[1:]or[Path(__file__).resolve().parent]:
            test(path)
    except (OSError,ValueError)as exc:
        print('NOT VERIFIED:',exc,file=sys.stderr)
        raise SystemExit(2)

