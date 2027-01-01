import AVFoundation
let a=AVURLAsset(url:URL(fileURLWithPath:"saf.mp4"));let tr=a.tracks(withMediaType:.video)[0]
let r=try! AVAssetReader(asset:a);let o=AVAssetReaderTrackOutput(track:tr,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA]);r.add(o);r.startReading()
var prev:[UInt8]=[];var n=0
while let s=o.copyNextSampleBuffer(),let b=CMSampleBufferGetImageBuffer(s){CVPixelBufferLockBaseAddress(b,.readOnly)
let w=CVPixelBufferGetWidth(b),h=CVPixelBufferGetHeight(b),l=CVPixelBufferGetBytesPerRow(b),p=CVPixelBufferGetBaseAddress(b)!.assumingMemoryBound(to:UInt8.self)
// bordo alto della riga di separazione: colonna a 12% larghezza, tra selettore e fondo; somma cambi
var c:[UInt8]=[];for y in stride(from:Int(Double(h)*0.42),to:Int(Double(h)*0.86),by:6){for x in stride(from:Int(Double(w)*0.1),to:Int(Double(w)*0.9),by:12){c.append(p[y*l+x*4+1])}}
if !prev.isEmpty{var d=0;for i in 0..<c.count{d+=abs(Int(c[i])-Int(prev[i]))};let m=Double(d)/Double(c.count);if m>0.25{print(String(format:"%.3f %.1f",CMTimeGetSeconds(CMSampleBufferGetPresentationTimeStamp(s)),m))}}
prev=c;n+=1;CVPixelBufferUnlockBaseAddress(b,.readOnly)}
print("tot",n)
