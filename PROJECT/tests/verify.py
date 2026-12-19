#!/usr/bin/env python3
"""Verify guidance + original ZIPs, optionally extract verified members. Standard library only."""
import argparse, csv, hashlib, pathlib, re, stat, unicodedata, zipfile, shutil
def digest(p):
    with p.open('rb') as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
        return h.hexdigest()
def manifest(path):
    rows={}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.strip(): continue
        m=re.fullmatch(r'([a-f0-9]{64})  (.+)',line)
        if not m: raise ValueError('Malformed manifest: '+line)
        if m[2] in rows: raise ValueError('Duplicate manifest path: '+m[2])
        rows[m[2]]=m[1]
    return rows
def safe(name):
    p=pathlib.PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name or re.match(r'^[A-Za-z]:',name) or not p.parts or '\x00' in name:
        raise ValueError('Unsafe path '+name)
    return p
def run():
    p=argparse.ArgumentParser()
    p.add_argument('--package',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent.parent)
    p.add_argument('--inputs',type=pathlib.Path,required=True)
    p.add_argument('--extract',type=pathlib.Path)
    a=p.parse_args()
    pkg=a.package.resolve()
    pm=manifest(pkg/'PACKAGE_SHA256.txt')
    actual={x.relative_to(pkg).as_posix() for x in pkg.rglob('*') if x.is_file() and x.relative_to(pkg).as_posix()!='PACKAGE_SHA256.txt'}
    if actual!=set(pm): raise ValueError(f'Guidance manifest member differences: missing={set(pm)-actual}, extras={actual-set(pm)}')
    for name,h in pm.items():
        f=pkg/safe(name)
        if f.is_symlink() or not f.is_file() or digest(f)!=h: raise ValueError('Package mismatch '+name)
    expected=manifest(pkg/'INPUT_SHA256.txt')
    with (pkg/'AUDIT/ALL_FILES_SHA256_AND_TRIAGE.csv').open(encoding='utf-8-sig',newline='') as f:
        ledger=list(csv.DictReader(f))
    with (pkg/'AUDIT/ARCHIVE_INVENTORY.csv').open(encoding='utf-8-sig',newline='') as f:
        inventories={r['archive']:r for r in csv.DictReader(f)}
    matched={}
    available=[x for x in a.inputs.glob('*.zip') if x.is_file()]
    hashes={}
    for name,h in expected.items():
        f=a.inputs/name
        if not f.is_file() or digest(f)!=h:
            for candidate in available:
                if candidate not in hashes:hashes[candidate]=digest(candidate)
            options=[q for q,v in hashes.items() if v==h]
            if not options: raise ValueError('Missing exact original ZIP '+name)
            f=options[0]
        matched[name]=f
    if a.extract:
        dest=a.extract.resolve()
        if dest.exists() and any(dest.iterdir()):raise ValueError('Extract target must be empty')
        dest.mkdir(parents=True,exist_ok=True)
    count=0
    for name,f in matched.items():
        bypath={r['member_path']:r for r in ledger if r['archive']==name}
        inv=inventories[name]
        with zipfile.ZipFile(f) as z:
            files=[i for i in z.infolist() if not i.is_dir()]
            if len(files)!=int(inv['file_count']) or sum(i.file_size for i in files)!=int(inv['uncompressed_bytes']):raise ValueError('Unexpected file count or bytes '+name)
            seen=set()
            for i in z.infolist():
                path=safe(i.filename)
                k=unicodedata.normalize('NFC',i.filename.rstrip('/')).casefold()
                if k in seen or stat.S_ISLNK(i.external_attr>>16):raise ValueError('Duplicate or link '+i.filename)
                seen.add(k)
                if i.is_dir():continue
                if i.filename not in bypath:raise ValueError('Unknown member '+i.filename)
                r=bypath[i.filename]
                h=hashlib.sha256()
                with z.open(i) as src:
                    for chunk in iter(lambda:src.read(1024*1024),b''):h.update(chunk)
                if h.hexdigest()!=r['sha256'] or i.file_size!=int(r['bytes']) or format(i.CRC,'08x')!=r['crc32']:raise ValueError('Member mismatch '+i.filename)
                count+=1
            if set(bypath)!=set(i.filename for i in files):raise ValueError('Ledger mismatch '+name)
            if a.extract:
                root=dest/inv['source_id']
                root.mkdir()
                for i in files:
                    target=root/safe(i.filename);target.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(i) as src,target.open('xb') as dst:shutil.copyfileobj(src,dst)
        print('PASS',name,len(bypath))
    print(f'PASS package {len(pm)} files; {len(matched)} original ZIPs; {count} members')
if __name__=='__main__':run()
