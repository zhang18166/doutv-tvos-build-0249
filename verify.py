from pathlib import Path
def src(n):return Path("DouTV/"+n+".swift").read_text()
feed=src("TVFeedScreen")
edge=feed.split('private func handlePlaybackSurfaceMove')[1].split('private func queueHorizontalTap')[0]
assert 'revealPlaybackControls()' in edge.split('case .right:')[1].split('case .left:')[0]
assert 'seek(by: ShortsRemoteRouter.seekInterval)' in edge
assert 'openComments()' in edge and '.previous' in edge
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
assert 'holdThreshold' in src('TVRemoteInputObserver') and '0.65' in src('TVRemoteInputObserver')
assert 'if isCollected' in feed and 'if isLiked' in feed
assert 'seek(by: ShortsRemoteRouter.seekInterval)' in edge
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
