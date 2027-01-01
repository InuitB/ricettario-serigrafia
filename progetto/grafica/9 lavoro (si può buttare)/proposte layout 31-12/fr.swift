import AVFoundation
import AppKit
let a=AVURLAsset(url:URL(fileURLWithPath:"saf.mp4"));let g=AVAssetImageGenerator(asset:a);g.requestedTimeToleranceBefore = .zero;g.requestedTimeToleranceAfter = .zero
for s in CommandLine.arguments.dropFirst(){let t=Double(s)!;if let i=try? g.copyCGImage(at:CMTime(seconds:t,preferredTimescale:6000),actualTime:nil){let r=NSBitmapImageRep(cgImage:i);try! r.representation(using:.jpeg,properties:[:])!.write(to:URL(fileURLWithPath:"fr_\(s).jpg"))}}
