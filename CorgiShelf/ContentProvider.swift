import Foundation
import TVServices

final class ContentProvider: TVTopShelfContentProvider {
    static func banner(in bundle: Bundle) -> TVTopShelfInsetContent? {
        guard let standard = bundle.url(forResource: "CorgiSeaHD", withExtension: "png"),
              let retina = bundle.url(forResource: "CorgiSeaUHD", withExtension: "png"),
              let home = URL(string: "doutv-corgi://home") else { return nil }
        let item = TVTopShelfItem(identifier: "doutv.home.corgi.sea")
        item.title = "DouTV"
        item.setImageURL(standard, for: .screenScale1x)
        item.setImageURL(retina, for: .screenScale2x)
        item.displayAction = TVTopShelfAction(url: home)
        return TVTopShelfInsetContent(items: [item])
    }

    override func loadTopShelfContent(completionHandler: @escaping @Sendable ((any TVTopShelfContent)?) -> Void) {
        completionHandler(Self.banner(in: Bundle(for: ContentProvider.self)))
    }
}
