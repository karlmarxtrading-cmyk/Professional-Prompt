from pre import *
import statistics as st
def features(test=None):
 f=E/'BASELINE';data=read(f/'routes.json')
 rows=[]
 for r in data:
  k=r['key'];a=r['path'];controls=' '.join('%s×%s'%(v,x) for x,v in r['counts'].items())
  rows.append([k+'-'+r['lang'],r['h1'],r['title'],a,r['lang'],'Buka, pertahankan bahasa, jangkar dan kontrol '+controls,'Load with locale, anchors and controls '+controls,'BASELINE/routes.json',' '.join(r['scripts']),'KEEP + CHECK',a,'T-NAV;T-RUNTIME',test or 'PENDING','Cakupan fungsi di laporan','See report for functional scope'])
 table(E,'BASELINE_FEATURES',rows)
if __name__=='__main__':
 features()
 f=E/'BASELINE';m=read(I);m['actual_publish_root']='PROJECT/website/ (private)';m['tool_versions'].update(chrome=read(f/'screens.json')['browser'],python_playwright='1.66.0',markdown_it_py='4.4.0',axe=read('audit-libs/node_modules/axe-core/package.json')['version']);write(I,m)
 diff=read(f/'build-diff.json')
 (E/'BASELINE_REPORT.md').write_text(f"""# M01 · Situs privat / Private preview

ID · README_DEPLOY.md dan README_OWNER.md mengarahkan ke website/ dari src/build.py dan tests/serve.py di loopback. Generator Python, komponen shell, skrip lokal dan dua direktori bahasa dengan rute relatif. Situs asal bersifat privat, noindex, izin publik tertahan. Total 3.180 file, 149.013.097 byte, terbesar VID017.mp4 6.551.222 byte. Batas pembanding konservatif [Pages Free](https://developers.cloudflare.com/pages/platform/limits/) 20.000 dan 25 MiB per file (17 Des 2026), tanpa asumsi akun. Build terpisah menghasilkan {len(diff)} perbedaan hash. Lihat BASELINE/build-diff.json. Profil pengujian memakai salinan website/ kiriman sebagai pembanding tetap.

EN · Python builds static HTML from src using shared shell, local assets and relative ID and en/ routes. README_DEPLOY.md, README_OWNER.md and server checks identify website/ as the only preview root. Private, noindex, public rights pending. 3,180 files, 149,013,097 bytes, largest VID017.mp4 6,551,222 bytes. Compared against Pages Free 20,000 files and 25 MiB per asset as a conservative reference only. Clean build differences ({len(diff)}) tracked separately. Benchmarks use the shipped tree.

## Pemeriksaan / Checks

BASELINE/files.json → bytes & SHA-256, BASELINE/routes.json → 886 × 2, anchors.json → 27,600, crawl.json → 58,962 local references, legacy/release8/locale8.json → 1,780 prompt variants. 58 browser visits, see journeys.json. No missing links or broad language detector flags. FLAGS ≠ semantic proof. Review via contact.jpg and originals at 390 and 1440. Cream, burgundy, Plus Jakarta Sans, sticky header, localized theme/menu, prompts, chapters and disclosures work well. A25 finds PA25 (brand identity) only. The masterclass invitation offers only the 20-chapter path. ID hero subtitle stays English. Compare these specific tasks after integration. / Warna kertas, merah anggur, font lokal dan kontrol lama dipertahankan. A25 hanya menemukan PA25, ajakan belajar hanya menuju 20 bab dan subjudul utama ID masih berbahasa Inggris. Uji kembali setelah integrasi. Deteksi bahasa otomatis bukan bukti makna.

## Regresi / Regression

T-NAV + T-ASSET → exact path/anchor sets, media hashes, alternate locales. T-FEATURE → tests/validate.py, qa/journeys, interactions, race8, semantics8, locale8, custom keyboard, storage, theme, fieldwork, media, downloads, search, no JS, errors, 404. Guard jp.* preferences and history, clipboard recovery, progress, 50 gates, MC18 data, labs, studio, atlas, project demos and originals. Immutable historical reports, source-specific receipts and tests requiring unavailable earlier archives are separate. / Jaga URL, media, bahasa, progres, preferensi, kuis, ekspor, laboratorium dan pemulihan. Bukti historis dipisahkan.

T-PERF → perf.json. Chrome, local tests/serve.py, 390×844 ID touch and 1440×900 EN, 3 new contexts per path, each cold then repeat, no throttling, reduced motion. LCP, CLS observers, body and transfer size, requests. Change language to load, search input to matching frame or summary to second animation frame (proxy). Other file audits overlapped initial baseline. Repeat both phases for decisions. / Ukuran dan waktu lab lokal, bukan data lapangan. Audit berkas bersamaan dapat menambah variasi. Ulang berpasangan untuk keputusan.
""",encoding='utf8')
 status(1,['BASELINE_REPORT.md','BASELINE_FEATURES.csv','BASELINE/'])
