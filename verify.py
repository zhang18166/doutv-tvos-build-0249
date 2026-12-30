from pathlib import Path
def src(n):return Path("DouTV/"+n+".swift").read_text()
feed=src("TVFeedScreen")
edge=feed.split("private func directJump")[1].split("private func handleActionRailMove")[0]
assert "revealPlaybackControls()" in edge and "seek(by: forward ? seconds : -seconds)" in edge
assert "openComments()" in edge and "!forward && dockVisible" in edge
assert "advanceShort(.previous)" in feed and "advanceShort(.next)" in feed
assert "seek(" not in feed.split("private func handleDirectionalPressBegan")[1].split("private func handleDirectionalHoldBegan")[0]
assert "if didHold" in feed.split("private func handleDirectionalPressEnded")[1].split("private func directJump")[0]
assert 'ShortsRemoteRouter.seekInterval' in feed
assert 'seekInterval: Double = 15' in Path("Packages/DouTVCore/Sources/DouTVCore/FocusRouter.swift").read_text()
root=src('TVRootView')
assert 'loginPresented = true' in root.split('private var profileNavigationButton:')[1].split('} label:')[0]
assert 'ForEach(1...4' in root and 'household.activate(slot)' in root
assert 'pollTask?.cancel()' not in src('DouyinLoginCoordinator').split('private func completeLogin')[1].split('private func fetchTicketCertificate')[0]
assert 'HTTPCookieStorage.shared' not in src('DouyinClient')
assert 'kSecAttrAccessibleWhenUnlockedThisDeviceOnly' in src('DouyinClient')
assert 'old.client.sessionCookies.vault.retired = true' in src('DouTVApp')
print('Static checks passed for TV controls, login routing and local account slots')

login=src('TVLoginView')
coordinator=src('DouyinLoginCoordinator')
assert 'deadline.timeIntervalSince(context.date)' in login
assert 'left <= 10' in login and 'doutv.login.countdown' in login and '.seconds(4)' in login
for phase in ['waiting','scanned','refreshing','completing','requiresMFA','failed','done']:
    assert '.'+phase in login and '.'+phase in coordinator
assert 'newCode = true' in coordinator and 'pollHint' in login
print("Login timing and phase wiring checked")

assert 'smsRetryAt' in login and 'smsStarted' in coordinator
assert 'PlaybackExperience.hold' in src('TVRemoteInputObserver') and 'PlaybackExperience.menuHold' in src('TVRemoteInputObserver')
assert 'if isCollected' not in feed and 'if isLiked' in feed and 'model.toggleCollect()' in feed
assert 'let seconds = ShortsRemoteRouter.seekInterval' in edge
assert 'index == 0 ? 8 : 2' in src('PlaybackController')
assert 'limit: Int = 1' in src('FeedViewModel')
for key in ['tv.danmaku.rows','tv.danmaku.size']:
    assert key in src('TVSettingsScreen') and key in src('TVDanmakuOverlay')
print("SMS timing, short controls, typography and prefetch settings wired")

panel=src('TVCommentsPanel')
settings=src('TVSettingsScreen')
data=src('FeedViewModel')
assert "dockVisible ? trailingPanelWidth : 0" in feed and "commentsOwnFocus" in feed
assert ".task(id: model.current?.id)" in panel and "onVideo()" in panel
assert "switchCommentSource(to: commentMemoryKey(item.id))" in data
assert "generation == commentRequestGeneration" in data and "requestedScope == cacheScope" in data
assert "closeReplyThread()" in panel and "loadReplyThread(reset: false)" in panel
assert feed.count("dismissAfterSeek()") == 4 and "milliseconds(350)" in feed.split("private func dismissAfterSeek()")[1]
assert "TVRemoteGuide()" in settings and "FrostedRemote(key: key)" in settings
assert "Array(1...60) + [90, 120, 150, 180, 240, 300, 360, 420, 480, 540, 0]" in settings
assert "timedBudget" in data and "stopAfterID" in data and "onPlaybackTick" in src("PlaybackController")
print('Comment dock, gestures, guide and timer wiring checked')

assert 'tv.comments.size' in panel and 'tv.comments.size' in settings
assert panel.count('CGFloat(commentSize)') == 2 and 'commentRow(reply)' in panel
assert 'ForEach([21, 25, 29, 33, 37]' in settings
print("Comment and reply font controls checked")

# Exercise the actual timer methods in isolation on the macOS builder.
import sys, tempfile, subprocess
if sys.platform == 'darwin':
    clock=data[data.index('    var autoplaySummary:'):data.index('    func resetPlaybackSettings()')]
    clock=clock.replace('ProcessInfo.processInfo.systemUptime','now').replace('UserDefaults.standard.set(minutes == nil, forKey: "doutv.auto_next")','persisted = minutes == nil')
    test='''import Foundation
struct Item { let id: String }
final class ClockFixture {
    var singleLoop = false
    func toggleSingleLoop() { singleLoop.toggle() }
    var timedTick: TimeInterval?
    var timedBudget: TimeInterval = 0
    var timedMinutes: Int?
    var timedSecondsLeft = 0
    var autoNext = false
    var stopAfterID: String?
    var feedPresentationActive = true
    var authorPlaybackContext: String?
    let current: Item? = Item(id: "example")
    var now: TimeInterval = 0
    var persisted = false
    func showToast(_ message: String) {}
''' + clock + '''
    func run() {
        for minutes in [1, 30, 60, 90, 180, 540] {
            now = 0
            setAutoplay(minutes: minutes)
            precondition(autoNext && !persisted)
            accountPlaybackTime(true)
            now = 10
            accountPlaybackTime(false)
            now = 1010
            accountPlaybackTime(true)
            precondition(timedSecondsLeft == minutes * 60 - 10)
            now = Double(minutes * 60 + 1000)
            accountPlaybackTime(false)
            precondition(timedSecondsLeft == 0 && !autoNext && stopAfterID == "example")
        }
        setAutoplay(minutes: nil)
        precondition(autoNext && persisted && timedMinutes == nil && stopAfterID == nil)
        toggleAutoNext()
        precondition(!autoNext && !persisted)
    }
}
ClockFixture().run()
'''
    with tempfile.TemporaryDirectory() as tmp:
        script=Path(tmp)/'Clock.swift'
        script.write_text(test)
        subprocess.run(['xcrun','swift',str(script)],check=True)
    print('Timed autoplay, pauses, expiry and unlimited playback passed')

