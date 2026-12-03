"""Download one Fandom wiki's official database dump and index it into SQLite.

Usage: python3 -I scripts/fandom-dump/get_dump.py <wiki> <outdir> [--keep]

<wiki> is the wiki's subdomain: forgottenrealms, criticalrole, dragonlance, greyhawk, ravenloft,
planescape, spelljammer, eberron. Writes <outdir>/<wiki>.sqlite. The compressed dump and the XML
are deleted after indexing (--keep to keep them), because the XML is hundreds of megabytes.

The Fandom site blocks automated fetches, but Fandom's S3 bucket of database dumps does not:
    https://s3.amazonaws.com/wikia_xml_dumps/<first letter>/<first two letters>/<wiki>_pages_current.xml.7z
A wiki with no dump returns HTTP 403 or 404 and is reported. A dump stored in S3 DEEP_ARCHIVE or GLACIER (the
Critical Role wiki's is) answers a header check with 200 but refuses the download, so the script checks the
storage class first and stops with a clear message.
Needs curl. Installs py7zr into <outdir>/../tools if it is missing.
"""
import glob
import os
import subprocess
import sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
keep = '--keep' in sys.argv
if len(args) != 2:
    sys.exit(__doc__)
wiki, out = args
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
url = f'https://s3.amazonaws.com/wikia_xml_dumps/{wiki[0]}/{wiki[:2]}/{wiki}_pages_current.xml.7z'
archive = f'{out}/{wiki}.xml.7z'
head = subprocess.run(['curl', '-sI', '--max-time', '30', url], capture_output=True, text=True).stdout
low = head.lower()
cls = next((l.split(':', 1)[1].strip() for l in low.splitlines() if l.startswith('x-amz-storage-class')), 'STANDARD')
if cls.upper() in ('DEEP_ARCHIVE', 'GLACIER'):
    sys.exit(f'The dump for {wiki} exists but is in S3 {cls.upper()} storage, which cannot be downloaded without an archive restore. Use another source for this wiki.')
print('downloading', url, f'(storage class {cls.upper()})', flush=True)
r = subprocess.run(['curl', '-sS', '-f', '-o', archive, url])
if r.returncode != 0:
    sys.exit(f'No dump for {wiki} (curl exit {r.returncode}). Check the subdomain, or the wiki publishes no dump.')

tools = os.path.join(os.path.dirname(os.path.abspath(out)), 'tools')
try:
    import py7zr  # noqa: F401
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--target', tools, 'py7zr'], check=True)
    sys.path.insert(0, tools)
    import py7zr  # noqa: F811

work = f'{out}/{wiki}-xml'
os.makedirs(work, exist_ok=True)
with py7zr.SevenZipFile(archive) as z:
    z.extractall(work)
xml = (glob.glob(f'{work}/*.xml') or glob.glob(f'{work}/**/*.xml', recursive=True))[0]
db = f'{out}/{wiki}.sqlite'
if os.path.exists(db):
    os.remove(db)
subprocess.run([sys.executable, '-I', os.path.join(here, 'build_index.py'), xml, db], check=True)
if not keep:
    os.remove(archive)
    os.remove(xml)
    os.rmdir(work) if not os.listdir(work) else None
print('indexed', db)
