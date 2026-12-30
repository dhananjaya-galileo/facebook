// Cut the foreground subject(s) out of an image with Apple's built-in Vision model (same as Photos "lift subject").
// Writes a PNG of the original pixels with the background made transparent.
// Usage: swift scripts/subject_mask.swift <in.png> <out.png> [instance indexes, e.g. 1,2 (default: all)]
import Foundation
import Vision
import CoreImage
import CoreImage.CIFilterBuiltins
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: subject_mask.swift in.png out.png [1,2]"); exit(2) }
let input = URL(fileURLWithPath: args[1]), output = URL(fileURLWithPath: args[2])
guard let src = CGImageSourceCreateWithURL(input as CFURL, nil), let cg = CGImageSourceCreateImageAtIndex(src, 0, nil) else {
  print("cannot read \(args[1])"); exit(1)
}
let req = VNGenerateForegroundInstanceMaskRequest()
let handler = VNImageRequestHandler(cgImage: cg)
try handler.perform([req])
guard let obs = req.results?.first else { print("no subject found"); exit(1) }
print("instances found: \(obs.allInstances.count)")
let pick: IndexSet = args.count > 3
  ? IndexSet(args[3].split(separator: ",").compactMap { Int($0) })
  : obs.allInstances
let masked = try obs.generateMaskedImage(ofInstances: pick, from: handler, croppedToInstancesExtent: false)
let ci = CIImage(cvPixelBuffer: masked)
let ctx = CIContext()
guard let out = ctx.createCGImage(ci, from: ci.extent),
      let dest = CGImageDestinationCreateWithURL(output as CFURL, UTType.png.identifier as CFString, 1, nil) else { exit(1) }
CGImageDestinationAddImage(dest, out, nil)
CGImageDestinationFinalize(dest)
print("saved \(args[2]) \(out.width)x\(out.height)")