overlay=src("TVDanmakuOverlay")
assert "tv.danmaku.speed" in overlay and "tv.danmaku.speed" in settings
assert "AVSynchronizedLayer(playerItem: item)" in overlay and "TimelineView(" not in overlay
assert "CAMediaTimingFunction(name: .linear)" in overlay
assert "screen: size.width) / multiplier" in overlay
assert "movement.beginTime = max(AVCoreAnimationBeginTimeAtZero" in overlay
print("Media-time danmaku and five speed choices wired")

assert 'timeline?.playerItem !== item || revision' not in overlay
assert 'active[row.id] != nil' in overlay and 'Task.detached' in overlay
assert 'CaptionPreview(pointSize:' in settings and 'captionString(sample' in overlay
assert 'captionString(row.text' in overlay
assert 'item.digg_count ?? item.like_count' in src("DouyinScripts")
assert "readingVideoID" in data and "self.endedWhileReading = id" in data
assert "self.commentMemoryKey(old.id) == origin" in data
assert "func publish" not in data and "TVCommentComposer" not in panel and not Path("DouTV/TVCommentComposer.swift").exists()
assert "doutv.comments.author" in panel and "doutv.comments.topic" in panel
assert not any(x in panel for x in ["选择以回复","发表评论","发送弹幕","回复评论","TextEditor(","TextField("])
assert "PlaybackExperience.topics" in panel and "mediaKey.cancel()" in feed
assert "model.setReadingComments(active)" in feed and "let enterReader = dockVisible" in feed
assert "控制视频" in panel and "控制评论" in panel and ".clipShape(panelShape)" in panel
assert '长按确认收藏' not in feed and '长按收藏' not in feed
assert 'playback.setRate(savedRate)' in feed and 'playback.setRate(temporary)' in feed
assert 'model.toggleCollect()' not in feed.split('private func handleDirectionalHoldBegan')[1].split('private func handleDirectionalPressEnded')[0]
assert 'model.autoplaySummary' in feed and 'tv.hold.rate' in settings and 'tv.clean.mode' in settings
assert 'commentSize = 25' in settings.split('private func resetDisplay()')[1]
print("New focus, playback, data isolation and display checks passed")
if sys.platform == 'darwin':
    dto=src('DouyinClient').split('struct DouyinDanmakuItem:')[1].split('\n}')[0]
    selection=overlay.split('enum CaptionSelection {')[1].split('\n}')[0]
    scriptText='import Foundation\nstruct DouyinDanmakuItem:'+dto+'\n}\nenum CaptionSelection {'+selection+'\n}\n'+r"""
let rows = try JSONDecoder().decode([DouyinDanmakuItem].self, from: Data(#"[{"id":"a","text":"A","offset":1,"likes":4},{"id":"b","text":"B","offset":6,"likes":9},{"id":"c","text":"C","offset":4,"likes":7},{"id":"d","text":"D","offset":32},{"id":"e","text":"E","offset":64,"likes":0}]"#.utf8))
precondition(CaptionSelection.select(rows, limit: 2).map(\.id) == ["c","b","d"])
precondition(CaptionSelection.select(rows, limit: 0) == rows)
precondition(CaptionSelection.select(rows, limit: 1).map(\.id) == ["b","d"])
"""
    with tempfile.TemporaryDirectory() as tmp:
        file=Path(tmp)/'Selection.swift'
        file.write_text(scriptText)
        subprocess.run(['xcrun','swift',str(file)],check=True)
    print("Danmaku ranking, chronological order and missing data passed")
import plistlib
extension=Path('CorgiShelf')
conf=plistlib.loads((extension/'Info.plist').read_bytes())
assert conf['NSExtension']['NSExtensionPointIdentifier']=='com.apple.tv-top-shelf'
provider=(extension/'ContentProvider.swift').read_text()
assert 'TVTopShelfCarouselContent(style: .actions, items: [item])' in provider and 'Bundle(for: ContentProvider.self)' in provider
assert 'TVTopShelfCarouselItem(identifier:' in provider and 'TVTopShelfInsetContent' not in provider
assert 'item.playAction' in provider and 'item.displayAction' in provider
assert 'CorgiSkyHD' in provider and 'CorgiSkyUHD' in provider
assert '.screenScale1x' in provider and '.screenScale2x' in provider
assert 'topShelfContentDidChange()' in src('DouTVApp')
assert 'doutv-corgi' in plistlib.loads(Path('DouTV/Info.plist').read_bytes())['CFBundleURLTypes'][0]['CFBundleURLSchemes']
print('Embedded Top Shelf, scale variants and opening route checked')
