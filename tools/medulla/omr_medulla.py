#!/usr/bin/env python3
"""Fetch Mézard's Medulla S. Thomæ Aquinatis (2 volumes, 1906-07, out of copyright) and read it on the Mac.

    python3 omr_medulla.py          (about 10-15 minutes; run it again and it goes on where it stopped)

It installs nothing and deletes nothing. It needs only what the Mac has: python3, curl, git, swiftc.
  1. fetches the two scans and the Internet Archive's own machine text   -> <folder>/pdfs, <folder>/medulla
  2. reads every page twice with the Mac's own text recogniser (Vision)  -> <folder>/medulla/out
  3. sends the TEXT only (no page images) to the branch medulla-text of the site's repository;
     if it may not, it leaves medulla-text.zip on the Desktop instead
<folder> is ~/Desktop/overnight where that exists, otherwise ~/Desktop/medulla-work.
"""
import gzip, html.parser, os, re, shutil, subprocess, sys, zipfile

REPO = 'https://github.com/UltraPheonix/dominican-liturgy'
VOLS = {'v1': 'medullasthomaeaq0001pdme', 'v2': 'medullasthomaeaq0002pdme'}
DESK = os.path.expanduser('~/Desktop')
BASE = os.path.join(DESK, 'overnight') if os.path.isdir(os.path.join(DESK, 'overnight')) else os.path.join(DESK, 'medulla-work')
PDFS, WORK = os.path.join(BASE, 'pdfs'), os.path.join(BASE, 'medulla')
OUT = os.path.join(WORK, 'out')

SWIFT = r'''
// every page of a PDF, read with the Mac's own text recogniser (Vision), at two sizes and two orders of languages
import Foundation
import Vision
import CoreGraphics

let a = CommandLine.arguments            // pdf, folder for the pages' text
let doc = CGPDFDocument(URL(fileURLWithPath: a[1]) as CFURL)!
let n = doc.numberOfPages
let passes: [(String, Double, [String])] = [("A", 1700, ["fr-FR", "it-IT", "es-ES", "en-US"]), ("B", 2500, ["it-IT", "fr-FR", "es-ES", "en-US"])]

func image(_ i: Int, _ width: Double) -> CGImage? {
    guard let d = CGPDFDocument(URL(fileURLWithPath: a[1]) as CFURL), let p = d.page(at: i) else { return nil }
    let r = p.getBoxRect(.mediaBox)
    let s = width / Double(r.width)
    let w = Int(width), h = Int(Double(r.height) * s)
    guard let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                            space: CGColorSpaceCreateDeviceGray(), bitmapInfo: CGImageAlphaInfo.none.rawValue) else { return nil }
    c.setFillColor(gray: 1, alpha: 1)
    c.fill(CGRect(x: 0, y: 0, width: w, height: h))
    c.interpolationQuality = .high
    c.scaleBy(x: CGFloat(s), y: CGFloat(s))
    c.translateBy(x: -r.minX, y: -r.minY)
    c.drawPDFPage(p)
    return c.makeImage()
}

func read(_ cg: CGImage, _ langs: [String]) -> [String] {
    let q = VNRecognizeTextRequest()
    q.recognitionLevel = .accurate
    q.usesLanguageCorrection = false
    q.recognitionLanguages = langs
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([q])
    var out: [String] = []
    for o in (q.results ?? []) {
        guard let t = o.topCandidates(1).first else { continue }
        let b = o.boundingBox
        let v = [b.minX, 1 - b.maxY, b.width, b.height].map { String(Int((Double($0) * 10000).rounded())) }
        out.append((v + [String(Int(Double(t.confidence) * 100)), t.string]).joined(separator: "\t"))
    }
    return out
}

let g = DispatchQueue(label: "say")
var done = 0
DispatchQueue.concurrentPerform(iterations: n) { k in
    let i = k + 1
    let f = a[2] + String(format: "/p%04d.tsv", i)
    if !FileManager.default.fileExists(atPath: f) {
        autoreleasepool {
            var lines: [String] = []
            for (name, width, langs) in passes {
                if let cg = image(i, width) { for l in read(cg, langs) { lines.append(name + "\t" + l) } }
            }
            try? (lines.joined(separator: "\n") + "\n").write(toFile: f, atomically: true, encoding: .utf8)
        }
    }
    g.sync { done += 1; if done % 25 == 0 || done == n { print("  \(done) of \(n) pages"); fflush(stdout) } }
}
'''


def sh(*c, **k):
    return subprocess.run(c, **k)


def fetch(item, name, to):
    """One file of the Internet Archive; a file already whole is kept."""
    if os.path.exists(to) and os.path.getsize(to) > 1000:
        return True
    part = to + '.part'
    r = sh('curl', '-L', '--fail', '--retry', '4', '-C', '-', '-sS', '-o', part, 'https://archive.org/download/%s/%s' % (item, name))
    if r.returncode or not os.path.exists(part):
        print('  could not fetch', name)
        return False
    os.rename(part, to)
    print('  fetched', name, '%.1f MB' % (os.path.getsize(to) / 1e6))
    return True


