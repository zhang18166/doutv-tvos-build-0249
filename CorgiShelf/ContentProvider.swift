import Foundation
import TVServices

final class ContentProvider: TVTopShelfContentProvider {
    static func banner(in bundle: Bundle) -> TVTopShelfCarouselContent? {
        guard let standard = bundle.url(forResource: "CorgiSkyHD", withExtension: "png"),
              let retina = bundle.url(forResource: "CorgiSkyUHD", withExtension: "png"),
              let home = URL(string: "doutv-corgi://home") else { return nil }
        let revision = bundle.object(forInfoDictionaryKey: "CFBundleVersion") as? String ?? "66"
        let item = TVTopShelfCarouselItem(identifier: "doutv.home.corgi.sky." + revision)
        item.title = "DouTV"
        item.setImageURL(standard, for: .screenScale1x)
        item.setImageURL(retina, for: .screenScale2x)
        item.displayAction = TVTopShelfAction(url: home)
        item.playAction = TVTopShelfAction(url: home)
        return TVTopShelfCarouselContent(style: .actions, items: [item])
    }

    override func loadTopShelfContent(completionHandler: @escaping @Sendable ((any TVTopShelfContent)?) -> Void) {
        completionHandler(Self.banner(in: Bundle(for: ContentProvider.self)))
    }
}
