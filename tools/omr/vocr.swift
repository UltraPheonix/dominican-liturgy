// vocr: the words under the staves, read with the Mac's own text recogniser (Vision), with the place of every letter.
// usage: vocr out.json image1.png [image2.png ...]
// out.json: {"image1.png": [{"text": "...", "conf": 0.9, "box": [x,y,w,h], "chars": [[x,y,w,h], ...]}, ...], ...}
// boxes in pixels of the image, origin top-left. Nothing is installed: Vision is part of macOS.
import Foundation
import Vision
import AppKit

func read(_ path: String) -> [[String: Any]] {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { return [] }
    let W = Double(cg.width), H = Double(cg.height)
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.recognitionLanguages = ["it-IT", "fr-FR", "es-ES", "en-US"]
    let h = VNImageRequestHandler(cgImage: cg, options: [:])
    try? h.perform([req])
    var out: [[String: Any]] = []
    for o in (req.results ?? []) {
        guard let c = o.topCandidates(1).first else { continue }
        let s = c.string
        func px(_ r: CGRect) -> [Double] { [Double(r.minX) * W, (1 - Double(r.maxY)) * H, Double(r.width) * W, Double(r.height) * H] }
        var chars: [[Double]] = []
        var i = s.startIndex
        while i < s.endIndex {
            let j = s.index(after: i)
            if let b = try? c.boundingBox(for: i..<j) { chars.append(px(b.boundingBox)) } else { chars.append([]) }
            i = j
        }
        out.append(["text": s, "conf": Double(c.confidence), "box": px(o.boundingBox), "chars": chars])
    }
    return out
}

let args = CommandLine.arguments
var res: [String: Any] = [:]
for p in args.dropFirst(2) { res[(p as NSString).lastPathComponent] = read(p) }
let data = try! JSONSerialization.data(withJSONObject: res, options: [])
try! data.write(to: URL(fileURLWithPath: args[1]))