class Hocr(html.parser.HTMLParser):
    """The Archive's reading, word by word: page, paragraph, line, the place of the line, the words (a doubtful word ends in ~NN)."""
    def __init__(self, out):
        super().__init__(convert_charrefs=True)
        self.o, self.st, self.pg, self.par, self.ln, self.box, self.w, self.buf, self.cf = out, [], 0, 0, 0, '', [], None, 0
        self.n = 0

    def handle_starttag(self, t, at):
        if t in ('meta', 'link', 'br', 'img', 'hr', 'input'):
            return
        d = dict(at); c = d.get('class') or ''; ti = d.get('title') or ''
        k = ''
        if 'ocr_page' in c:
            k = 'page'; self.pg += 1; self.par = self.ln = 0
        elif 'ocr_par' in c:
            k = 'par'; self.par += 1
        elif 'ocrx_word' in c:
            k = 'word'; self.buf = ''; m = re.search(r'x_wconf (\d+)', ti); self.cf = int(m.group(1)) if m else 100
        elif c in ('ocr_line', 'ocr_header', 'ocr_caption', 'ocr_textfloat', 'ocr_footer'):
            k = 'line'; self.ln += 1; self.w = []; m = re.search(r'bbox (\d+ \d+ \d+ \d+)', ti); self.box = m.group(1) if m else ''
        self.st.append((t, k))

    def handle_data(self, s):
        if self.buf is not None:
            self.buf += s

    def handle_endtag(self, t):
        while self.st:
            u, k = self.st.pop()
            if k == 'word':
                s = (self.buf or '').strip(); self.buf = None
                if s:
                    self.w.append(s if self.cf >= 85 else '%s~%d' % (s, self.cf)); self.n += 1
            elif k == 'line' and self.w:
                self.o.write('%d\t%d\t%d\t%s\t%s\n' % (self.pg, self.par, self.ln, self.box, ' '.join(self.w))); self.w = []
            if u == t:
                break


def main():
    for d in (PDFS, WORK, OUT):
        os.makedirs(d, exist_ok=True)
    print('Folder:', BASE)
    have = {}
    for v, item in VOLS.items():
        print('Volume', v[1])
        for ext in ('_djvu.txt', '_page_numbers.json', '_chocr.html.gz'):
            fetch(item, item + ext, os.path.join(WORK, v + ext))
        t = os.path.join(WORK, v + '_djvu.txt')
        if os.path.exists(t):
            shutil.copy(t, os.path.join(OUT, v + '.archive.txt'))
        p = os.path.join(WORK, v + '_page_numbers.json')
        if os.path.exists(p):
            shutil.copy(p, os.path.join(OUT, v + '.pages.json'))
        c = os.path.join(WORK, v + '_chocr.html.gz')
        if os.path.exists(c):
            with gzip.open(c, 'rt', encoding='utf-8', errors='replace') as f, open(os.path.join(OUT, v + '.archive.tsv'), 'w', encoding='utf-8') as o:
                h = Hocr(o)
                for chunk in iter(lambda: f.read(1 << 20), ''):
                    h.feed(chunk)
            print('  the Archive\'s reading: %d pages, %d words' % (h.pg, h.n))
        have[v] = fetch(item, item + '.pdf', os.path.join(PDFS, 'medulla_1906_%s.pdf' % v))

    if shutil.which('swiftc') and any(have.values()):
        exe, src = os.path.join(WORK, 'medulla_vision'), os.path.join(WORK, 'medulla_vision.swift')
        open(src, 'w').write(SWIFT)
        if sh('swiftc', '-O', src, '-o', exe).returncode == 0:
            for v in VOLS:
                if not have[v]:
                    continue
                pages = os.path.join(WORK, 'vision_' + v)
                os.makedirs(pages, exist_ok=True)
                print('Reading volume %s with the Mac\'s recogniser' % v[1])
                sh(exe, os.path.join(PDFS, 'medulla_1906_%s.pdf' % v), pages)
                with open(os.path.join(OUT, v + '.vision.tsv'), 'w', encoding='utf-8') as o:
                    for f in sorted(os.listdir(pages)):
                        if f.endswith('.tsv'):
                            for l in open(os.path.join(pages, f), encoding='utf-8'):
                                if l.strip():
                                    o.write(str(int(f[1:5])) + '\t' + l)
    else:
        print('No swiftc on this Mac: only the Archive\'s reading is sent.')

    print('Sending the text:')
    for f in sorted(os.listdir(OUT)):
        print('  %-20s %.1f MB' % (f, os.path.getsize(os.path.join(OUT, f)) / 1e6))
    g = os.path.join(WORK, 'send')
    os.makedirs(g, exist_ok=True)
    if not os.path.isdir(os.path.join(g, '.git')):
        sh('git', 'init', '-q', g)
        sh('git', '-C', g, 'remote', 'add', 'origin', REPO)
        sh('git', '-C', g, 'checkout', '-q', '-b', 'medulla-text')
    for f in os.listdir(OUT):
        shutil.copy(os.path.join(OUT, f), os.path.join(g, f))
    sh('git', '-C', g, 'add', '-A')
    sh('git', '-C', g, 'commit', '-q', '-m', 'Medulla S. Thomae (Mezard, 1906-07): the machine readings, text only')
    env = dict(os.environ, GIT_TERMINAL_PROMPT='0')
    if sh('git', '-C', g, 'push', '-q', 'origin', 'medulla-text', env=env).returncode == 0:
        print('Done. The text is on the branch medulla-text.')
        return
    z = os.path.join(DESK, 'medulla-text.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as q:
        for f in sorted(os.listdir(OUT)):
            q.write(os.path.join(OUT, f), f)
    print('This Mac may not write to the repository. Attach this file in the chat instead:', z)


if __name__ == '__main__':
    sys.exit(main())
