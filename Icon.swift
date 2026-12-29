import AppKit
import ImageIO
import UniformTypeIdentifiers

let url = URL(fileURLWithPath: CommandLine.arguments[1])
let base = URL(fileURLWithPath: CommandLine.arguments[2])
let source = CGImageSourceCreateWithURL(url as CFURL, nil)!
let dog = CGImageSourceCreateImageAtIndex(source,0,nil)!
var count = 0
for case let file as URL in FileManager.default.enumerator(at: base, includingPropertiesForKeys:nil)! {
    guard file.pathExtension == "png", file.path.contains(".imagestack/") else { continue }
    let original = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(file as CFURL,nil)!,0,nil)!
    let w = original.width, h = original.height
    let back = file.lastPathComponent.hasPrefix("Back")
    let space = CGColorSpace(name: CGColorSpace.sRGB)!
    let alpha: CGImageAlphaInfo = back ? .noneSkipLast : .premultipliedLast
    let ctx = CGContext(data:nil,width:w,height:h,bitsPerComponent:8,bytesPerRow:0,space:space,bitmapInfo:alpha.rawValue)!
    let frame = CGRect(x:0,y:0,width:w,height:h)
    ctx.interpolationQuality = CGInterpolationQuality.high
    if back {
        ctx.draw(dog,in:frame)
    } else {
        ctx.clear(frame)
        ctx.scaleBy(x: CGFloat(w),y: CGFloat(h))
        ctx.setFillColor(CGColor(srgbRed:1,green:1,blue:0.94,alpha:0.85))
        for point in [CGPoint(x:0.21,y:0.59),CGPoint(x:0.83,y:0.48)] {
            ctx.fillEllipse(in:CGRect(x:point.x,y:point.y,width:0.008,height:0.0133))
        }
    }
    let buffer = NSMutableData()
    let out = CGImageDestinationCreateWithData(buffer, UTType.png.identifier as CFString,1,nil)!
    CGImageDestinationAddImage(out,ctx.makeImage()!,nil)
    precondition(CGImageDestinationFinalize(out))
    try (buffer as Data).write(to:file,options:.atomic)
    count += 1
}
precondition(count == 8)
print("Verified eight tvOS icon layers")


// Package the same artwork into the standard and wide tvOS Top Shelf slots.
let heroURL = url.deletingLastPathComponent().appendingPathComponent("Shelf.png")
let hero = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(heroURL as CFURL, nil)!, 0, nil)!
for width in [1920, 2320] {
    let name = width == 1920 ? "Top Shelf Image" : "Top Shelf Image Wide"
    for factor in [1, 2] {
        let w = width * factor, h = 720 * factor
        let suffix = factor == 1 ? "" : "@2x"
        let file = base.appendingPathComponent("\(name).imageset/\(name)-\(w)x\(h)\(suffix).png")
        precondition(FileManager.default.fileExists(atPath: file.path))
        let context = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                                space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
        context.interpolationQuality = .high
        let ratio = max(CGFloat(w) / CGFloat(hero.width), CGFloat(h) / CGFloat(hero.height))
        let size = CGSize(width: CGFloat(hero.width) * ratio, height: CGFloat(hero.height) * ratio)
        let rect = CGRect(x: (CGFloat(w) - size.width) / 2, y: (CGFloat(h) - size.height) / 2,
                          width: size.width, height: size.height)
        context.draw(hero, in: rect)
        let output = CGImageDestinationCreateWithURL(file as CFURL, UTType.png.identifier as CFString, 1, nil)!
        CGImageDestinationAddImage(output, context.makeImage()!, nil)
        precondition(CGImageDestinationFinalize(output))
        let check = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(file as CFURL, nil)!, 0, nil)!
        precondition(check.width == w && check.height == h)
        print("Verified", file.lastPathComponent)
    }
}

// Give the Home screen fresh resource identifiers while keeping the icon and bundle ID.
let catalog = base.appendingPathComponent("Contents.json")
var contents = try String(contentsOf: catalog, encoding: .utf8)
let fallback = base.deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent().appendingPathComponent("ShelfCopies")
try FileManager.default.createDirectory(at: fallback, withIntermediateDirectories: true)
for (oldName, name) in [("Top Shelf Image", "DouShelf55"), ("Top Shelf Image Wide", "DouShelf55Wide")] {
    let folder = base.appendingPathComponent(oldName + ".imageset")
    let fresh = base.appendingPathComponent(name + ".imageset")
    try FileManager.default.moveItem(at: folder, to: fresh)
    contents = contents.replacingOccurrences(of: oldName + ".imageset", with: name + ".imageset")
    for file in try FileManager.default.contentsOfDirectory(at: fresh, includingPropertiesForKeys: nil)
        where file.pathExtension == "png" {
        let suffix = file.lastPathComponent.contains("@2x") ? "@2x" : ""
        try FileManager.default.copyItem(at: file, to: fallback.appendingPathComponent(name + suffix + ".png"))
    }
}
try contents.write(to: catalog, atomically: true, encoding: .utf8)

// Keep the existing static fallback separate from the full-screen carousel.
let skyURL = url.deletingLastPathComponent().appendingPathComponent("OceanSky.png")
let sky = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(skyURL as CFURL, nil)!, 0, nil)!
precondition(abs(Double(sky.width) / Double(sky.height) - 16.0 / 9.0) < 0.065)
let plugin = URL(fileURLWithPath: FileManager.default.currentDirectoryPath).appendingPathComponent("CorgiShelf")
for factor in [1, 2] {
        let w = 1920 * factor, h = 1080 * factor
        let file = plugin.appendingPathComponent(factor == 1 ? "CorgiSkyHD.png" : "CorgiSkyUHD.png")
        let context = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                                space: CGColorSpace(name: CGColorSpace.sRGB)!,
                                bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
        context.interpolationQuality = .high
        let ratio = max(CGFloat(w) / CGFloat(sky.width), CGFloat(h) / CGFloat(sky.height))
        let size = CGSize(width: CGFloat(sky.width) * ratio, height: CGFloat(sky.height) * ratio)
        let rect = CGRect(x: (CGFloat(w) - size.width) / 2, y: (CGFloat(h) - size.height) / 2,
                          width: size.width, height: size.height)
        context.draw(sky, in: rect)
        let output = CGImageDestinationCreateWithURL(file as CFURL, UTType.png.identifier as CFString, 1, nil)!
        CGImageDestinationAddImage(output, context.makeImage()!, nil)
        precondition(CGImageDestinationFinalize(output))
        let check = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(file as CFURL, nil)!, 0, nil)!
        precondition(check.width == w && check.height == h)
        print("Verified full-screen image", file.lastPathComponent, w, h)
}
