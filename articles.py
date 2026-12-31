"""Build the Art Frame TV guides hub.

Every article here is pinned to a query with real US volume from DataForSEO
(via OpenSEO, Oct 2026). Volumes and difficulty are in ARTICLES below so the
targeting is auditable rather than guessed.
"""
import os, sys, html, re

OUT = sys.argv[1]
SITE = "https://getframetv.com"

ARTICLES = [
 dict(
  slug="google-tv-screensaver",
  kw="android tv screensaver", vol=390, kd=2,
  updated="2026-12-08",
  title="Custom screensaver on Google TV and Android TV",
  desc="Set a custom screensaver on Google TV or Android TV, including a third-party app that Ambient Mode does not list. Launcher and ADB methods.",
  intro="""Google TV and Android TV handle screensavers differently, and the setting most
people look for — pick any installed app as the screensaver — is hidden on Google TV. Here is
what works on each, in order of how much effort it takes.""",
  sections=[
   ("Google TV: the ambient screensaver", """<p>On Google TV the screensaver menu is called <strong>Ambient screensaver</strong> (Ambient mode on some
   versions), and Google reserves it for its own sources.</p>
   <p>Go to <strong>Settings → System → Ambient screensaver → Settings → Source</strong>. You get Google Photos,
   Art gallery and Custom AI Art (<a href="/articles/google-tv-ambient-mode">how to change the ambient
   screensaver on Google TV</a>). Third-party
   apps do not appear in that list, which is the single most common reason people conclude their
   screensaver app is broken when it is installed correctly.</p>"""),
   ("Android TV: the classic screensaver menu", """<p>Older Android TV builds keep the standard
   Android daydream picker. Go to <strong>Settings → Device Preferences → Screen saver</strong>.
   Any installed app that registers a <code>DreamService</code> shows up here, so you can select it
   directly. You can also set how long the TV waits before it starts.</p>"""),
   ("Using a third-party screensaver on Google TV", """<p>Two routes work, and neither requires
   rooting the TV.</p>
   <h3>A launcher that exposes the setting</h3>
   <p>Replacement launchers such as <strong>Projectivy Launcher</strong> or <strong>FLauncher</strong>
   add a screensaver override that Google TV itself does not offer. Install one, then look for
   <strong>Settings → Screensaver Override</strong> and pick the app you want.</p>
   <h3>One ADB command</h3>
   <p>If you would rather not change launcher, you can set it once over ADB. First enable developer
   options: <strong>Settings → System → About</strong>, then click <strong>Android TV OS build</strong>
   seven times. Then turn on <strong>Wireless debugging</strong> under Developer options, and from
   a computer on the same network:</p>
   <p>Wireless debugging has to be paired with your computer once before it will connect, and the
   port is not 5555. The step-by-step version, with the commands and the fixes for the errors people
   hit, is in <a href="/articles/set-up-art-frame-tv">How to set up Art Frame TV as your screensaver</a>.
   The command that does the work is:</p>
   <pre><code>adb shell settings put secure screensaver_components team.dsa.artframetv/.service.ArtFrameDreamService
adb shell settings put secure screensaver_enabled 1</code></pre>
   <p>This survives reboots. It does not always survive a system update, so keep the command
   somewhere you can find it again.</p>
   <p>Prefer to have it done for you? <a href="/articles/claude-google-tv-screensaver">Use Claude to run the ADB
   commands</a>.</p>"""),
   ("Turning the screensaver off", """<p>Google TV has no documented off switch; see
   <a href="/articles/google-tv-ambient-mode#turn-off-the-ambient-screensaver">how to turn off the ambient
   screensaver</a>. On Android TV,
   go to <strong>Settings → Device Preferences → Screen saver → When to start</strong> and choose the longest delay, or Never where offered.
   Note that many TVs have a separate panel-level sleep timer; turning off the screensaver does not
   stop the TV switching itself off.</p>"""),
  ],
  faq=[
   ("Why can't I select my screensaver app on Google TV?",
    "Google TV replaced the Android screensaver picker with Ambient Mode, which only accepts Google Photos, Google's Art gallery or Custom AI Art. Third-party apps are not listed. Use a launcher with a screensaver override, such as Projectivy or FLauncher, or set it once over ADB."),
   ("How do I change the screensaver on Android TV?",
    "Settings → Device Preferences → Screen saver. Any installed app that provides a DreamService appears in the list, and you can also set the idle delay there."),
   ("Does changing the screensaver over ADB survive a reboot?",
    "Yes. The setting is written to secure settings and persists across restarts. It can be reset by a system update, in which case you run the same command again."),
   ("Can I use my own photos as the screensaver?",
    "Yes. On Google TV, set the Ambient mode source to Google Photos and choose an album. On Android TV, install a photo screensaver app and select it in the Screen saver menu."),
  ]),
 dict(
  slug="set-up-art-frame-tv",
  kw="set up art frame tv screensaver", vol=0, kd=0,
  updated="2026-11-30", picker=True,
  title="How to set up Art Frame TV as your screensaver",
  desc="Step-by-step setup for Art Frame TV on Google TV and Android TV: the no-computer launcher route, the ADB route with pairing, and fixes for the errors people actually hit.",
  intro="""Installing Art Frame TV takes a minute. Making it the screensaver takes one extra step,
because Google TV keeps its own Ambient Mode in the way. This guide covers every route, starting
with the ones that need no computer, and the fixes for the errors that stop people on the ADB route.""",
  sections=[
   ("Which route do you need?", """<p>Install <strong>Art Frame TV</strong> from Google Play on the TV
   (or <a href="/articles/install-app-on-google-tv-from-phone">send it from your phone</a>) and open it once. Then check <strong>Settings → Device Preferences → Screen saver</strong>.</p>
   <ul>
   <li><strong>Art Frame TV is in that list:</strong> select it. You are done.</li>
   <li><strong>Only Ambient screensaver or Ambient mode (most Google TV devices):</strong>
   Google does not let Ambient mode use other apps. Use a launcher (route 1) or ADB (route 2).</li>
   </ul>
   <p>Use <strong>version 1.0.5 or later</strong>. Earlier versions close the screensaver the moment it
   starts, so update from Google Play first.</p>
   <p>You never have to set the screensaver up to use the app. It works fully from its own icon;
   the screensaver is for when you want the frame to appear by itself once the TV goes idle.</p>
   <p>Prefer to have it done for you? <a href="/articles/claude-google-tv-screensaver">Use Claude to run the ADB
   commands</a>.</p>"""),
   ("Route 1: a launcher with Screensaver Override", """<p>No computer, no terminal, and no pairing. Replacement
   launchers such as <strong>Projectivy Launcher</strong> or <strong>FLauncher</strong> add the
   screensaver choice that Google TV hides.</p>
   <ol>
   <li>Install the launcher from Google Play and make it the home screen when asked.</li>
   <li>Open its settings and find <strong>Screensaver Override</strong>.</li>
   <li>Choose <strong>Art Frame TV Screensaver</strong>.</li>
   </ol>
   <p>The trade-off is that you are changing your home screen. If you would rather not, use route 2.</p>""", "launcher"),
   ("Route 2: ADB over Wi-Fi", """<p>ADB is Android's developer tool. You run it once, on a computer that is on the
   same Wi-Fi network as the TV, and the setting then stays on the TV.</p>

   <h3>1. Install ADB on your computer</h3>
   <p>ADB ships in Google's <strong>platform-tools</strong>. Run the line for your system in a terminal<span data-os="win">
   (open <strong>PowerShell</strong> from the Start menu)</span><span data-os="mac"> (open <strong>Terminal</strong>
   from Launchpad or Spotlight)</span>:</p>
   <pre data-os="mac"><code>brew install --cask android-platform-tools</code></pre>
   <pre data-os="win"><code>winget install Google.PlatformTools</code></pre>
   <pre data-os="linux"><code>sudo apt install adb</code></pre>
   <p>Open a <strong>new</strong> terminal window and check it worked:</p>
   <pre><code>adb version</code></pre>
   <p>If you see <code data-os="mac linux">command not found: adb</code><code data-os="win">'adb' is not recognized</code>,
   see the fixes below.</p>
   <p data-os="win"><strong>Windows without winget:</strong> download <em>SDK Platform-Tools for Windows</em> from
   <a href="https://developer.android.com/tools/releases/platform-tools" rel="noopener">developer.android.com/tools/releases/platform-tools</a>,
   right-click the zip and choose <strong>Extract All</strong>, then open the extracted
   <code>platform-tools</code> folder, click its address bar, type <code>powershell</code> and press Enter.
   In that window, put <code>.\\</code> in front of every <code>adb</code> command in this guide, for example
   <code>.\\adb version</code>.</p>

   <h3>2. Turn on Wireless debugging on the TV</h3>
   <p>Go to <strong>Settings → System → About</strong> and click <strong>Android TV OS build</strong>
   seven times. Developer options now appear under <strong>Settings → System</strong>. Open them and
   turn on <strong>Wireless debugging</strong>.</p>

   <h3>3. Pair (once)</h3>
   <p>Wireless debugging will not talk to a computer until the two are paired. On the TV, open
   <strong>Wireless debugging → Pair device with pairing code</strong>. A dialog shows an address with a
   port, and a six-digit code. Keep it open, and on the computer run:</p>
   <pre><code>adb pair 192.168.1.50:37215 123456</code></pre>
   <p>Use <strong>your</strong> address, port and code from the dialog; the numbers above are examples.
   Do not type the angle brackets or placeholder words from other guides. You should see
   <code>Successfully paired</code>. The port and code are temporary: they change every time the dialog opens.</p>

   <h3>4. Connect</h3>
   <p>Close the pairing dialog. The main Wireless debugging screen shows
   <strong>IP address &amp; Port</strong>, a different port from the pairing one. It is not 5555.</p>
   <pre><code>adb connect 192.168.1.50:41234
adb devices</code></pre>
   <p>The device should be listed as <code>device</code>. If the TV asks <strong>Allow debugging?</strong>,
   accept it.</p>

   <h3>5. Set the screensaver</h3>
   <pre><code>adb shell settings put secure screensaver_components team.dsa.artframetv/.service.ArtFrameDreamService
adb shell settings put secure screensaver_enabled 1</code></pre>
   <p>Check that it stuck:</p>
   <pre><code>adb shell settings get secure screensaver_components</code></pre>
   <p>That should print <code>team.dsa.artframetv/.service.ArtFrameDreamService</code>. To see it
   straight away, use <strong>Start now</strong> in your TV's screensaver menu (on Google TV it is
   under <strong>Ambient screensaver</strong>). If Start now does nothing, go to the next section.</p>
   <p>The setting survives restarts. A system update can reset it, in which case run the two
   <code>settings put</code> lines again. To undo it, run
   <code>adb shell settings delete secure screensaver_components</code>.</p>""", "adb"),
   ("If Start now does nothing (TCL and some other brands)", """<p>Some manufacturers add their own gatekeeper that refuses to start any app in the background
   unless it has been given an <strong>auto-start</strong> permission. The screensaver is exactly that:
   the TV starts it for you. TCL TVs do this, and so can others. The signs are that the settings above
   are correct, Start now does nothing, and the screensaver never appears when the TV idles.</p>
   <p>With ADB connected (steps 1 to 4), grant the permission:</p>
   <pre><code>adb shell appops set team.dsa.artframetv AUTO_START allow
adb shell appops get team.dsa.artframetv AUTO_START</code></pre>
   <p>The second command should print <code>AUTO_START: allow</code>. Then press <strong>Start now</strong>
   again. If the TV answers <em>Unknown operation</em>, it has no such permission and this is not your problem.
   Look in the TV's own settings for an <strong>Auto-start</strong> or <strong>App permissions</strong> screen
   and allow Art Frame TV there.</p>
   <p>If you are comfortable reading logs, this confirms the diagnosis. Run
   <code>adb logcat -c</code>, press Start now, then <code data-os="mac linux">adb logcat -d | grep -i "forbid bind"</code><code data-os="win">adb logcat -d | Select-String "forbid bind"</code>.
   A line mentioning <code>Unable to bind dream service</code> means the TV refused to start it.</p>""", "adb"),
   ("When ADB fails", """<h3 data-os="mac linux">command not found: adb</h3>
   <h3 data-os="win">'adb' is not recognized</h3>
   <p>The tools are not on your PATH, or your terminal opened before they were installed. Close
   the terminal, open a new one and try <code>adb version</code> again. Terminals that were already open
   do not notice newly installed commands. <span data-os="win">If a new PowerShell still cannot find it, use the
   manual download above and run <code>.\\adb</code> from inside the <code>platform-tools</code> folder.</span></p>

   <h3 data-os="mac linux">no such file or directory: tv-ip</h3>
   <h3 data-os="win">The '&lt;' operator is reserved for future use</h3>
   <p>You typed a placeholder literally. In many guides <code>&lt;tv-ip&gt;</code> stands for your TV's
   address, and the shell reads the <code>&lt;</code> as a file redirect. Replace the whole thing,
   brackets included, with the address from the TV.</p>

   <h3>error: protocol fault on adb pair</h3>
   <p>The pairing handshake did not complete. Try these in order, and after each one reopen
   <strong>Pair device with pairing code</strong> on the TV so you have a fresh port and code, because each
   code works for one attempt only:</p>
   <ol>
   <li><strong>Use the pairing port.</strong> It is the one in the pairing dialog, not the one on the main
   Wireless debugging screen. Type it straight after the address, then the code when asked.</li>
   <li><strong>Restart the ADB server.</strong> A stale background process is the most common cause. Run
   <pre><code>adb kill-server</code></pre> then pair again. The server restarts by itself.</li>
   <li><strong>Keep the TV awake.</strong> If the dialog closes or the screen sleeps, the code is gone.</li>
   <li><strong>Security software.</strong> If it still fails while <code data-os="mac linux">nc -z</code><code data-os="win">Test-NetConnection</code> reaches the port<span data-os="win"> (it says <code>True</code>)</span>, use the relay in the section below.</li>
   </ol>
   <p>A wrong <em>code</em> usually reports a plain failure to pair instead.</p>

   <h3>failed to connect … No route to host</h3>
   <p>Despite the wording, this is rarely a real routing problem, especially if the TV answers
   <code>ping</code>. Work through these in order:</p>
   <ol>
   <li><strong>Not paired yet.</strong> Do step 3 first. Connecting an unpaired computer fails.</li>
   <li><strong>Stale port.</strong> The connect port changes whenever Wireless debugging is switched off and
   on, and sometimes after a restart. Read it again from the TV.</li>
   <li><strong>Different network.</strong> The computer and TV must be on the same network. Guest Wi-Fi and
   some mesh systems isolate devices from each other.</li>
   <li><strong>Security software.</strong> See below.</li>
   </ol>

   <h3>Security software blocks only ADB</h3>
   <p>Some VPNs and antivirus suites filter network traffic per application. They can block
   <code>adb</code> while <code>ping</code> and everything else works. You can tell it is happening if a
   plain connection to the TV's port succeeds but ADB fails:</p>
   <pre data-os="mac linux"><code>nc -z -v 192.168.1.50 41234
adb connect 192.168.1.50:41234</code></pre>
   <pre data-os="win"><code>Test-NetConnection 192.168.1.50 -Port 41234
adb connect 192.168.1.50:41234</code></pre>
   <p>If the first check succeeds (<span data-os="mac linux"><code>nc</code> says <em>succeeded</em></span><span data-os="win">Windows shows
   <code>TcpTestSucceeded : True</code></span>) and ADB says <em>No route to host</em> or <em>cannot connect</em>,
   the network is fine and something is filtering ADB.<span data-os="win"> On Windows that is usually a third-party antivirus
   or VPN rather than Windows Defender Firewall; if Defender asks whether to let <code>adb.exe</code>
   through, allow it on <strong>Private networks</strong>.</span> Pausing the filter works, but the filter is often a system extension
   that keeps running after you disconnect a VPN, so it may need to be switched off in the security
   software itself. If you would rather leave it on, forward the ports through Python, which these filters
   normally allow. Save this as <code>relay.py</code>:</p>
   <pre><code>import socket, sys, threading

host = sys.argv[1]

def pipe(src, dst):
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError:
        pass
    finally:
        for s in (src, dst):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

def serve(local, remote):
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", local))
    srv.listen(8)
    while True:
        client, _ = srv.accept()
        try:
            upstream = socket.create_connection((host, remote), 5)
        except OSError:
            client.close()
            continue
        threading.Thread(target=pipe, args=(client, upstream), daemon=True).start()
        threading.Thread(target=pipe, args=(upstream, client), daemon=True).start()

for pair in sys.argv[2:]:
    local, remote = map(int, pair.split(":"))
    threading.Thread(target=serve, args=(local, remote), daemon=True).start()
threading.Event().wait()</code></pre>
   <p>You need Python 3 for this <span data-os="win">(install it from the Microsoft Store or python.org, and tick
   <em>Add python.exe to PATH</em>)</span><span data-os="mac linux">(it is already installed on most Macs and Linux systems; check with <code>python3 --version</code>)</span>. Run the script with the TV's address, then one <code>local:remote</code>
   pair for the pairing port and one for the connect port, and leave it running:</p>
   <pre data-os="mac linux"><code>python3 relay.py 192.168.1.50 55001:37215 55002:41234</code></pre>
   <pre data-os="win"><code>py relay.py 192.168.1.50 55001:37215 55002:41234</code></pre>
   <p>In a second terminal, use <code>127.0.0.1</code> and the local ports in place of the TV's address:</p>
   <pre><code>adb pair 127.0.0.1:55001 123456
adb connect 127.0.0.1:55002</code></pre>
   <p>Everything from step 5 then works as normal. Stop the script with Ctrl+C when you are done.</p>""", "adb"),
  ],
  faq=[
   ("Do I have to set Art Frame TV as the screensaver?",
    "No. The app works fully from its own icon. The screensaver only matters if you want the frame to appear by itself when the TV goes idle."),
   ("What is the easiest way to set it as the screensaver on Google TV?",
    "A launcher with a screensaver override, such as Projectivy Launcher or FLauncher. Install it, open Screensaver Override in its settings and choose Art Frame TV Screensaver. It needs no computer."),
   ("Why does adb connect say No route to host?",
    "Usually because the computer has not been paired with the TV yet, the Wireless debugging port has changed, or security software is blocking ADB specifically. It is rarely a genuine network fault."),
   ("Why does adb pair say protocol fault?",
    "You almost certainly used the wrong port. adb pair needs the port shown in the Pair device with pairing code dialog, which is different from the port on the main Wireless debugging screen, and it changes every time the dialog opens."),
   ("Is port 5555 right for Wireless debugging?",
    "No. Wireless debugging on Android 11 and later uses a random port for pairing and another random port for connecting. Port 5555 belongs to the older USB-then-tcpip method."),
   ("Why does Start now do nothing on my TCL TV?",
    "TCL's auto-start manager blocks apps from starting in the background unless they have the AUTO_START permission. Connect with ADB and run adb shell appops set team.dsa.artframetv AUTO_START allow, then press Start now again."),
   ("Does it need root, and can I undo it?",
    "It does not need root. The command only writes a normal secure setting. To undo it, run adb shell settings delete secure screensaver_components, or choose another screensaver in the TV's settings."),
  ]),
 dict(
  slug="google-photos-on-tv",
  kw="google tv screensaver photos", vol=90, kd=27,
  updated="2026-12-31",
  title="Google Photos screensaver on Google TV: set up and fix",
  desc="Put your own Google Photos on your TV: Settings > System > Ambient screensaver > Source. Pick albums, and fix photos that do not show up.",
  intro="""<strong>To show your Google Photos on a Google TV, go to Settings → System → Ambient screensaver → Settings → Source and choose Google Photos.</strong> Then pick the albums you want. If your photos do not appear, the fixes are below.""",
  sections=[
   ("Setting it up", """<p>On the Google TV home screen go to <strong>Settings → System →
   Ambient screensaver → Settings → Source</strong>. Choose <strong>Google Photos</strong> and confirm it is you, with the
   alert on your phone or your Google Account PIN.</p>
   <p>To narrow it down, pick <strong>albums</strong> and select the ones you want. Creating an album
   specifically for the TV is worth the two minutes — it is the only reliable way to control exactly
   what the room sees.</p>"""),
   ("When photos don't show up", """<p>Four causes account for nearly all of it.</p>
   <ul>
     <li><strong>Wrong account.</strong> The TV uses the account signed in to Google TV, not
     necessarily the one that owns the album. Check under Settings → Accounts &amp; Sign In.</li>
     <li><strong>The album is shared, not owned.</strong> Shared albums do not always appear in the
     picker. Copy the photos into an album you own.</li>
     <li><strong>A TV-level setting overrides it.</strong> Several manufacturers ship their own
     backdrop or art mode that takes precedence. If your choices in Ambient mode have no effect,
     look for a separate screensaver setting in the manufacturer's menu.</li>
     <li><strong>Not enough recent photos.</strong> Some builds filter to recent items and will look
     empty if the album is all older uploads.</li>
   </ul>"""),
   ("Why it stays online-only", """<p>Ambient Mode streams from Google Photos. If the TV loses its
   connection, the screensaver falls back to Google's own images or shows nothing. Apps that
   download your selection to the TV first — including Art Frame TV — keep working offline, which
   matters more than it sounds if your TV is on a congested network.</p>"""),
   ("Picking photos that actually look good on a TV", """<p>A television is a landscape panel, so
   portrait photos get pillarboxed or cropped. Favour landscape shots. Avoid anything with small
   text. And drop the TV's backlight: photos shot in daylight look harsh at the brightness most
   sets ship with.</p>"""),
  ],
  faq=[
   ("How do I add photos to the Google TV screensaver?",
    "Settings → System → Ambient screensaver → Settings → Source → Google Photos, then confirm it is you and choose which albums to use."),
   ("Why is my Google TV screensaver not showing my Google Photos?",
    "Usually the TV is signed in to a different Google account, the album is shared rather than owned, or the manufacturer's own backdrop setting is overriding Ambient mode."),
   ("Can I show only one album on the TV screensaver?",
    "Yes. In Ambient mode, choose Google Photos then select specific albums. Making an album just for the TV is the most reliable way to control what appears."),
   ("Do Google Photos screensavers work offline?",
    "No. Ambient Mode streams the images, so it needs a connection. Apps that download your chosen photos to the TV first keep working without one."),
  ]),
 dict(
  slug="free-art-for-frame-tv",
  kw="frame tv artwork", vol=3600, kd=0,
  updated="2026-12-04",
  title="Frame TV artwork: free art for the Samsung Frame and any TV",
  desc="Where to get Samsung Frame TV art: free public-domain artwork, the Art Store and paid prints compared, how to upload it, and how to show it on any TV.",
  intro="""Frame TV artwork does not have to come from Samsung's Art Store, which is a
subscription. Millions of works are in the public domain and available as high-resolution files from
museums that paid to digitise them, and nothing stops you putting those on a television, a Samsung
Frame or otherwise. This guide covers where to find art for a Samsung Frame TV, how to get it on the
screen, and how to do the same on any other TV.""",
  sections=[
   ("Where Frame TV artwork comes from", """<div class="table-wrap"><table>
     <thead><tr><th>Source</th><th>Cost</th><th>Good for</th></tr></thead>
     <tbody>
     <tr><td>Samsung Art Store</td><td>Monthly subscription</td><td>Curated, ready-sized art on a Samsung Frame only</td></tr>
     <tr><td>Independent print shops (Etsy and artists' own sites)</td><td>A few dollars per image</td><td>Modern and seasonal Frame TV art, pre-cropped to 16:9</td></tr>
     <tr><td>Museum open-access collections</td><td>Free</td><td>Old masters and classic paintings at very high resolution</td></tr>
     <tr><td>Your own photos</td><td>Free</td><td>Family pictures, framed like prints</td></tr>
     </tbody></table></div>
   <p>The free sources cover most of what people actually hang. The paid ones mostly save you the
   cropping and sizing, which is covered below. If the Art Store is the only reason you pay Samsung
   every month, see <a href="/articles/samsung-art-store-alternative">alternatives to the Samsung
   Art Store</a>.</p>"""),
   ("What 'public domain' actually means here", """<p>A work is in the public domain when its
   copyright has expired — in most of the world, the author's life plus 70 years. For paintings that
   generally means anything before roughly the 1900s is free to use. The museum's <em>photograph</em>
   of the painting is a separate question, but major institutions have explicitly released their
   scans: the Met, Rijksmuseum, Art Institute of Chicago and Getty all publish open-access images
   precisely so people can use them.</p>"""),
   ("Free Frame TV art: the sources worth using", """<ul>
     <li><strong>Wikimedia Commons</strong> — the broadest collection, and where most other sites
     source from. Search the work, then take the largest resolution offered.</li>
     <li><strong>The Met's Open Access collection</strong> — roughly 490,000 images released under
     Creative Commons Zero.</li>
     <li><strong>Rijksmuseum Rijksstudio</strong> — very high resolution Dutch Golden Age work, free
     to download.</li>
     <li><strong>Art Institute of Chicago</strong> — a clean public API and open-access images.</li>
     <li><strong>Getty Open Content</strong> — paintings, drawings and photography.</li>
     <li><strong>NASA image library</strong> — not art exactly, but free of copyright and
     spectacular on a large panel.</li>
   </ul>"""),
   ("Sizing Samsung Frame TV art: resolution and aspect ratio", """<p>A 4K panel is 3840×2160. Anything smaller gets upscaled,
   and brush texture is the first thing to go. Aim for at least 1920 pixels on the long edge, and
   prefer 3840 where the museum offers it.</p>
   <p>Aspect ratio is the harder problem. Almost no painting is 16:9. You have three options: crop
   it (and lose composition), stretch it (never do this), or <strong>mat it</strong> — put the
   painting inside a border so the full work is visible and the leftover screen becomes mount board.
   Matting is what a real framer does, and it is the only one of the three that does not damage the
   picture.</p>"""),
   ("How to put art on a Samsung Frame TV", """<ol>
     <li><strong>From your phone.</strong> Save the images, open the SmartThings app, select the
     Frame, open Art Mode and add them from your gallery. This is the easiest route for most people.</li>
     <li><strong>From a USB stick.</strong> Copy the files to a USB drive, plug it into the Frame and
     import them from the Art Mode menu.</li>
     <li><strong>From the Art Store.</strong> Samsung's own catalogue, included with the subscription,
     already sized for the screen.</li>
   </ol>
   <p>For your own uploads, the Frame lets you choose a mat style and colour per image and group them
   into a collection that rotates on a timer. Images at 3840×2160 avoid any extra cropping. None of
   this needs the subscription: Samsung Frame TV art you download yourself displays the same way.</p>"""),
   ("Seasonal and Christmas Frame TV art", """<p>Seasonal art is the most-bought category in
   the print shops, and the easiest to source free: winter landscapes, snow scenes and nativity
   paintings from the 1600s to the 1800s are all public domain. For twelve free festive paintings
   and where to download them, see <a href="/articles/christmas-frame-tv-art">free Christmas Frame TV
   art</a>; for a ready-made Christmas gallery, see <a href="/articles/christmas-art-for-tv">Christmas
   art for your TV</a>.</p>"""),
   ("Displaying Frame TV artwork without a Frame TV", """<p>None of this needs Samsung hardware. Any Google TV or
   Android TV can display the same files — the difference is that The Frame has a matte anti-glare
   panel and a physical bezel, while a standard TV is glossy and black-rimmed. You can close most of
   that gap in software by matting the image and dropping the backlight to 25–35%, which is the
   single biggest factor in whether a screen reads as a print.</p>
   <p><a href="/">Art Frame TV</a> does exactly this on Google TV and Android TV: it mats the image
   with a real bevelled passe-partout, and ships 30 images including seven public-domain
   masterworks, free, with no subscription. To go further and put a physical frame around an
   ordinary TV, see the <a href="/articles/diy-frame-tv">DIY Frame TV guide</a>.</p>"""),
  ],
  faq=[
   ("Where can I get Frame TV artwork?",
    "From the Samsung Art Store (a subscription), independent print shops that sell images pre-sized for the Frame, or free from museum open-access collections such as the Met, the Rijksmuseum and Wikimedia Commons. Your own photos work too."),
   ("What is the best art for a Samsung Frame TV?",
    "Paintings with mid to dark tones read most like a real print: landscapes, still lifes and Impressionist work. Very bright, high-contrast images give the game away. Show them in a mat, with the brightness turned down."),
   ("How do I upload my own art to a Samsung Frame TV?",
    "Save the images to your phone, open the SmartThings app, select the Frame, go to Art Mode and add them from your gallery. You can also import from a USB stick."),
   ("Is there free art for the Samsung Frame TV?",
    "Yes. The Art Store is a paid subscription, but public-domain works from Wikimedia Commons, the Met, the Rijksmuseum, the Art Institute of Chicago and Getty are free to download and display, and the Frame can show your own uploads."),
   ("What resolution should Frame TV art be?",
    "At least 1920 pixels on the long edge, ideally 3840 for a 4K panel. Below that the upscaler softens brush texture noticeably."),
   ("Can I use public domain paintings on my TV legally?",
    "Yes, where copyright has expired — generally the author's life plus 70 years. Major museums including the Met and the Rijksmuseum also release their photographs of those works under open-access terms."),
   ("Do I need a Samsung Frame TV to display art?",
    "No. Any Google TV or Android TV can display the same images. The Frame's advantages are a matte anti-glare panel and a physical bezel; the software side can be matched by matting the image and lowering the backlight."),
  ]),
 dict(
  slug="tv-as-digital-photo-frame",
  kw="tv as a picture frame", vol=33100, kd=22,
  updated="2026-12-04",
  title="TV as a picture frame: make any TV look like framed art",
  desc="How to use any smart TV as a picture frame: four ways to show photos and art, the settings that make a screen look like a print, and how to frame it.",
  intro="""Using your TV as a picture frame makes more sense than buying a digital photo frame.
A television is bigger, it is already on the wall, and it is already paid for. What stops it looking
like a framed picture is usually brightness and framing, not resolution.""",
  sections=[
   ("Four ways to use a TV as a picture frame", """<ol>
     <li><strong>The TV's built-in ambient mode.</strong> Easiest, no installation. Google TV and
     most manufacturer skins have one. Limited to the sources the maker allows, and generally
     requires a connection.</li>
     <li><strong>A dedicated app.</strong> Full control over framing, interval and sources, and it
     can store images locally so it works offline. Needs a one-off setup.</li>
     <li><strong>A USB stick.</strong> Most TVs will run a slideshow from a USB drive with no network
     at all. Crude, no matting, but completely private and offline.</li>
     <li><strong>Casting from a phone.</strong> Fine for showing someone holiday photos; useless as a
     permanent frame, since it ties up the phone.</li>
   </ol>"""),
   ("The settings that matter more than the app", """<p>This is where most setups fail. A TV is
   lit from behind and ships configured to look bright in a showroom. Real artwork and real prints
   reflect light, they do not emit it.</p>
   <ul>
     <li><strong>Backlight 25–35%.</strong> The single biggest change. A dim screen reads as paper.</li>
     <li><strong>Picture mode: Warm, or Filmmaker Mode.</strong> Kills the blue cast that makes a
     screen look like a screen.</li>
     <li><strong>Reduce contrast slightly.</strong> Lowers digital glare.</li>
     <li><strong>Turn off motion smoothing.</strong> Irrelevant for still images but it sometimes
     introduces artefacts on slow pans.</li>
   </ul>"""),
   ("Framing, and why letterboxing ruins it", """<p>Photographs are usually 3:2 or 4:3. Televisions
   are 16:9. Something has to give. Filling the screen crops the picture; fitting it leaves black
   bars, which reads unmistakably as "a screen showing an image".</p>
   <p>The third option is to treat the leftover area as mount board rather than dead space — a
   passe-partout, the way a framer would. A bevelled mat with a visible cut edge, slightly wider at
   the bottom than the top, is what makes the eye read "framed print" instead of "letterbox".</p>"""),
   ("Adding a real frame around the TV", """<p>The picture on screen does most of the work, but a
   physical frame finishes it. Clip-on and magnetic bezels are sold for most TV sizes, and a
   wall-mounted TV sitting flush against the wall reads far more like a picture than one on a stand.
   Hide the cables, too: a black wire running down the wall gives the game away faster than the screen
   does. The <a href="/articles/diy-frame-tv">DIY Frame TV guide</a> covers bezels, mounts and cable
   routing.</p>
   <p>This is the same effect Samsung sells as The Frame, and Hisense and TCL now sell as their own
   art TVs. You do not need a new television to get it. The
   <a href="/articles/samsung-frame-tv-alternative">Samsung Frame TV alternatives</a> compare the
   options, from buying an art TV to adding an app to the TV you have.</p>"""),
   ("Burn-in, if you have an OLED", """<p>A static image held for hours is the one thing OLED panels
   genuinely dislike. Any app you use for this should either move the image slightly over time or
   change it often enough that no edge sits on the same pixels. Combined with a low backlight — which
   you want anyway — the risk is small.</p>"""),
  ],
  faq=[
   ("Can I use my TV as a picture frame?",
    "Yes. Most smart TVs can show photos or art when idle, through an ambient mode, a picture frame app or a USB slideshow. Lower the backlight and mat the image, and it reads as a framed print."),
   ("Do I need a Samsung Frame TV to use my TV as a picture frame?",
    "No. The Frame does it out of the box, but any Google TV or Android TV can do the same with an art app, and a clip-on bezel adds the physical frame."),
   ("Can I use my LG TV as a photo frame?",
    "Yes. Any smart TV that can run a photo app or screensaver can show photos, though LG webOS lacks Google TV's Ambient mode, so check what your model offers."),
   ("Can I use my Samsung TV as a photo frame?",
    "Yes. Samsung TVs have their own ambient and gallery features, and The Frame has a dedicated art mode. Other Samsung models vary."),
   ("Can I use my smart TV as a digital picture frame?",
    "Yes. Use the TV's built-in ambient mode, a dedicated photo frame app, or a USB slideshow. The app route gives the most control and can work offline."),
   ("What is the best TV setting for displaying photos?",
    "Drop the backlight to 25–35%, set the picture mode to Warm or Filmmaker Mode, and reduce contrast slightly. Real artwork does not emit light, and lowering brightness is what completes the illusion."),
   ("Will displaying a photo for hours burn my OLED TV?",
    "It is the main risk with static images. Use an app that drifts the image slightly or changes it regularly, and keep the backlight low. Both together make burn-in unlikely."),
   ("How do I stop black bars around photos on my TV?",
    "Either crop to 16:9 and lose part of the composition, or mat the image so the leftover screen becomes a deliberate mount board instead of a black bar."),
  ]),
 dict(
  slug="what-is-a-passe-partout",
  kw="passe partout matting", vol=90, kd=0,
  title="What is a passe-partout? Mat board, bevels and the 18% rule",
  desc="What a passe-partout is, why the bevel is cut at 45 degrees, and why framers make the bottom border wider than the top.",
  intro="""A passe-partout — mat, matboard, mount — is the card border between a picture and its
frame. It looks like decoration. It is actually doing three jobs, and the details that make it work
are small enough that most people never consciously notice them.""",
  sections=[
   ("What it is for", """<p>Three things, in order of how old the reason is.</p>
   <ul>
     <li><strong>It keeps the artwork off the glass.</strong> Paper touching glass traps moisture and
     eventually sticks. The mat's thickness is an air gap.</li>
     <li><strong>It gives the image somewhere to end.</strong> A picture that runs to the frame feels
     cramped; the border is visual breathing room.</li>
     <li><strong>It makes a small picture look deliberate.</strong> A wide mat around a modest print
     reads as a decision rather than a shortage of wall.</li>
   </ul>"""),
   ("The bevel", """<p>Mat board is typically 1.4mm thick, and the window is not cut straight down —
   it is cut at <strong>45 degrees</strong>. That exposes the board's inner core, which is usually
   white or cream even when the surface is coloured.</p>
   <p>That thin angled edge catches light along the top and left, and falls into shadow at the bottom
   and right. It is a tiny detail, perhaps a millimetre and a half wide, and it is the single
   strongest cue your eye uses to decide that something is matted rather than simply cropped. A
   straight cut looks flat. A bevel looks cut.</p>"""),
   ("The 18% rule", """<p>Here is the part that surprises people: a well-cut mat is not symmetrical.
   The bottom border is wider than the top and sides, conventionally by around 15–20%.</p>
   <p>The reason is that optical centre and geometric centre are not the same place. A picture
   centred by measurement appears to sit low in its frame, because we read the bottom edge as the
   base of the object. Making the bottom border wider pushes the image up slightly, and it then
   looks centred. Frames hung above eye level exaggerate the effect, which is why gallery framing
   leans on the convention harder than high-street framing does.</p>"""),
   ("Colour, and why it is nearly always off-white", """<p>Conservation mat board comes in hundreds
   of colours and professional framers use perhaps six. Warm white, eggshell, antique cream, charcoal,
   a muted sage, a greyed blue. The reason is that the mat is not meant to be seen — it is meant to
   separate the picture from the wall. A saturated colour competes with the artwork and dates badly.
   Off-whites do neither.</p>
   <p>Acid-free matters too, for anything you care about. Ordinary cardboard yellows and burns a
   brown line into the paper it touches within a decade or two.</p>"""),
   ("Doing it on a screen", """<p>All of the above is why a television showing a photograph
   edge-to-edge does not look like a framed print, no matter how good the panel is. There is no
   border, no bevel, no depth. <a href="/">Art Frame TV</a> rebuilds these in software for Google TV
   and Android TV — a 45° bevelled core, bottom-weighted borders, and the depth shadow the mat's
   thickness casts onto the print beneath it.</p>"""),
  ],
  faq=[
   ("What is a passe-partout in framing?",
    "A passe-partout is the card border placed between artwork and the frame — also called a mat, matboard or mount. It holds the artwork off the glass, gives the image visual breathing room, and makes a small picture look deliberate."),
   ("Why is mat board cut at an angle?",
    "The 45-degree bevel exposes the board's pale inner core, which catches light along the top and left and falls into shadow at the bottom and right. That thin lit edge is the main visual cue that a picture is matted rather than cropped."),
   ("Why is the bottom of a mat wider than the top?",
    "Because optical centre sits slightly above geometric centre. A mat with equal borders makes the picture look like it is sliding downward, so framers make the bottom border roughly 15–20% wider."),
   ("What colour should a passe-partout be?",
    "Almost always an off-white — warm white, eggshell or cream — or a deep neutral. The mat's job is to separate picture from wall, not to be noticed, and saturated colours compete with the artwork."),
  ]),
 dict(
  slug="art-mode-without-a-frame-tv",
  kw="art mode tv", vol=260, kd=12,
  updated="2026-12-04",
  title="Art mode without a Frame TV: how to get it",
  desc="What Samsung's The Frame actually gives you, which parts are hardware and which are software, and how close an ordinary Google TV can get.",
  intro="""The Frame made art mode mainstream, and it is a genuinely good product. But a lot of
what people are paying for is software, and software is the part you can replicate on a TV you
already own. Here is an honest split.""",
  sections=[
   ("What is genuinely hardware", """<ul>
     <li><strong>The matte anti-glare panel.</strong> This is the real differentiator and it cannot be
     replicated in software. A glossy screen reflects the room; a matte one scatters that reflection
     the way paper does.</li>
     <li><strong>The physical bezel.</strong> Magnetic wooden frames that clip over the edge. Third
     parties sell these for other TVs too, from around $100.</li>
     <li><strong>The flush wall mount.</strong> The Frame sits almost flat against the wall. A
     standard slim mount gets reasonably close.</li>
     <li><strong>The brightness and motion sensor.</strong> Dims to suit the room and turns off when
     nobody is there. Some non-Samsung sets have equivalents. Our
     <a href="/articles/samsung-frame-tv-art-mode">Samsung Frame Art Mode guide</a> covers these settings.</li>
   </ul>"""),
   ("What is just software", """<ul>
     <li><strong>Displaying art when idle.</strong> Every Google TV can do this.</li>
     <li><strong>The art library.</strong> Samsung's <a href="/articles/samsung-art-store-alternative">Art Store</a> is a subscription. The public-domain
     works inside it are free elsewhere — see our guide to
     <a href="/articles/free-art-for-frame-tv">finding free art</a>.</li>
     <li><strong>Mats and frame styles.</strong> Entirely a rendering choice. This is the part that
     makes the biggest visual difference and it costs nothing to do well.</li>
   </ul>"""),
   ("Getting an ordinary TV close", """<p>In rough order of effect:</p>
   <ol>
     <li><strong>Drop the backlight to 25–35%</strong> and set picture mode to Warm or Filmmaker
     Mode. This is most of the gap, and it is free.</li>
     <li><strong>Mat the image</strong> rather than filling the screen or letterboxing it. A bevelled
     border with a bottom weight is what reads as "framed".</li>
     <li><strong>Consider a stick-on bezel</strong> if the black plastic rim bothers you. The
     <a href="/articles/diy-frame-tv">DIY Frame TV guide</a> covers bezels, mounts and cables.</li>
     <li><strong>Mind the glare.</strong> You cannot make a glossy panel matte, so place the TV
     where it is not facing a window.</li>
   </ol>
   <p>What you will not match is the panel finish in a bright room. If your TV lives opposite a large
   window in daylight, that is the one case where The Frame's hardware genuinely earns its price.</p>"""),
  ],
  faq=[
   ("Can I get art mode on a TV that isn't a Samsung Frame?",
    "Yes, for the software side. Any Google TV or Android TV can display art when idle, with mats and frame styles. What you cannot replicate is The Frame's matte anti-glare panel."),
   ("Is the Samsung Art Store worth it?",
    "It is a convenience subscription. The public-domain works it includes are available free from museum open-access collections, and the Frame will display your own uploads at no cost."),
   ("What makes a TV look like a real framed picture?",
    "Lowering the backlight to 25-35% and setting a warm picture mode does most of it. After that, matting the image with a bevelled border rather than filling or letterboxing the screen."),
   ("Do I need a special TV to display art?",
    "No. The main hardware advantage of an art TV is a matte anti-glare panel, which matters most in a bright room. Everything else is software or a clip-on bezel."),
  ]),
 dict(
  slug="samsung-frame-tv-alternative",
  kw="samsung frame tv alternative", vol=170, kd=4,
  updated="2026-12-04",
  title="Samsung Frame TV alternatives, one of them free",
  desc="Three ways to get a Frame-style art display without buying The Frame: a clip-on bezel, an art-mode app on Google TV, or both. What each costs and what you give up.",
  intro="""The Frame is a good product with a price to match. If what you want is a television that
looks like a framed print when it is idle, you have three realistic alternatives, and one of them
costs nothing. Here is how they compare, including the one thing none of them can fix.""",
  sections=[
   ("The short answer", """<p>If you already own a Google TV or Android TV, the cheapest alternative to a
   Frame TV is an app that frames your photos and art on the idle screen. Add a clip-on bezel if the
   black plastic rim bothers you. You will not match The Frame's matte anti-glare panel, which only
   matters in a bright room.</p>"""),
   ("Option 1: an art-mode app on a Google TV or Android TV", """<p>The software side of art mode, which is
   most of what people notice, runs on any Google TV. An app such as
   <a href="https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer=utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Darticle">Art Frame TV</a> mounts
   your Google Photos or public-domain art inside a rendered frame and passe-partout mat and runs it as
   the screensaver. It is free, with no account and no ads.</p>
   <p><strong>What you give up:</strong> the brightness and motion sensor, and the matte panel.</p>"""),
   ("Option 2: a clip-on bezel", """<p>Third parties sell magnetic or snap-on wooden bezels that fit
   popular TV sizes, typically from around $100. This changes how the TV looks when it is off as well as
   when it is showing art, which software cannot do. Pair it with Option 1 for the closest overall match.</p>"""),
   ("Option 3: a different art-first TV", """<p>Other makers sell lifestyle TVs with art modes and
   matte-style panels, such as the <a href="/articles/hisense-canvas-tv-vs-frame-tv">Hisense CanvasTV</a> and
   <a href="/articles/tcl-nxtframe-vs-frame-tv">TCL NXTFRAME</a>. These close the hardware gap but cost more than a
   standard TV, so they only make sense if you are buying a new set anyway. Not sure? Read
   <a href="/articles/is-the-frame-tv-worth-it">whether The Frame is worth it</a>.</p>"""),
   ("What no alternative fixes", """<p>A glossy panel reflects the room. If your TV faces a large window,
   no software setting changes that, and it is the one case where The Frame's panel earns its price.
   Everywhere else, lower the backlight to 25-35%, use a warm picture mode, and mat the image. Our guide to
   <a href="/articles/art-mode-without-a-frame-tv">art mode without buying a Frame TV</a> walks
   through each step.</p>"""),
  ],
  faq=[
   ("What is the best Samsung Frame TV alternative?",
    "For most people, an art-mode app on a TV they already own, optionally with a clip-on bezel. It costs little or nothing, and the main thing you lose is the matte anti-glare panel."),
   ("Can I make a normal TV look like a Frame TV?",
    "Mostly. Lower the backlight, use a warm picture mode, and display art inside a matted frame rather than full screen. A clip-on bezel completes the look when the TV is off."),
   ("Is there a free alternative to the Samsung Art Store?",
    "Yes. Many museums publish public-domain works free to use, and an art-mode app can display them. See our guide to free art for Frame-style TVs."),
   ("Do alternatives work on Google TV?",
    "Yes. Art Frame TV runs on Google TV and Android TV, and works as the screensaver or from the app."),
  ]),
 dict(
  slug="google-tv-ambient-mode",
  kw="how to change ambient screensaver google tv", vol=140, kd=6,
  updated="2026-12-31",
  title="Google TV ambient mode: change the screensaver or turn it off",
  desc="Find ambient mode on Google TV: Settings > System > Ambient screensaver. Change the pictures, clock and timing, or turn the screensaver off.",
  intro="""<strong>Google TV ambient mode settings are under Settings → System → Ambient screensaver.</strong>
To change the pictures, choose <strong>Settings → Source</strong>, then Google Photos, Art gallery or Custom AI Art.
Jump to <a href="#change-the-screensaver-in-5-steps">the five steps</a>,
<a href="#slideshow-speed-clock-and-weather">speed, clock and weather</a> or
<a href="#turn-off-the-ambient-screensaver">how to turn it off</a>.""",
  sections=[
   ("Change the screensaver in 5 steps", """<ol>
     <li>On the Google TV home screen, open <strong>Settings</strong>.</li>
     <li>Select <strong>System</strong>.</li>
     <li>Select <strong>Ambient screensaver</strong>.</li>
     <li>Select <strong>Settings</strong>, then <strong>Source</strong>.</li>
     <li>Choose Google Photos, Art gallery or Custom AI Art.</li>
   </ol>
   <p>On a TCL Google TV running Android TV OS 14, checked in December 2026, the menu is called
   <strong>Ambient screensaver</strong>. Google's help pages and some software versions call it
   <strong>Ambient mode</strong>. Names can also differ between TV makers.</p>"""),
   ("Which screensaver source to choose", """<div class="table-wrap"><table>
     <thead><tr><th>Source</th><th>What you see</th><th>Choose it if</th></tr></thead>
     <tbody>
       <tr><td><strong>Google Photos</strong></td><td>Albums from your Google Account</td><td>You want family and holiday photos</td></tr>
       <tr><td><strong>Art gallery</strong></td><td>Featured photos, fine art and more, picked by Google</td><td>You want something good with no setup</td></tr>
       <tr><td><strong>Custom AI Art</strong></td><td>Images made with generative AI from your description</td><td>You want something nobody else has</td></tr>
     </tbody>
   </table></div>"""),
   ("Show your Google Photos", """<ol>
     <li>Go to <strong>Settings → System → Ambient screensaver → Settings → Source → Google Photos</strong>.</li>
     <li>Confirm it is you, with the alert on your phone or your Google Account PIN.</li>
     <li>Select the albums you want, then <strong>Confirm</strong>.</li>
   </ol>
   <p>Shared albums can be hidden by your Google Photos privacy settings. If the pictures never appear, see
   <a href="/articles/google-photos-on-tv">Google Photos not showing on the TV</a>.</p>"""),
   ("Create a Custom AI Art screensaver", """<ol>
     <li>Go to <strong>Settings → System → Ambient screensaver → Custom AI Art → Create new</strong>.</li>
     <li>Choose <strong>Describe your idea</strong> (type it, or hold the microphone button and say it),
     <strong>Inspire me</strong> or one of the suggested templates.</li>
     <li>Pick <strong>Set all as screensaver</strong>.</li>
   </ol>
   <p>To remove images later, open <strong>Manage images</strong>, select them and choose
   <strong>Delete</strong>.</p>"""),
   ("Slideshow speed, clock and weather", """<p>While the screensaver is running, press the
   <strong>down arrow</strong> on the remote to open its settings. You can change:</p>
   <ul>
     <li><strong>Slideshow speed</strong>: how long each photo stays on screen.</li>
     <li><strong>Slideshow style</strong> (Google Photos): <em>Dynamic</em>, with animations and collages on
     eligible devices with at least 2 GB of RAM, or <em>Basic</em>, one full-screen image.</li>
     <li><strong>On-screen info</strong>: time, weather in °C, °F or both, photo attribution and device
     info.</li>
   </ul>"""),
   ("Chromecast and Android TV", """<h3>Chromecast and Chromecast Ultra</h3>
   <p>These have no on-screen settings menu, so use your phone. Open the <strong>Google Home</strong> app,
   touch and hold your Chromecast, tap <strong>Settings</strong>, then <strong>Ambient mode</strong>.
   Chromecast with Google TV and Google TV Streamer use the TV steps at the top of this page.</p>
   <h3>Android TV</h3>
   <p>On the TV, go to <strong>Settings → Device Preferences → Screen saver</strong> and pick one. You can
   also open your TV in the Google Home app and choose <strong>Settings → Ambient mode</strong>. Options
   vary by manufacturer.</p>"""),
   ("Turn off the ambient screensaver", """<p>Google's help pages for Google TV list no off switch and no
   start-delay setting, and Google says the Chromecast ambient screensaver cannot be turned off. Check the
   Ambient screensaver screen first, because some TV makers add their own timer or Off option.</p>
   <p>If yours has none, a common workaround is <strong>Stay awake</strong>:</p>
   <ol>
     <li>Go to <strong>Settings → System → About</strong> and press OK on <strong>Android TV OS
     build</strong> seven times to unlock Developer options.</li>
     <li>Go to <strong>Settings → System → Developer options</strong> and turn on <strong>Stay
     awake</strong>.</li>
   </ol>
   <p>The trade-off: the screen no longer goes idle by itself, so a paused picture can sit there for hours.
   That wastes power and risks burn-in on OLED panels. Turn the TV off when you are done.</p>
   <p>On Android TV, open <strong>Screen saver → When to start</strong> and choose the longest delay, or
   Never where it is offered.</p>"""),
   ("Use a screensaver that is not in the list", """<p>Third-party apps do not appear under Source on Google
   TV, even when they are installed correctly. A launcher with a screensaver override, or a one-time ADB
   command, gets around that. See
   <a href="/articles/google-tv-screensaver">how to set a custom screensaver on Google TV</a>.</p>
   <p>If you want framed art, <a href="/articles/set-up-art-frame-tv">set up Art Frame TV as your
   screensaver</a>. It is our app: free, with optional one-time purchases.</p>"""),
  ],
  faq=[
   ("Where are the ambient mode settings on Google TV?",
    "Open Settings, then System, then Ambient screensaver. Some TVs call it Ambient mode."),
   ("How do I change the ambient screensaver on Google TV?",
    "Open Settings, then System, Ambient screensaver, Settings, Source. Choose Google Photos, Art gallery or Custom AI Art."),
   ("Can you turn off the screensaver on Google TV?",
    "Google's help pages list no off switch. Check the Ambient screensaver menu for a timer on your model. Otherwise, turning on Stay awake in Developer options stops the TV going idle, at the cost of power use and possible OLED burn-in."),
   ("How do I stop Google TV going to the screensaver while paused?",
    "Turn on Stay awake in Developer options, and remember to turn the TV off yourself afterwards."),
   ("Why are my Google Photos not showing in the screensaver?",
    "Check that Google Photos is selected under Source, that the right albums are ticked and that the TV uses the same Google Account. Shared albums can be hidden by Google Photos privacy settings."),
   ("How do I change the screensaver on my Chromecast?",
    "On Chromecast with Google TV, use Settings, System, Ambient screensaver on the TV. On Chromecast and Chromecast Ultra, use the Google Home app: hold your device, then Settings, Ambient mode."),
   ("What is ambient mode on a TV?",
    "It is what the TV shows when it is idle: photos, art and information such as the time and weather. On Google TV it is the screensaver."),
  ]),
 dict(
  slug="turn-android-tv-into-art",
  kw="turn tv into art", vol=0, kd=0,
  published="2026-11-16", updated="2026-11-16",
  title="How to turn your Android TV into art",
  desc="Turn an Android TV or Google TV into framed wall art in four steps: dim the panel, pick public-domain art, add a real mat and frame, and let it run as the screensaver.",
  intro="""You do not need a special television to have art on the wall. A Google TV or Android TV
you already own can show a painting that reads as a framed print, as long as you fix the brightness,
the framing and the source of the art. Here are the four steps, in the order they matter.""",
  sections=[
   ("Step 1: dim the panel", """<p>A TV ships bright enough for a showroom. Art does not glow, it reflects light, so the
   biggest single change is to turn the backlight down to <strong>25 to 35%</strong> and set the picture mode to
   <strong>Warm</strong> or <strong>Filmmaker Mode</strong>. Do this before anything else. A dim, warm screen already
   looks more like paper than a bright, blue one.</p>"""),
   ("Step 2: choose art you are allowed to display", """<p>Millions of paintings are in the public domain, and
   several museums publish high-resolution photographs of them for anyone to use, including the Met's Open Access
   collection and Wikimedia Commons. That means you can show a famous painting on your own TV without a
   subscription. Our guide to <a href="/articles/free-art-for-frame-tv">free art for Frame-style TVs</a> lists the
   sources worth using, and what resolution to aim for.</p>"""),
   ("Step 3: mat and frame it, do not stretch it", """<p>Paintings are rarely 16:9. Cropping loses part of the picture and
   black bars look like a screen. A framer's answer is a <strong>mat</strong>: a card border with a bevelled cut edge,
   slightly wider at the bottom than the top. Add a frame moulding around it and the whole screen reads as one
   framed print. <a href="/articles/what-is-a-passe-partout">What a passe-partout is and why the bevel matters</a>
   explains the detail.</p>
   <p><a href="/">Art Frame TV</a> does this for you on Google TV and Android TV. It ships with 30 bundled images,
   including public-domain masterworks, and draws a bevelled mat, a frame and a soft shadow around each one.
   The free version includes all of that with a Dark Walnut frame or no frame.</p>"""),
   ("Step 4: let it appear by itself", """<p>You can open the app from the home screen any time, so the TV becomes a
   picture on demand. If you want the art to appear when the TV goes idle, set it as the screensaver. On Android TV
   that is <strong>Settings → Device Preferences → Screen saver</strong>. Google TV hides that menu behind Ambient
   Mode, so it needs one extra step, covered in <a href="/articles/set-up-art-frame-tv">the setup guide</a>.</p>"""),
   ("What you will not get", """<p>A glossy panel reflects the room, and no software setting makes it matte. If the
   TV faces a window, move it or accept some glare. Our comparison of
   <a href="/articles/samsung-frame-tv-alternative">Samsung Frame alternatives</a> covers that gap honestly.</p>"""),
  ],
  faq=[
   ("Can any Android TV show art when it is idle?",
    "Yes. Any Google TV or Android TV running Android 8.0 or newer can run an art app, either from its icon or as the screensaver."),
   ("Is it free to turn my TV into art?",
    "It can be. Art Frame TV's free version includes 30 bundled images, the full framing look with a Dark Walnut frame or no frame, and the screensaver. There is no subscription. Extra frames, mats and art packs are one-time purchases."),
   ("Will this look like a Samsung Frame TV?",
    "Close, apart from the panel finish. A Frame has a matte anti-glare screen that a normal TV cannot match, but dimming the backlight and matting the image gets most of the way there."),
   ("Why does my TV look like a screen and not a picture?",
    "Usually brightness and framing. Drop the backlight to 25 to 35 percent, use a warm picture mode, and put the image inside a mat instead of filling the screen or leaving black bars."),
  ]),
 dict(
  slug="free-art-screensaver-android-tv",
  kw="free art screensaver android tv", vol=0, kd=0,
  published="2026-11-16", updated="2026-11-16",
  title="Free art screensaver for Android TV and Google TV",
  desc="How to get a free art screensaver on Android TV or Google TV: what free actually includes, what is a paid extra, and how to switch it on.",
  intro="""A good art screensaver should not need an account, a subscription or an ad break. Art Frame TV is
free to install and use, with optional one-time purchases for more frames, mats and art. This page is
plain about which is which.""",
  sections=[
   ("What is free", """<p>The free version of <a href="/">Art Frame TV</a> includes:</p>
   <ul>
     <li>All 30 bundled images, including public-domain masterworks</li>
     <li>The full framing look: a bevelled mat, depth shadow and glazing</li>
     <li>A Dark Walnut frame, or no frame</li>
     <li>The screensaver, with no time limit</li>
   </ul>
   <p>There is no account to create and there are no ads.</p>"""),
   ("What costs extra", """<p>Studio Unlock is a <strong>one-time</strong> purchase. It adds your own Google Photos
   and shared albums, all six mouldings, all six mat colours and finer control of the look. Frame packs and art packs
   are separate one-time purchases. Nothing renews, and nothing is required to keep using the free version.</p>"""),
   ("Where the art comes from", """<p>The bundled artwork is in the public domain. The works are sourced from
   Wikimedia Commons and the Met's Open Access collection, so there is no copyright issue in showing them on your
   wall. Read more in our guide to <a href="/articles/free-art-for-frame-tv">free art for your TV</a>.</p>"""),
   ("How to switch it on as a screensaver", """<p>Install Art Frame TV from Google Play on the TV. On Android TV, pick it
   under <strong>Settings → Device Preferences → Screen saver</strong>. On Google TV, Google's Ambient Mode does not
   list third-party apps, so you set it once with a launcher that has a screensaver override, or with one ADB command.
   The <a href="/articles/set-up-art-frame-tv">step-by-step setup guide</a> covers both, and you can always just open
   the app from its icon.</p>"""),
   ("Privacy", """<p>The app has no account system, no ads and no tracking, and your photos stay on the TV. It sends anonymous usage and crash reports that you can switch off in Settings. The
   <a href="/privacy">privacy policy</a> has the details.</p>"""),
  ],
  faq=[
   ("Is there a free art screensaver for Android TV?",
    "Yes. Art Frame TV is free to install and includes 30 bundled images, framing and the screensaver, with no account and no ads."),
   ("Does the free version have a time limit?",
    "No. The free version has no time limit and no trial period. The paid options are optional, one-time purchases."),
   ("Is there a subscription?",
    "No. Studio Unlock, frame packs and art packs are one-time purchases, and nothing renews."),
   ("Can I use it as the screensaver on Google TV?",
    "Yes, with one extra step, because Google TV's Ambient Mode only lists Google's own sources. See the setup guide for the launcher and ADB routes."),
  ]),
 dict(
  slug="best-android-tv-screensaver-art",
  kw="best android tv screensaver art", vol=0, kd=0,
  published="2026-11-16", updated="2026-11-16",
  title="Choosing an art screensaver for Android TV: what to look for",
  desc="A practical checklist for choosing an art screensaver on Android TV or Google TV: where the art comes from, how it is framed, price model, privacy and whether it works as a real screensaver.",
  intro="""There are several ways to get art on an idle Android TV, from Google's own Ambient Mode to
third-party apps. Rather than rank them, here is a checklist that tells you which one suits your TV and your
taste, plus where Art Frame TV fits.""",
  sections=[
   ("1. Can it be your actual screensaver?", """<p>On Google TV, Ambient Mode only lists Google's sources, so a
   third-party app needs a launcher override or an ADB command to become the screensaver. Check that the app tells
   you how. If it also works when opened from its icon, you lose nothing by trying it first. See
   <a href="/articles/google-tv-screensaver">how to set a custom screensaver on Google TV</a>.</p>"""),
   ("2. Where does the art come from?", """<p>Look for public-domain or properly licensed images. Art from museum
   open-access collections is free to show on your wall. If an app does not say where its images come from, assume
   you cannot use them commercially, and ask.</p>"""),
   ("3. Does it frame the picture?", """<p>Many screensavers show the image full screen. That crops the picture or
   leaves black bars. A mat and frame makes the TV read as a print. Art Frame TV's whole purpose is this, with a
   bevelled mat, frame mouldings and a depth shadow.</p>"""),
   ("4. How does it charge?", """<p>Prefer one-time purchases over subscriptions for something you will leave on a
   wall. Check what the free version includes, and whether it has a trial that quietly expires. Art Frame TV's free
   version has no time limit, and its paid options are one-time.</p>"""),
   ("5. What does it do with your data?", """<p>A screensaver has no reason to need an account. Check the privacy
   policy, and whether your own photos are uploaded anywhere. Art Frame TV has no account system and keeps photos on
   the TV.</p>"""),
   ("6. Will it look good on your panel?", """<p>Whatever you choose, lower the backlight to 25 to 35% and use a warm
   picture mode. See <a href="/articles/turn-android-tv-into-art">how to turn your Android TV into art</a> for the
   settings, and the <a href="/articles/samsung-frame-tv-alternative">Samsung Frame alternatives</a> page for how a
   normal TV compares with a Frame.</p>"""),
  ],
  faq=[
   ("What is the best art screensaver for Android TV?",
    "It depends on what you value. Choose one that can run as the screensaver, uses properly licensed art, frames the picture, has fair pricing and respects your privacy. Art Frame TV is built around those points."),
   ("Does Google TV have a built-in art screensaver?",
    "Yes. Ambient Mode has an Art gallery source with Google's own curated images. It does not add frames or mats, and it does not accept third-party sources."),
   ("Are art screensavers safe for OLED TVs?",
    "Static images are the risk. Choose an app that changes the picture regularly or drifts it slightly, and keep the backlight low."),
   ("Should I pay for a screensaver app?",
    "Only if the free version proves it is worth it. A one-time purchase for extra frames or art is fairer than a subscription for a wall display."),
  ]),
 dict(
  slug="tv-photo-frame-app",
  kw="tv photo frame", vol=5400, kd=18,
  published="2026-11-22", updated="2026-12-08",
  title="TV photo frame app: show photos on your TV",
  desc="How to turn a Google TV or Android TV into a photo frame with an app: what to look for, how to show your own photos, and how to make them look like prints.",
  intro="""A television is a large, sharp screen that is idle most of the day, which makes it a good photo
frame. The catch is that a photo simply filling a TV looks like a slideshow, not a frame. Here is how to
show your own photos on a Google TV or Android TV, and how to make them look like they belong on a wall.""",
  sections=[
   ("The three ways to show photos on a TV", """<p>On a Google TV or Android TV you have three realistic options:</p>
   <ul>
     <li><strong>Google Photos in Ambient Mode.</strong> Built in and free, but it only shows full-screen photos and
     only from albums you pick. See <a href="/articles/google-photos-on-tv">Google Photos on TV</a>.</li>
     <li><strong>A photo frame app.</strong> An app that runs on the TV and shows your photos with its own layout,
     borders and timing.</li>
     <li><strong>Casting from a phone.</strong> Works for a one-off, but the phone has to stay on and connected.</li>
   </ul>"""),
   ("What a good photo frame app does", """<p>Look for four things:</p>
   <ul>
     <li><strong>It runs as a screensaver,</strong> so photos appear when the TV is idle, without you opening anything.</li>
     <li><strong>It frames the photo.</strong> A mat and frame around a picture is what makes a screen read as a print.
     <a href="/articles/what-is-a-passe-partout">What a passe-partout is</a> explains why.</li>
     <li><strong>It keeps your photos on the TV,</strong> with no account needed for it to work.</li>
     <li><strong>It does not charge a subscription</strong> for a wall display.</li>
   </ul>"""),
   ("Showing your own photos with Art Frame TV", """<p><a href="/">Art Frame TV</a> runs on Google TV and Android TV. The free
   version includes 30 bundled images, a bevelled mat, depth shadow and glazing, and the screensaver, with no account
   and no ads. Showing your own photos from Google Photos and shared albums is part of Studio Unlock, a one-time
   purchase. Nothing renews.</p>"""),
   ("Make the photos look like prints", """<p>Whatever app you use, three TV settings matter more than the app. Turn the
   backlight down to about 25 to 35%, switch the picture mode to Warm or Filmmaker Mode, and avoid stretching photos to
   16:9. The full list is in <a href="/articles/tv-as-digital-photo-frame">how to use your TV as a picture frame</a>.</p>"""),
   ("Set it up as the screensaver", """<p>On Android TV, pick the app under <strong>Settings → Device Preferences → Screen
   saver</strong>. Google TV hides third-party screensavers behind Ambient Mode, so it needs one extra step. The
   <a href="/articles/set-up-art-frame-tv">setup guide</a> covers both routes.</p>"""),
  ],
  faq=[
   ("What is the best photo frame app for a TV?",
    "One that runs as a screensaver, frames the photo instead of stretching it, keeps photos on the TV and does not need a subscription. Art Frame TV meets all four on Google TV and Android TV."),
   ("Can I show my own photos on Google TV?",
    "Yes. Google Photos in Ambient Mode shows full-screen photos from albums you choose. Art Frame TV can show your Google Photos and shared albums inside a mat and frame with Studio Unlock."),
   ("Do I need to leave my phone connected?",
    "Not for an app that runs on the TV. Casting needs the phone connected, an app does not."),
   ("Will a photo frame app harm my TV screen?",
    "Showing changing images at a lower brightness is gentler than leaving a static bright image up. Keep the backlight low and use a slideshow rather than one fixed picture."),
  ]),
 dict(
  slug="art-screensaver-for-tv",
  kw="tv art screensaver", vol=210, kd=3,
  published="2026-11-22", updated="2026-12-08",
  title="Art screensaver for TV: free ways to get one",
  desc="How to put famous paintings on your TV as a screensaver: Google's Art gallery source, public-domain art, and an app that frames each painting like a print.",
  intro="""Turning your TV into a rotating art gallery when it is idle is easy and can be free. There are
two good routes on Google TV and Android TV, and they suit different tastes. Here is what each one gives you.""",
  sections=[
   ("Route 1: Google's Art gallery", """<p>On Google TV, open <strong>Settings → System → Ambient screensaver → Settings → Source</strong> and
   choose <strong>Art gallery</strong>. Google supplies the images, they rotate automatically, and it costs nothing. The
   trade-offs are that you cannot choose the artworks and nothing is framed or matted. See
   <a href="/articles/google-tv-ambient-mode">Google TV Ambient Mode</a> for the menu.</p>"""),
   ("Route 2: a framed art app", """<p><a href="/">Art Frame TV</a> ships with 30 bundled images, including public-domain
   masterworks, and draws a bevelled mat, a frame and a soft shadow around each one. The free version includes all
   30 images, a Dark Walnut frame or no frame, and the screensaver, with no account and no ads. More frames, mats
   and art packs are one-time purchases.</p>"""),
   ("Where public-domain art comes from", """<p>Museums such as the Met publish high-resolution scans of works in the public
   domain, and Wikimedia Commons hosts many more. That is why famous paintings can be shown on a TV without a licence.
   Our guide to <a href="/articles/free-art-for-frame-tv">free art for your TV</a> lists the best sources.</p>"""),
   ("Make it look like art, not a screen", """<p>Dim the backlight to about 25 to 35%, use a warm picture mode and keep the
   painting inside a mat. <a href="/articles/turn-android-tv-into-art">How to turn your Android TV into art</a> walks
   through the four steps in order.</p>"""),
   ("Which should you choose?", """<p>If you want zero setup, use Art gallery. If you want a framed look, control over
   which images appear, or your own photos next to the paintings, use an app. You can try the app free, since the free
   version has no time limit.</p>"""),
  ],
  faq=[
   ("Is there a free art screensaver for my TV?",
    "Yes. Google TV's Ambient Mode has a free Art gallery source, and Art Frame TV is free to install with 30 bundled images and no account."),
   ("Where do I find the Art gallery option?",
    "On Google TV: Settings, then System, then Ambient screensaver, then Settings, then Source, and choose Art gallery."),
   ("Can I choose which paintings appear?",
    "Not in Google's Art gallery. An app such as Art Frame TV lets you pick from its bundled images and add art packs."),
   ("Does the art screensaver work on Android TV too?",
    "Yes. On Android TV you pick the screensaver under Settings, Device Preferences, Screen saver."),
  ]),
 dict(
  slug="nvidia-shield-screensaver",
  kw="nvidia shield screensaver", vol=110, kd=8,
  published="2026-11-22", updated="2026-11-22",
  title="Nvidia Shield screensaver: change it to art",
  desc="How to change the screensaver on an Nvidia Shield TV, set the start time, and use a third-party art screensaver instead of the default.",
  intro="""The Nvidia Shield TV runs Android TV, which means it has the classic screensaver menu that newer
Google TV devices hide. That makes it one of the easiest boxes to set up. Here is where the setting is and how
to put art on it.""",
  sections=[
   ("Open the screensaver settings", """<p>On a Shield TV, go to <strong>Settings → Device Preferences → Screen saver</strong>.
   Menu names can differ slightly between Shield software versions. If you do not see it, look under
   <strong>Settings → Device Preferences</strong> for the nearest match.</p>"""),
   ("Change the screensaver", """<p>Under <strong>Screen saver</strong> pick the one you want from the list. The default is
   Backdrop, which shows photos and scenes. Any screensaver app you install from Google Play appears in the same list,
   which is the main reason Shield is easier than a Google TV device.</p>"""),
   ("Set when it starts", """<p>In the same menu choose <strong>When to start</strong> and set the idle time. Pick a short
   delay if you want the TV to behave like a picture on the wall, a longer one if you often pause and come back.</p>"""),
   ("Use art as the screensaver", """<p>Install <a href="/">Art Frame TV</a> from Google Play on the Shield, then select it
   in the Screen saver list. The free version has 30 bundled images in a bevelled mat and frame, no account and no
   ads. Full steps are in the <a href="/articles/set-up-art-frame-tv">setup guide</a>.</p>"""),
   ("If it does not appear in the list", """<p>Restart the Shield and reopen the Screen saver menu. If it still is not there,
   see <a href="/articles/google-tv-screensaver">how to change the screensaver on Google TV and Android TV</a> for the
   launcher and ADB routes.</p>"""),
  ],
  faq=[
   ("Where is the screensaver setting on Nvidia Shield?",
    "Settings, then Device Preferences, then Screen saver."),
   ("How do I change the screensaver start time on Shield?",
    "In the Screen saver menu, choose When to start and select the idle time."),
   ("Can I use my own screensaver app on Shield?",
    "Yes. Android TV lists installed screensaver apps in the Screen saver menu, so an app such as Art Frame TV appears there after you install it."),
   ("Why is my Shield showing the same screensaver every time?",
    "The default Backdrop screensaver rotates its own images. Choose a different screensaver in the same menu if you want something else."),
  ]),
 dict(
  slug="debloat-google-tv",
  kw="debloat google tv", vol=390, kd=0,
  published="2026-11-22", updated="2026-11-30",
  title="Debloat Google TV: remove ads and bloatware",
  desc="How to debloat a Google TV: turn off ad personalisation, disable preinstalled apps, and remove stubborn ones with ADB, plus how to undo it and what never to remove.",
  intro="""Many Google TV owners find a home screen full of promoted rows and preinstalled apps they never
asked for. You can tidy most of it without a computer, and remove the rest with one ADB command per app.
Here is what is safe, what is reversible, and what to leave alone.""",
  sections=[
   ("Start with the settings, no computer needed", """<p>Do these first, since they cost nothing and cannot break anything:</p>
   <ul>
     <li><strong>Turn off ad personalisation.</strong> Look under <strong>Settings → Privacy → Ads</strong> and opt out
     of ads personalisation. Menu names vary by TV maker and software version.</li>
     <li><strong>Disable preinstalled apps you never use.</strong> Go to <strong>Settings → Apps → See all apps</strong>,
     pick the app and choose <strong>Disable</strong>. Disabled apps stop running and can be re-enabled any time.</li>
     <li><strong>Hide the clutter.</strong> Apps you disable stop appearing in your apps row.</li>
   </ul>
   <p>Some promoted rows on the home screen come from Google TV itself and cannot be switched off from settings.</p>"""),
   ("Remove stubborn apps with ADB", """<p>Some preinstalled apps have no Disable button. ADB can remove them for your user
   account without touching the system image, so it is reversible. You need a computer on the same network.</p>
   <ol>
     <li>On the TV open <strong>Settings → System → About</strong> and tap <strong>Android TV OS build</strong> (or Build)
     seven times to unlock Developer options.</li>
     <li>In <strong>Settings → System → Developer options</strong> turn on <strong>USB debugging</strong> or
     <strong>Wireless debugging</strong>, depending on your TV.</li>
     <li>Connect from your computer. Pairing steps for each system are in our
     <a href="/articles/set-up-art-frame-tv">setup guide</a>.</li>
     <li>List installed packages: <code>adb shell pm list packages</code>. Find the one you want to remove.</li>
     <li>Remove it for your user: <code>adb shell pm uninstall -k --user 0 PACKAGE_NAME</code></li>
   </ol>"""),
   ("How to undo it", """<p>Because the command only removes the app for your user, you can bring it back with
   <code>adb shell cmd package install-existing PACKAGE_NAME</code>. A factory reset also restores everything.
   Write down each package name before you remove it.</p>"""),
   ("What not to remove", """<p>Do not remove the Google TV launcher (<code>com.google.android.apps.tv.launcherx</code>
   on Google TV, <code>com.google.android.tvlauncher</code> on Android TV), the Play Store
   (<code>com.android.vending</code>), Google Play services (<code>com.google.android.gms</code>), or anything with
   <em>system</em> or <em>settings</em> in the name. Removing those can leave the TV without a home screen or unable to
   install apps. If unsure, disable instead of uninstalling.</p>"""),
   ("Replace the ambient screensaver while you are at it", """<p>Since you already have ADB working, it is also the way to
   use a third-party screensaver on Google TV, where Ambient Mode only lists Google's own sources. See
   <a href="/articles/google-tv-screensaver">how to set a custom screensaver on Google TV</a>, or install
   <a href="/">Art Frame TV</a> for a framed art display with no ads and no account.</p>
   <p>Prefer to have it done for you? <a href="/articles/claude-google-tv-screensaver">Use Claude to run the ADB
   commands</a>.</p>"""),
  ],
  faq=[
   ("Is it safe to debloat Google TV?",
    "Disabling apps and turning off ad personalisation is safe. Removing apps with ADB for your user is reversible, but leave the launcher, Play Store and Google Play services alone."),
   ("Can I remove ads from the Google TV home screen?",
    "Partly. You can opt out of ad personalisation and disable preinstalled apps, but some promoted rows come from Google TV itself and cannot be switched off in settings."),
   ("Will debloating void my warranty?",
    "Removing apps for your user does not modify the system image, and a factory reset restores them. Check your TV maker's terms if you are unsure."),
   ("How do I get a removed app back?",
    "Run adb shell cmd package install-existing with the package name, or factory reset the TV."),
  ]),
 dict(
  slug="christmas-art-for-tv",
  kw="christmas screensaver", vol=5400, kd=4,
  published="2026-11-22", updated="2026-12-11",
  title="Free Christmas Screensaver for TV: art, snow and fireplace (2026)",
  desc="How to get a Christmas screensaver on your TV in two minutes: free festive paintings and a crackling fireplace on Google TV and Android TV.",
  intro="""To get a free Christmas screensaver on a Google TV or Android TV, install <strong>Art Frame TV</strong>
from the Play Store on your TV and choose <strong>Christmas Gallery</strong>. You get 20 winter paintings and festive
scenes in a frame, with no account and no adverts. On another kind of TV, play
<a href="https://youtu.be/MKwRyT9ts_E">our one-hour Christmas art video</a> from YouTube.""",
  sections=[
   ("How to get a Christmas screensaver on your TV", """<ol>
     <li>On your Google TV or Android TV, open the <strong>Play Store</strong> and search for <strong>Art Frame TV</strong>.</li>
     <li>Install it and open it.</li>
     <li>Open the settings with your remote and choose <strong>Christmas Gallery</strong>.</li>
     <li>To have it start by itself when the TV is idle,
     <a href="/articles/set-up-art-frame-tv">set it as your screensaver</a>. Google TV needs one extra step for this.</li>
   </ol>"""),
   ("The quickest way: a free Christmas gallery", """<p><a href="/">Art Frame TV</a> is free on Google TV and Android TV and
   includes a Christmas Gallery of 20 winter paintings, snowy landscapes and bauble photographs. Install it, open the
   settings with your remote and choose <strong>Christmas Gallery</strong>. From 1 December to 5 January the app also
   offers to switch for you. No account or subscription is needed.</p>
   <p>Studio Unlock, a one-time purchase, adds festive frames (holly, cranberry, frosted silver and a green garland),
   falling snow and fairy lights.</p>"""),
   ("Set it as your Christmas screensaver", """<p>Set Art Frame TV as the TV's screensaver and the Christmas gallery appears
   by itself whenever the TV is idle, with no YouTube adverts or autoplay. On Google TV the setting is hidden; our
   <a href="/articles/google-tv-screensaver">Google TV screensaver guide</a> shows how. For a cosy evening, switch to the
   free <a href="/articles/fireplace-screensaver-for-tv">fireplace screensaver</a>, a looping log fire with an optional
   crackle. After Christmas, the <a href="/articles/winter-screensaver-for-tv">winter screensaver</a> keeps the snow.</p>"""),
   ("Classic Christmas and winter paintings", """<p>These works are old enough to be in the public domain, and high-resolution
   scans are published by museums and on Wikimedia Commons:</p>
   <ul>
     <li><strong>Adoration of the Shepherds</strong> by Gerard van Honthorst, a candlelit Nativity.</li>
     <li><strong>Hunters in the Snow</strong> by Pieter Bruegel the Elder, a winter landscape.</li>
     <li><strong>The Census at Bethlehem</strong> by Pieter Bruegel the Elder, a snowy village scene.</li>
     <li><strong>Snow at Argenteuil</strong> and <strong>The Magpie</strong> by Claude Monet, quiet snow scenes.</li>
     <li>Currier &amp; Ives winter prints from the 1800s.</li>
   </ul>
   <p>Check the licence note on each source page before you download, since a museum's photograph can carry its own terms
   even when the painting is public domain. Our guide to <a href="/articles/free-art-for-frame-tv">free art for your TV</a>
   lists the best sources, and our list of <a href="/articles/christmas-frame-tv-art">free Christmas
   Frame TV art</a> has twelve paintings to start with.</p>"""),
   ("Show them as framed art, not a slideshow", """<p>A winter painting looks best inside a mat and frame, with the TV
   dimmed. Turn the backlight down to about 25 to 35% and use a Warm picture mode, then follow
   <a href="/articles/turn-android-tv-into-art">how to turn your Android TV into art</a>. A warm wood frame suits the
   candlelit scenes.</p>"""),
   ("Use Google's Art gallery for no-effort Christmas art", """<p>On Google TV choose <strong>Settings → System → Ambient screensaver →
   Source → Art gallery</strong>. It rotates Google's curated art automatically, though you cannot pick specific works.
   Details are in <a href="/articles/art-screensaver-for-tv">art screensaver for TV</a>.</p>"""),
   ("Show your own Christmas photos too", """<p><a href="/">Art Frame TV</a> runs on Google TV and Android TV, and shows your
   Google Photos albums inside a mat and frame with Studio Unlock, a one-time purchase. Make a Christmas album, then put it
   on the TV for the season. The free version has 30 bundled images and no time limit.</p>"""),
  ],
  faq=[
   ("How do I get a Christmas screensaver on my TV?",
    "On Google TV or Android TV, install Art Frame TV from the Play Store and choose Christmas Gallery. On other TVs, play a Christmas art video from YouTube."),
   ("Is there a free Christmas screensaver for TV?",
    "Yes. Art Frame TV is free on Google TV and Android TV and includes a 20-image Christmas gallery and a fireplace screensaver."),
   ("Is there a Christmas screensaver with falling snow?",
    "Yes. Art Frame TV adds falling snow and fairy lights over its Christmas gallery with Studio Unlock, a one-time purchase."),
   ("Is this a Christmas screensaver for PC or Mac?",
    "No. Art Frame TV is a screensaver for Google TV and Android TV, including Google TV streamers and Google TV models from Sony, TCL and Hisense."),
   ("Is there free Christmas art for my TV?",
    "Yes. Many Nativity and winter paintings are in the public domain, and Google TV's Art gallery in Ambient Mode is free."),
   ("Where can I download Christmas paintings?",
    "Wikimedia Commons and museum open-access collections such as the Met. Check the licence note on each page."),
   ("How do I make a painting look right on a TV?",
    "Dim the backlight to 25 to 35 percent, use a warm picture mode and put the image inside a mat and frame instead of stretching it."),
   ("Can I show my Christmas photos on Google TV?",
    "Yes. Google Photos in Ambient Mode shows full-screen photos, and Art Frame TV can show them framed with Studio Unlock."),
  ]),
 dict(
  slug="christmas-frame-tv-art",
  kw="christmas frame tv art", vol=320, kd=0,
  published="2026-12-04", updated="2026-12-04",
  title="Free Christmas Frame TV art: 12 public-domain paintings",
  desc="Free Christmas Frame TV art: 12 public-domain Nativity and snow paintings, where to download them in high resolution, and how to show them on any TV.",
  intro="""Christmas Frame TV art sells for a few dollars an image on Etsy, but the best festive
paintings ever made cost nothing. They are centuries old, out of copyright, and the museums that own
them publish high-resolution scans. Here are twelve that work on a Samsung Frame or any other TV, and
how to put them on the screen.""",
  sections=[
   ("12 free Christmas and winter paintings for your Frame TV", """<div class="table-wrap"><table>
     <thead><tr><th>Painting</th><th>Artist</th><th>Mood</th></tr></thead>
     <tbody>
     <tr><td>Hunters in the Snow (1565)</td><td>Pieter Bruegel the Elder</td><td>Classic winter landscape</td></tr>
     <tr><td>The Census at Bethlehem (1566)</td><td>Pieter Bruegel the Elder</td><td>Snowy village, Nativity story</td></tr>
     <tr><td>Winter Landscape with Ice Skaters (c. 1608)</td><td>Hendrick Avercamp</td><td>Busy, cheerful, Dutch frozen river</td></tr>
     <tr><td>Mystic Nativity (c. 1500)</td><td>Sandro Botticelli</td><td>Angels, gold, traditional</td></tr>
     <tr><td>Nativity at Night (c. 1490)</td><td>Geertgen tot Sint Jans</td><td>Dark, glowing, candlelit</td></tr>
     <tr><td>Adoration of the Shepherds (1622)</td><td>Gerard van Honthorst</td><td>Warm candlelight</td></tr>
     <tr><td>Winter Landscape with Church (1811)</td><td>Caspar David Friedrich</td><td>Quiet, romantic, misty</td></tr>
     <tr><td>The Magpie (1868–69)</td><td>Claude Monet</td><td>Bright fresh snow, minimal</td></tr>
     <tr><td>Snow at Louveciennes (1878)</td><td>Alfred Sisley</td><td>Soft, muted, calm</td></tr>
     <tr><td>Rooftops in the Snow (1878)</td><td>Gustave Caillebotte</td><td>Grey Paris winter</td></tr>
     <tr><td>The Boulevard Montmartre on a Winter Morning (1897)</td><td>Camille Pissarro</td><td>City street in winter</td></tr>
     <tr><td>Winter scenes (1800s prints)</td><td>Currier &amp; Ives</td><td>Sleighs and farmhouses, nostalgic</td></tr>
     </tbody></table></div>
   <p>The Nativity scenes suit Christmas week; the snow landscapes carry on through January, which is
   why they are worth the download. For a ready-made selection, the free
   <a href="/articles/christmas-art-for-tv">Christmas gallery in Art Frame TV</a> includes 20 festive
   paintings and photographs.</p>"""),
   ("Where to download them in high resolution", """<p>Search the title on <strong>Wikimedia
   Commons</strong> first and take the largest file offered. For the best scans go to the owner's
   open-access collection: the <strong>Rijksmuseum</strong> (Avercamp), the <strong>Met</strong>
   (Pissarro and Currier &amp; Ives prints) and the <strong>National Gallery, London</strong>
   (Botticelli, Geertgen). Check the licence line on each page, since a museum's photograph can carry
   its own terms even when the painting is out of copyright. Our <a href="/articles/free-art-for-frame-tv">Frame
   TV artwork guide</a> covers the sources in more detail.</p>"""),
   ("Sizing Christmas art for a Frame TV", """<p>The Frame and most TVs are 3840×2160, a 16:9
   landscape. Very few of these paintings are 16:9: the Botticelli is nearly square and the Nativity
   panels are portrait. Cropping a Nativity to fit cuts off the figures, so mat it instead: put the
   whole painting inside a border and let the rest of the screen become the mount board. A warm cream
   or deep green mat suits Christmas; a cool white suits the Monet and Sisley snow.</p>"""),
   ("Putting it on a Samsung Frame TV", """<p>Save the images to your phone, open the SmartThings
   app, choose your Frame, then Art Mode, and add them from your phone's gallery. The Frame lets you
   pick a mat style and colour for each image, and you can group them into a collection that rotates.
   Nothing here needs an Art Store subscription; if that is the only reason you pay it, see
   <a href="/articles/samsung-art-store-alternative">alternatives to the Samsung Art Store</a>.</p>"""),
   ("Christmas Frame TV art on any other TV", """<p>You do not need a Samsung Frame. On a Google TV
   or Android TV, <a href="/">Art Frame TV</a> shows the same paintings in a bevelled passe-partout and
   a choice of frames, as a screensaver or full-time display. Its free Christmas Gallery switches on from
   1 December, and Studio Unlock adds festive frames, falling snow and fairy lights. Drop the backlight to
   25–35% and use a warm picture mode, and a glossy TV reads much more like a print. For an evening
   alternative, try the <a href="/articles/fireplace-screensaver-for-tv">fireplace screensaver</a>.</p>"""),
  ],
  faq=[
   ("Where can I get free Christmas Frame TV art?",
    "Public-domain Christmas and winter paintings, such as Bruegel's Hunters in the Snow, Botticelli's Mystic Nativity and Monet's The Magpie, are free to download from Wikimedia Commons and museum open-access collections like the Rijksmuseum, the Met and the National Gallery."),
   ("What size should Christmas Frame TV art be?",
    "3840×2160 pixels (16:9) for a 4K Frame. Most paintings are not 16:9, so add a mat around them rather than cropping, especially portrait Nativity scenes."),
   ("How do I put Christmas art on my Samsung Frame TV?",
    "Save the images to your phone, open the SmartThings app, select the Frame, go to Art Mode and add them from your gallery. No Art Store subscription is needed for your own images."),
   ("Can I show Christmas Frame TV art on a TV that is not a Frame?",
    "Yes. Any Google TV or Android TV can display the same images. Art Frame TV mats and frames them and has a free Christmas gallery."),
  ]),
 dict(
  slug="samsung-frame-tv-art-mode",
  kw="samsung frame tv art mode", vol=1300, kd=15,
  published="2026-12-04", updated="2026-12-04",
  title="Samsung Frame TV Art Mode: how to use it, settings and fixes",
  desc="How Samsung Frame TV Art Mode works: turning it on, the brightness, colour and sleep settings that make art look real, and why Art Mode keeps turning off.",
  intro="""Art Mode is what makes the Samsung Frame a Frame: when you are not watching, it shows a
painting instead of a black rectangle. It is easy to switch on and easy to get wrong. Left at its
defaults, Art Mode tends to look too bright, too cool and too obviously a screen. Here is how to use it,
the settings that matter, and what to check when it misbehaves.""",
  sections=[
   ("How to turn on Art Mode", """<p>On the Frame, a <strong>short press of the power button</strong>
   on the remote switches between TV and Art Mode. A long press turns the TV fully off. If the TV is
   fully off, a short press usually brings it back to TV mode, and a second short press goes to Art Mode.</p>
   <p>You can also switch from the <strong>SmartThings app</strong>: select the Frame and use the Art Mode
   control. The app is the easier place to change Art Mode settings and to add your own images.</p>"""),
   ("Samsung Frame Art Mode settings that matter", """<ul>
     <li><strong>Brightness.</strong> Art Mode has its own brightness, separate from the TV picture.
     Turn it well down. Paper does not glow, and most people find the default far too bright.</li>
     <li><strong>Colour tone.</strong> Move it warmer. A slightly warm white reads as paper; a cool
     one reads as a screen.</li>
     <li><strong>Mat style and colour.</strong> Set per image. A mat is the single biggest step from
     "TV showing a picture" to "framed print".</li>
     <li><strong>Sleep timer and sensors.</strong> Depending on the model year, the Frame can switch
     Art Mode off after a set time, when the room goes dark, or when nobody has moved nearby. These
     save power but are the usual reason Art Mode seems to stop by itself.</li>
     <li><strong>Slideshow.</strong> Group images into a collection and set how often they change.</li>
   </ul>
   <p>Exact menu names vary between model years, so if a setting is not where you expect, look in the
   Art Mode section of the SmartThings app first.</p>"""),
   ("What to show in Art Mode", """<p>Mid to dark paintings with texture look most convincing:
   landscapes, still lifes and Impressionist work. Bright, high-contrast photographs give the game
   away. The Art Store is a subscription, but your own uploads and public-domain paintings work in
   Art Mode without it; see <a href="/articles/free-art-for-frame-tv">Frame TV artwork: free art for the
   Samsung Frame</a>, and for December, <a href="/articles/christmas-frame-tv-art">free Christmas Frame
   TV art</a>.</p>"""),
   ("Art Mode keeps turning off, or will not appear", """<ul>
     <li><strong>It turns off after a while.</strong> Check the sleep timer and any night or
     motion-based setting in Art Mode settings. A dark room or an empty room can switch it off by
     design.</li>
     <li><strong>The power button turns the TV off instead.</strong> You are pressing too long. A
     short tap toggles Art Mode; holding the button powers the TV down.</li>
     <li><strong>Art Mode is missing.</strong> Make sure the TV is a Frame (or another Samsung model
     that lists Art Mode in its specifications) and that its software is up to date.</li>
     <li><strong>Art looks washed out or glowing.</strong> Lower Art Mode brightness, warm the colour
     tone and add a mat.</li>
   </ul>"""),
   ("Art Mode on a TV that is not a Frame", """<p>Art Mode is a Samsung feature. On Google TV
   and Android TV there is no built-in equivalent, but the software half of it is easy to reproduce:
   <a href="/">Art Frame TV</a> shows paintings and your photos in a bevelled mat and frame, as a
   screensaver or full-time display, with 30 artworks free. What you cannot copy in software is the
   Frame's matte panel; see <a href="/articles/art-mode-without-a-frame-tv">art mode without a Frame
   TV</a> for the honest split, and <a href="/articles/which-tvs-have-art-mode">which TVs have art
   mode</a> if you are still choosing a TV.</p>"""),
  ],
  faq=[
   ("How do I turn on Art Mode on a Samsung Frame TV?",
    "With the TV on, give the power button on the remote a short press. That toggles between TV and Art Mode. A long press turns the TV fully off. You can also switch from the SmartThings app."),
   ("Why does my Frame TV Art Mode keep turning off?",
    "Usually a sleep timer, or a night or motion-based setting that turns Art Mode off when the room is dark or empty. Check Art Mode settings in the SmartThings app or on the TV."),
   ("What are the best Art Mode settings on the Frame?",
    "Low Art Mode brightness, a warmer colour tone, and a mat around each image. Together they make the screen read as a print rather than a display."),
   ("Do I need the Art Store to use Art Mode?",
    "No. Art Mode shows your own uploaded images and free public-domain paintings without a subscription. The Art Store adds Samsung's paid catalogue."),
   ("Can I get Art Mode on a non-Samsung TV?",
    "Not as a built-in feature, but on Google TV and Android TV an app such as Art Frame TV displays framed art when the TV is idle."),
  ]),
 dict(
  slug="fireplace-screensaver-for-tv",
  kw="fireplace screensaver", vol=1600, kd=4,
  published="2026-12-04", updated="2026-12-08",
  title="Fireplace screensaver for TV: free on Google TV",
  desc="A free crackling fireplace screensaver for Google TV and Android TV. A looping log fire with optional crackle sound, no YouTube video and no adverts.",
  intro="""A log fire on the TV is the easiest way to make a room feel warm in winter. Most people put an
eight-hour YouTube video on, which works until the adverts or the next autoplay start. On Google TV and Android TV
you can make the fire the screensaver instead, so it appears by itself whenever the TV is idle.""",
  sections=[
   ("The quickest way: a free fireplace screensaver", """<p><a href="/">Art Frame TV</a> is free on Google TV and Android TV and
   includes a <strong>fireplace screensaver</strong>: a real brick fireplace with burning logs, filmed and looped so the
   join cannot be seen, with an optional crackle. It is free for everyone, with no account and no adverts.</p>
   <ol>
     <li>Install Art Frame TV from Google Play on the TV.</li>
     <li>Open the app and press the remote's centre button to open the Studio.</li>
     <li>Choose <strong>Fireplace</strong> at the top of the Studio, and turn the crackle sound on or off.</li>
   </ol>
   <p>From 1 December to 5 January the app also offers to switch to the fireplace for you.</p>"""),
   ("Make it start by itself when the TV is idle", """<p>To have the fire appear without opening an app, set Art Frame TV as
   the TV's screensaver. On most Android TV devices choose <strong>Settings → Device Preferences → Screen saver</strong> and
   pick Art Frame TV. Google TV hides this list, so follow our
   <a href="/articles/google-tv-screensaver">Google TV screensaver guide</a> to set it.</p>"""),
   ("Fireplace screensaver or YouTube yule log?", """<p>YouTube has thousands of fireplace and yule log videos, and on
   most TVs they are the default choice. They have three drawbacks: adverts can interrupt the fire, autoplay moves on to
   something else, and the TV's own screensaver can cover the video after a while. A screensaver app has none of these,
   and runs for as long as the TV is on. YouTube is still the better choice if you want Christmas music with the fire.</p>"""),
   ("Get the look right", """<ul>
     <li>Turn the backlight down to about 30 to 50% and use a Warm or Movie picture mode, so the flames look orange,
     not white.</li>
     <li>Switch off motion smoothing, which can make flames look artificial.</li>
     <li>Keep the crackle low: it should fill a quiet room, not compete with conversation.</li>
     <li>On an OLED TV, do not leave any single still image on for hours. The moving fire is gentler on the panel than a
     still picture.</li>
   </ul>"""),
   ("Combine it with Christmas art", """<p>For the rest of the day, switch back to framed art. The free
   <a href="/articles/christmas-art-for-tv">Christmas gallery</a> has 20 winter paintings, and
   <a href="/articles/winter-screensaver-for-tv">winter screensavers</a> add falling snow. On New Year's Eve, Studio Unlock adds a
   <a href="/articles/new-year-screensaver-for-tv">New Year countdown</a> over fireworks.</p>"""),
  ],
  faq=[
   ("Is there a free fireplace screensaver for Google TV?",
    "Yes. Art Frame TV includes a looping fireplace with optional crackle sound, free for everyone, on Google TV and Android TV."),
   ("Can I set a fireplace as my TV screensaver?",
    "Yes. Choose Fireplace in Art Frame TV, then set Art Frame TV as the screensaver in the TV's settings, or over ADB on Google TV."),
   ("Does the fireplace screensaver have sound?",
    "Yes, a gentle crackle that you can turn off in the Studio."),
   ("Will a fireplace screensaver burn in my OLED TV?",
    "A moving fire is much gentler than a static image, but turn the brightness down and let the TV switch off when nobody is watching."),
   ("Is this better than a YouTube fireplace video?",
    "It has no adverts or autoplay and starts by itself when the TV is idle. A YouTube video is better if you want music with the fire."),
  ]),
 dict(
  slug="winter-screensaver-for-tv",
  kw="winter screensaver", vol=1900, kd=3,
  published="2026-12-04", updated="2026-12-04",
  title="Winter screensaver for TV: snow, art and a fire",
  desc="Free winter screensavers for Google TV and Android TV: snowy paintings, falling snow, fairy lights and a crackling fireplace for the idle screen.",
  intro="""Searches for winter screensavers rise from November and stay high until February, long after the Christmas
decorations come down. On Google TV and Android TV you can turn the idle screen into a winter scene that lasts the whole
season, not only December.""",
  sections=[
   ("Snowy paintings in a frame", """<p><a href="/">Art Frame TV</a> is free on Google TV and Android TV. Its Christmas Gallery has 20
   winter paintings, snowy landscapes and bauble photographs, shown inside a mat and frame like a real picture. Many
   are winter scenes rather than Christmas ones, so they still suit January. You can also add your own snow photos from
   Google Photos.</p>"""),
   ("Falling snow and fairy lights", """<p>With Studio Unlock, a one-time purchase, Art Frame TV adds gently falling snow over the
   artwork and a string of fairy lights along the frame. Both are subtle enough to leave on all evening. Turn them on in the
   Studio with your remote.</p>"""),
   ("A crackling fireplace", """<p>For a cosy winter evening, choose the free
   <a href="/articles/fireplace-screensaver-for-tv">fireplace screensaver</a>: a looping log fire with an optional
   crackle. On New Year's Eve, Studio Unlock adds a
   <a href="/articles/new-year-screensaver-for-tv">New Year countdown screensaver</a>.</p>"""),
   ("Make it the TV's screensaver", """<p>Set Art Frame TV as the screensaver so the winter scene starts by itself when
   the TV is idle. Our <a href="/articles/google-tv-screensaver">Google TV screensaver guide</a> shows how, including on
   Google TV, which hides the setting.</p>"""),
   ("Free winter paintings to download", """<p>Hunters in the Snow by Pieter Bruegel the Elder, Monet's The Magpie and
   Snow at Argenteuil, and Caspar David Friedrich's winter landscapes are all in the public domain. See
   <a href="/articles/free-art-for-frame-tv">free art for your TV</a> for the best sources.</p>"""),
  ],
  faq=[
   ("Is there a free winter screensaver for Google TV?",
    "Yes. Art Frame TV is free and includes winter paintings and a fireplace. Falling snow and fairy lights come with Studio Unlock."),
   ("Can I add falling snow to my TV screensaver?",
    "Yes. Art Frame TV's Studio Unlock adds falling snow over the framed artwork."),
   ("How do I change the screensaver on Google TV?",
    "Google TV only offers its own Ambient mode in settings. To use another app, set it as the screensaver over ADB, as our Google TV screensaver guide explains."),
   ("Are winter paintings free to use on my TV?",
    "Many are in the public domain, such as Bruegel's Hunters in the Snow and Monet's The Magpie. Check the licence note on each source page."),
  ]),
 dict(
  slug="new-year-screensaver-for-tv",
  kw="new year screensaver", vol=260, kd=0,
  published="2026-12-04", updated="2026-12-08",
  title="New Year screensaver for TV: a countdown to midnight",
  desc="A New Year's Eve countdown screensaver for Google TV and Android TV. It counts down to midnight over fireworks, then wishes everyone a Happy New Year.",
  intro="""On New Year's Eve most people find a countdown video on YouTube a few minutes before midnight and hope it
is in sync with their time zone. On Google TV and Android TV you can make the countdown the screensaver instead: it runs
all evening, counts to your own local midnight and needs nobody to press play.""",
  sections=[
   ("A New Year countdown screensaver", """<p><a href="/">Art Frame TV</a> is a free app for Google TV and Android TV. Its
   one-time Studio Unlock includes a <strong>New Year countdown</strong>. Elegant gold-and-ivory numbers count the days, hours, minutes and
   seconds to midnight over a looping fireworks film. In the last minute only the seconds remain, large enough to read
   across the room. At midnight it shows <strong>Happy New Year</strong> and the new year for 30 minutes, then goes back
   to your art. There is no subscription, account or advert.</p>
   <ol>
     <li>Install Art Frame TV from Google Play on the TV.</li>
     <li>Open the app, press the remote's centre button to open the Studio, and buy Studio Unlock.</li>
     <li>Choose <strong>New Year countdown</strong>.</li>
   </ol>
   <p>The countdown is available throughout December. From 26 to 31 December the app also offers Studio users the switch.</p>"""),
   ("Set it from your phone", """<p>If you are hosting, you do not need to find the remote. Open the app's phone page
   from the code shown in the Studio and pick the countdown there. The TV switches
   straight away.</p>"""),
   ("Make it start by itself", """<p>Set Art Frame TV as the TV's screensaver and the countdown appears whenever the TV
   is idle, so it is already running when guests arrive. On most Android TV devices choose <strong>Settings → Device
   Preferences → Screen saver</strong>. Google TV hides this list, so follow our
   <a href="/articles/google-tv-screensaver">Google TV screensaver guide</a>.</p>"""),
   ("Countdown screensaver or YouTube countdown video?", """<p>A YouTube countdown is set to one time zone, often
   New York or London, and it only works if you start it at the right moment. Adverts can also land at the worst
   time. A screensaver counts to midnight on your TV's own clock, wherever you are, and runs all evening. YouTube is
   still the better choice if you want the Times Square broadcast or music with the countdown.</p>"""),
   ("Gentle on OLED TVs", """<p>The numbers move to a slightly different spot every minute and the fireworks are
   always moving, so nothing sits in one place all evening. That matters on OLED panels, which can retain a static
   image left on for hours.</p>"""),
  ],
  faq=[
   ("Is the New Year countdown screensaver free?",
    "The Art Frame TV app is free, and the countdown is part of its one-time Studio Unlock. There is no subscription."),
   ("Does the countdown use my local time zone?",
    "Yes. It counts down to midnight on the TV's own clock, so it is right wherever you are."),
   ("What happens at midnight?",
    "It shows Happy New Year and the new year for 30 minutes, then goes back to your art or fireplace, whichever you had before."),
   ("When is the New Year countdown available?",
    "Throughout December. From 26 to 31 December the app also offers Studio users the switch."),
  ]),
 dict(
  slug="digital-photo-frame-gift-google-tv",
  kw="digital photo frame for grandparents", vol=5400, kd=17,
  published="2026-11-22", updated="2026-12-08",
  title="Digital photo frame gift: use the TV they own",
  desc="A digital photo frame for grandparents or parents at Christmas, without buying hardware: set up a shared Google Photos album that shows on their Google TV or Android TV.",
  intro="""A dedicated digital photo frame costs money, needs wifi set-up and adds another screen. If the person you are
buying for already has a Google TV or Android TV, you can give them the same thing for free or a few pounds: a shared
family album that plays on the TV when it is idle, and that you can add to from your own phone.""",
  sections=[
   ("Is this a good alternative to a photo frame?", """<p>It depends on the person. A TV is far larger than a
   10-inch frame, and photos show with a mat and frame around them, which is the look people want. The trade-off is that
   the TV has to be on its idle screen, so it suits a living room more than a bedside table. If they have no Google TV or
   Android TV, a dedicated frame is the simpler gift.</p>"""),
   ("How to set it up as a gift", """<ol>
     <li>Create a shared album in Google Photos and add family photos.</li>
     <li>Share it with the recipient's Google account and let relatives add their own photos.</li>
     <li>On their TV, open <strong>Settings → System → Ambient screensaver → Settings → Source → Google Photos</strong> and pick the album.
     This is free and shows photos full screen.</li>
     <li>For a framed look, install <a href="/">Art Frame TV</a>. Studio Unlock (one-time purchase, no subscription)
     shows shared albums inside a mat and frame.</li>
   </ol>
   <p>Full steps are in <a href="/articles/google-photos-on-tv">Google Photos on your TV</a>.</p>"""),
   ("Why it works for grandparents", """<p>Once set up, nothing needs to be pressed. New photos you add from your phone show up on
   their TV without them doing anything, and there is no app to open or password to remember.</p>"""),
   ("What to do on the day", """<p>Set it up before you wrap anything, since the recipient's TV account is needed. Print a card
   saying "Your TV now shows family photos when it is idle" and add a first album of photos from the past year.</p>"""),
  ],
  faq=[
   ("Can I use my TV as a digital photo frame?",
    "Yes. Google TV and Android TV can show Google Photos albums when idle, and Art Frame TV adds a mat and frame around each photo."),
   ("Can family add photos from their own phones?",
    "Yes, with a shared Google Photos album that relatives can contribute to."),
   ("Does it cost anything?",
    "Ambient Mode with Google Photos is free. Art Frame TV's free version has 30 bundled images; showing your own albums needs Studio Unlock, a one-time purchase."),
   ("What if they do not have a Google TV?",
    "Then a dedicated digital photo frame is the simpler gift."),
  ]),

 dict(
  slug="google-tv-screensaver-not-working",
  kw="google tv screensaver not showing google photos", vol=30, kd=5,
  published="2026-11-22", updated="2026-12-31",
  title="Google TV screensaver not working? 4 fixes to try (2026)",
  desc="Screensaver never starts, shows the wrong pictures or keeps reverting? Check these Google TV and Android TV settings, one by one.",
  intro="""A screensaver that never starts, or shows the wrong pictures, is usually one of four things: the setting is
in a different menu than you expect, the source is not selected, the idle timer is off, or the account has no photos
to show. Work through them in this order.""",
  sections=[
   ("Find the right menu", """<p>On <strong>Google TV</strong> the setting is under <strong>Settings → System → Ambient screensaver</strong>.
   On older <strong>Android TV</strong> and Nvidia Shield it is <strong>Settings → Device Preferences → Screen saver</strong>.
   Menu names vary by TV maker and software version, so search the settings for "screensaver" or "ambient" if yours differs.</p>"""),
   ("Google Photos not showing", """<p>In Ambient mode choose <strong>Google Photos</strong> as the source, then pick the
   albums to show. The albums must exist in the Google account signed in on the TV, and shared albums need to be added to
   that account's library first. If the TV shows the default art or clock, the selection is empty or the account has
   no photos available to it.</p>"""),
   ("It never starts", """<p>On Android TV, check <strong>When to start</strong> and set a short delay such as 5 minutes to test. On Google TV,
   make sure <strong>Stay awake</strong> is off under Developer options, and set a start time if your model offers one. A TV that is playing video, or an HDMI input that keeps the screen active,
   will not trigger the screensaver.</p>"""),
   ("It reverts to the default", """<p>Some Google TV versions only offer built-in screensavers in Ambient mode. To use a
   third-party screensaver you can change the setting with ADB or a launcher, covered in
   <a href="/articles/google-tv-screensaver">how to set a custom screensaver on Google TV</a>.</p>"""),
   ("Use art instead", """<p>If you want framed art rather than a photo slideshow, <a href="/">Art Frame TV</a> adds a mat
   and frame and works as a screensaver. See the <a href="/articles/set-up-art-frame-tv">setup guide</a>.</p>"""),
  ],
  faq=[
   ("Why is my Google TV screensaver not showing my Google Photos?",
    "Usually the Google Photos source or albums are not selected in Ambient mode, or the signed-in account has no albums available to it."),
   ("Where is the screensaver setting on Google TV?",
    "Settings, then System, then Ambient screensaver. On older Android TV it is Settings, then Device Preferences, then Screen saver."),
   ("Why does my TV screensaver never start?",
    "The start delay may be very long, Stay awake may be on in Developer options, or an active video or HDMI input is keeping the screen awake."),
   ("Can I use a custom screensaver on Google TV?",
    "Yes, but newer Google TV versions hide the option. It can be changed with ADB or a launcher."),
  ]),
 dict(
  slug="which-tvs-have-art-mode",
  kw="what tvs have art mode", vol=200, kd=10,
  published="2026-11-22", updated="2026-12-04",
  title="Which TVs have art mode, and which have free art?",
  desc="Which TVs ship with an art mode, what the art costs, and how to get a similar framed-art look on any Google TV or Android TV for free.",
  intro="""Art mode means the TV shows artwork when idle, ideally with a matte screen and a frame. Only a few TV lines
are built around it, and the art supply is not always free. Here is the short version and an alternative for
everyone else.""",
  sections=[
   ("TVs built around an art mode", """<p><strong>Samsung The Frame</strong> is the best known, with a matte display and
   an Art Store (see <a href="/articles/samsung-frame-tv-art-mode">how Samsung Frame TV Art Mode works</a>).
   Other makers sell similar lifestyle TVs, such as Hisense and TCL art-style models. Availability and
   features change by year and region, so check the maker's current page before buying.</p>"""),
   ("Is the art free?", """<p>It depends on the maker. Samsung includes some artwork and sells a larger catalogue as a
   subscription. Features differ by model and region, so confirm what your TV includes. Public-domain paintings from
   museums are free to use, and several apps display them.</p>"""),
   ("Get the look on any Google TV", """<p>Most Google TV and Android TV sets have no art mode, but you can get close:
   <a href="/">Art Frame TV</a> shows public-domain masterworks and your own photos in a bevelled mat and frame, with 30
   artworks free. See <a href="/articles/art-mode-without-a-frame-tv">art mode without a Frame TV</a> and
   <a href="/articles/free-art-for-frame-tv">free art for your TV</a>, or compare
   <a href="/articles/art-mode-apps-for-google-tv">art mode apps for Google TV</a>.</p>"""),
   ("Make any TV look less like a TV", """<p>Lower the brightness, turn off motion smoothing, use a warm colour temperature and
   keep a dark border around the artwork. The <a href="/articles/tv-as-digital-photo-frame">digital picture frame guide</a>
   lists the settings.</p>"""),
  ],
  faq=[
   ("What TVs have art mode?",
    "Samsung The Frame is the best known. Some Hisense and TCL models offer art-style modes. Check the maker's current range."),
   ("Is Frame TV art free?",
    "Some art is included and a larger catalogue is a paid subscription on Samsung. Public-domain art is free from other sources."),
   ("Can I get art mode on a regular Google TV?",
    "Not as a built-in feature, but an app such as Art Frame TV shows framed artwork and works as a screensaver."),
   ("Does LG TV have an art mode?",
    "Newer LG TVs have LG Gallery+, with some art free and a larger library by subscription. Android apps do not run on LG's own system, but a plugged-in Google TV streaming device can run them."),
   ("Can I use art mode on a Samsung TV that is not a Frame?",
    "Samsung's Art Mode is built for its art-style TVs. Android apps do not run on Samsung's system, but a plugged-in Google TV streaming device lets you show framed art on it."),
  ]),
 dict(
  slug="install-app-on-google-tv-from-phone",
  kw="how to install apps on google tv from phone", vol=0, kd=0,
  published="2026-11-23", updated="2026-11-23",
  title="Install Art Frame TV on your Google TV from your phone",
  desc="Three ways to install Art Frame TV on a Google TV or Android TV: send it from your phone, search the TV's Google Play Store, or scan a QR code. Fixes for when your TV is missing from the list.",
  intro="""Art Frame TV runs on the television, not on your phone, so a phone is only the remote control for the install.
The quickest route is to tap Install on your phone and pick your TV from the list. If you are already sitting at the TV,
you can search for it there instead. Both take about a minute.""",
  sections=[
   ("Send it from your phone", """<ol>
   <li>On your phone, open the Google Play listing for
   <a href="https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer=utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Darticle">Art Frame TV</a>.</li>
   <li>Tap the arrow beside the Install button, or <strong>Install on more devices</strong>, and choose your TV from the list.</li>
   <li>Tap <strong>Install</strong>. The TV downloads the app in the background, even if it is on standby, and it appears on the
   TV's home screen or in Apps when it finishes.</li>
   </ol>
   <p>The phone must be signed in to the <strong>same Google account</strong> as the TV. The same list is available on
   play.google.com from a computer.</p>"""),
   ("Install it on the TV itself", """<ol>
   <li>On the TV, open <strong>Apps</strong> and choose <strong>Search for apps</strong>, or use the search bar on the home screen.</li>
   <li>Type <strong>Art Frame TV</strong> (use the remote's microphone button if you prefer).</li>
   <li>Open the result and select <strong>Install</strong>, then <strong>Open</strong>.</li>
   </ol>"""),
   ("Scan a QR code", """<p>Open the Play listing on your phone through the camera: point it at a QR code that links to
   <code>play.google.com/store/apps/details?id=team.dsa.artframetv</code>, then follow the steps in the first section.
   This is the easiest route when the link is on a screen or a printed gift card.</p>"""),
   ("My TV is not in the list", """<p>Work through these in order.</p>
   <ul>
   <li><strong>Different account:</strong> the phone and the TV must use the same Google account. On the TV, check
   <strong>Settings → Accounts</strong>; on the phone, tap your profile picture in Play.</li>
   <li><strong>TV asleep or offline:</strong> wake the TV and check it is connected to Wi-Fi. Remote installs wait until it is online.</li>
   <li><strong>Not a Google TV or Android TV:</strong> the app is built for Google TV and Android TV only. Samsung, LG and Roku
   TVs use other app stores and cannot install it. A Chromecast with Google TV or a Google TV Streamer adds it to most other TVs.</li>
   <li><strong>The app says it is not compatible with your phone:</strong> that is expected. Choose your TV in the device list
   instead of installing on the phone.</li>
   </ul>"""),
   ("After installing", """<p>Open Art Frame TV on the TV, pick a frame and an artwork, and make it your screensaver by following the
   <a href="/articles/set-up-art-frame-tv">setup guide</a>. To show your own photos, scan the QR code the app displays on the TV, then pick
   photos on your phone.</p>"""),
  ],
  faq=[
   ("Can I install Art Frame TV on my phone?",
    "No. Art Frame TV is built for Google TV and Android TV. Use your phone only to send the install to your TV."),
   ("How do I install an app on my Google TV from my phone?",
    "Open the app's Google Play listing on your phone, tap Install on more devices, choose your TV, and tap Install. The phone and the TV must be signed in to the same Google account."),
   ("Why is my TV not listed when I install from my phone?",
    "The TV is usually signed in to a different Google account, is offline, or is not a Google TV or Android TV device."),
   ("Is Art Frame TV free?",
    "Yes. It is free to try with 30 artworks included, with no account, ads or trackers. A one-time payment unlocks the rest, with no subscription."),
  ]),
 dict(
  slug="art-mode-apps-for-google-tv",
  kw="art mode tv app", vol=0, kd=0,
  published="2026-11-30", updated="2026-11-30",
  title="Art mode apps for Google TV and Android TV (2026)",
  desc="Apps that put art on a Google TV or Android TV, what each one is for, and which have in-app purchases. Includes Art Frame TV, which we make.",
  intro="""Yes, there are apps that give an ordinary TV an art mode. On Google TV and Android TV the choice depends on what
you want on the wall: framed classics and your own photos, a large catalogue from living artists, or Google's built-in
slideshow. We make Art Frame TV, one of the apps below, so read this as the maker's guide rather than an independent review.""",
  sections=[
   ("The short answer", """<ul>
     <li><strong>For art and photos that look framed:</strong> Art Frame TV, with bevelled mats and frames, and 30 artworks free.</li>
     <li><strong>For photo collages, clocks and local or USB files:</strong> Gallery Mode.</li>
     <li><strong>For a large catalogue of contemporary work:</strong> ARTSTREAM or Artcast.</li>
     <li><strong>For nothing to install:</strong> the Art gallery source in Google TV's Ambient Mode.</li>
   </ul>"""),
   ("Art Frame TV", """<p><a href="/">Art Frame TV</a> mounts public-domain masterworks and your own photos in a
   passe-partout mat and frame. Free with 30 artworks and a screensaver, no account and no ads. Studio Unlock is a one-time
   $5.49 purchase that adds Google Photos and more mats and frames. It has no subscription. Its catalogue is much smaller
   than the streaming services below.</p>"""),
   ("Gallery Mode", """<p>Gallery Mode: Turn TV Into Art describes itself as an art gallery and photo frame for Android TV,
   with 4K artwork, Google Photos albums, collage and clock layouts, background music, and local and USB files. Google Play
   lists in-app purchases.</p>"""),
   ("ARTSTREAM", """<p>ARTSTREAM offers more than 4,000 artworks from over 450 artists, including paintings, photography,
   illustration and digital art, and streams with Chromecast and AirPlay. Google Play lists in-app purchases.</p>"""),
   ("Artcast", """<p>Artcast combines a Smart TV app with a companion phone app, with classical and emerging artists and
   playlists you curate. Google Play lists in-app purchases.</p>"""),
   ("Google TV Ambient Mode", """<p>Already on your TV. Under <strong>Settings → System → Ambient screensaver</strong> you can choose
   Google's art gallery or your Google Photos. There are no mats or frames to choose. See
   <a href="/articles/google-tv-ambient-mode">how to change the ambient screensaver</a>.</p>"""),
   ("How to choose", """<p>Check four things before paying: whether it runs on your TV itself or only casts from a phone,
   whether it is a one-time purchase or a subscription, whether it can start as the screensaver, and whether it shows your own
   photos. Details here were taken from each app's US Google Play listing on 30 November 2026 and can change.</p>"""),
  ],
  faq=[
   ("Is there an app to display art on a TV?",
    "Yes. On Google TV and Android TV, options include Art Frame TV, Gallery Mode, ARTSTREAM and Artcast, plus the built-in art gallery in Ambient Mode."),
   ("What is the best app for displaying art on my TV?",
    "It depends on what you want. We make Art Frame TV, which suits framed classics and your own photos with no subscription. For a large contemporary catalogue, look at ARTSTREAM or Artcast."),
   ("Is there a free art mode app?",
    "Art Frame TV is free with 30 artworks and a screensaver. Google TV's built-in Ambient Mode art gallery is also free."),
   ("How do I get art mode on my TV?",
    "On a Google TV or Android TV, install an art app from the TV's Google Play Store, open it and choose your artwork. To have it start when the TV is idle, set it as the screensaver."),
   ("Can I turn my TV into an art TV?",
    "Yes, for the software side: art, mats and frames. An app cannot add the matte anti-glare panel of a lifestyle TV such as Samsung The Frame."),
  ]),
    dict(slug="google-tv-screensaver-pictures", kw="google tv screensaver images", vol=210, kd=11,
         published="2026-11-30", updated="2026-12-08",
         title="Google TV screensaver pictures: source and how to change",
         desc="Where the Google TV screensaver images come from, who takes them, how to see photo details, and how to swap them for your own photos or framed art.",
         intro="""The default Google TV screensaver pictures are Google's own rotating set, and you can
swap them for your Google Photos, an art gallery or AI art. Here is where they come from and how to change them.""",
         sections=[
          ("Where the pictures come from", """<p>Many of them are not by professional photographers. Google says most are
   snapshots by its own employees. Once a year, staff submit their best shots, a panel of volunteers picks the winners,
   and the new photos join the rotation in January. Google explains this in its
   <a href="https://blog.google/products-and-platforms/platforms/google-tv/google-devices-screensavers-photography/">article about the screensaver photographers</a>.</p>"""),
          ("How to change the pictures", """<p>Go to <strong>Settings → System → Ambient screensaver → Settings</strong> and open
   <strong>Source</strong>. Google lists these choices:</p>
   <ul>
     <li><strong>Google Photos</strong>: photos or albums from your account.</li>
     <li><strong>Art gallery</strong>: featured photos, fine art and more.</li>
     <li><strong>Custom AI Art</strong>: images you generate. It may not appear on every device.</li>
   </ul>
   <p>Names and options vary by device and software version. See
   <a href="/articles/google-tv-ambient-mode">changing the ambient screensaver</a> for the details.</p>"""),
          ("Showing details on screen", """<p>With Google Photos as the source, the settings include on-screen
   information such as time, weather and <strong>Attribution</strong>, which shows or hides the owner's name and album
   name. Google's help page does not describe a location caption for each photo.</p>"""),
          ("Use your own photos", """<p>Choose Google Photos, confirm it is you, and select your albums. If they do
   not show up, try <a href="/articles/google-photos-on-tv">Google Photos on Google TV</a>.</p>"""),
          ("Prefer framed paintings?", """<p><a href="/">Art Frame TV</a>, our app, shows public-domain paintings and
   your own photos inside a mat and frame, with 30 artworks free. Because Google TV does not list third-party apps as
   an Ambient mode source, setting it as the screensaver takes one extra step, covered in the
   <a href="/articles/set-up-art-frame-tv">setup guide</a>.</p>
   <p>Prefer to have it done for you? <a href="/articles/claude-google-tv-screensaver">Use Claude to run the ADB
   commands</a>.</p>"""),
         ],
         faq=[
          ("Where do Google TV screensaver pictures come from?", "Google says most are snapshots taken by its own employees, chosen once a year by a panel of volunteers."),
          ("How do I change the screensaver pictures on Google TV?", "Open Settings, then System, then Ambient screensaver, then Settings, then Source, and pick Google Photos, Art gallery or Custom AI Art if your device offers it."),
          ("Can I use my own pictures as the Google TV screensaver?", "Yes. Choose Google Photos as the source and select the albums you want."),
          ("Can I see who took the photo?", "With Google Photos as the source, the Attribution setting shows or hides the owner's name and album name."),
         ]),
    dict(slug="lg-tv-art-mode", kw="lg tv art mode", vol=70, kd=0,
         published="2026-11-30", updated="2026-11-30",
         title="Does LG TV have an art mode? (2026)",
         desc="LG Gallery+ is LG's art service. Which LG TVs support it, what is free, what the subscription costs, and what to do if your LG TV is older.",
         intro="""Yes, on newer models. LG's art service is called LG Gallery+. It has a small free selection and a
paid subscription for the full library. Details below are from LG's own pages, checked in November 2026.""",
         sections=[
          ("Which LG TVs support Gallery+", """<p>LG says Gallery+ is supported on TVs released in 2025 or later running
   webOS 25 or newer, and that some models may get it through a software update. Availability varies by model and
   region, so check <a href="https://www.lg.com/us/webos/gallery-plus">LG's Gallery+ page</a>.</p>"""),
          ("Is LG art mode free?", """<p>Partly. LG lists 100+ free pieces, updated quarterly. The full library of
   over 5,000 pieces needs a subscription, listed at $5 a month on LG's US page. LG advertises a one-month free trial
   that needs a payment method and converts to paid unless cancelled. Prices and offers differ by country.</p>"""),
          ("Showing your own photos", """<p>LG says Gallery+ can display personal photos from external devices, from
   phones connected through LG ThinQ, or from Google Photos.</p>"""),
          ("If your LG TV does not have it", """<p>LG TVs run webOS, so Android apps cannot be installed on them. You can
   plug a Google TV streaming device into an HDMI port and run an Android TV art app on that, such as our app,
   <a href="/">Art Frame TV</a> (30 artworks free, one-time upgrade). The TV must stay on that HDMI input, and LG's own
   screen saver is separate. Compare <a href="/articles/art-mode-apps-for-google-tv">art mode apps for Google TV</a>.</p>"""),
          ("Make it look more like a picture", """<p>Lower the brightness, use a warm picture mode and show art inside a
   mat. If your TV is an OLED, read the
   <a href="/articles/tv-as-digital-photo-frame">burn-in advice</a> before leaving still images on for long.</p>"""),
         ],
         faq=[
          ("Does LG TV have an art mode?", "Newer LG TVs have LG Gallery+. LG lists support for 2025 and later models on webOS 25 or newer, with some others possibly gaining it by update."),
          ("Is LG Gallery+ free?", "LG offers 100+ free pieces. The full library needs a subscription, listed at $5 a month in the US."),
          ("Can I show my own photos on LG Gallery+?", "Yes. LG lists external devices, LG ThinQ and Google Photos as sources."),
          ("Can I get art mode on an older LG TV?", "Plug in a Google TV streaming device and use an art app on it. Android apps do not run on webOS itself."),
         ]),
    dict(slug="claude-google-tv-screensaver", kw="claude code android tv", vol=0, kd=0,
         published="2026-11-30", updated="2026-11-30",
         title="Use Claude to set your Google TV screensaver with ADB",
         desc="Have Claude Code run the ADB commands that make Art Frame TV your Google TV screensaver: what you need, a prompt to copy, the exact commands and how to undo.",
         intro="""People are using Claude to customise their Google TVs over ADB. You can use it to make
Art Frame TV (getframetv.com) your screensaver, even though Google TV's Ambient mode does not offer other apps.
You approve each command, and one command undoes it.""",
         sections=[
          ("What you need", """<ul>
     <li>A Google TV or Android TV on the same Wi-Fi as your computer.</li>
     <li><a href="https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer=utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Dclaude">Art Frame TV</a> installed on the TV and opened once.</li>
     <li><strong>Claude Code</strong> on the computer. It can run terminal commands with your permission. The ordinary
     Claude chat cannot reach your TV, but it can talk you through the same steps.</li>
     <li><strong>Wireless debugging</strong> on: <strong>Settings → System → About</strong>, click
     <strong>Android TV OS build</strong> seven times, then open <strong>Developer options</strong>.</li>
   </ul>"""),
          ("A prompt to copy", """<pre><code>Set Art Frame TV as the screensaver on my Google TV over ADB.
Follow https://getframetv.com/articles/claude-google-tv-screensaver
First show me the current screensaver setting so I can restore it.
Explain each command before running it, and do not remove or disable any app.
I will give you the pairing address and code from the TV.</code></pre>
   <p>On the TV, open <strong>Wireless debugging → Pair device with pairing code</strong> and give Claude the address
   and code when it asks.</p>"""),
          ("The commands Claude should run", """<p>If <code>adb</code> is missing, Claude can help install Google's
   platform-tools. Replace the example addresses with the ones on your TV; the pairing port and the connect port differ.</p>
   <pre><code>adb pair 192.168.1.50:37215 123456
adb connect 192.168.1.50:41234
adb shell settings get secure screensaver_components
adb shell settings put secure screensaver_components team.dsa.artframetv/.service.ArtFrameDreamService
adb shell settings put secure screensaver_enabled 1
adb shell settings get secure screensaver_components</code></pre>
   <p>The last line should print <code>team.dsa.artframetv/.service.ArtFrameDreamService</code>. If the screensaver
   still does not start, for example on some TCL TVs, see the
   <a href="/articles/set-up-art-frame-tv">setup guide</a> for the auto-start fix and other errors.</p>"""),
          ("How to undo it", """<p>Put back the value from the first check, or clear the setting:</p>
   <pre><code>adb shell settings delete secure screensaver_components</code></pre>
   <p>Turn Wireless debugging off when you are done. A system update can reset the screensaver; if so, run the two
   <code>put</code> commands again.</p>"""),
          ("What others are doing with Claude", """<p>People have shared wider TV clean-ups, for example
   <a href="https://github.com/JohnWayneeee/cleantv" rel="nofollow noopener">CleanTV</a>, a Claude Code skill for
   debloating, and
   <a href="https://medium.com/@mustafagultekinn01/i-cleaned-my-android-tv-using-claude-and-its-actually-smoother-than-when-i-bought-it-cc14ef5369d0" rel="nofollow noopener">one owner's write-up</a>.
   These are third-party projects we have not tested. Removing system apps can break a TV, so read what a script
   does before running it. Our <a href="/articles/debloat-google-tv">debloat guide</a> starts with the safe settings.
   Art Frame TV is not affiliated with Anthropic, the maker of Claude.</p>"""),
         ],
         faq=[
          ("Can Claude set my Google TV screensaver?", "Claude Code can run the ADB commands from your computer, with your approval. The ordinary Claude chat can only guide you."),
          ("Does this need root?", "No. It writes a normal secure setting over ADB."),
          ("Can I make Art Frame TV the Google TV ambient screensaver?", "Google TV's Ambient mode source list does not include other apps. Setting the screensaver component over ADB makes Art Frame TV the screensaver instead."),
          ("How do I undo it?", "Run adb shell settings delete secure screensaver_components, or restore the value you noted before the change."),
         ]),
    # ---- Frame TV alternatives (keyword data: store/seo in the app repo, 2026-12-04) --------
    dict(slug="hisense-canvas-tv-vs-frame-tv", kw="hisense canvas tv", vol=18100, kd=0,
         published="2026-12-04", updated="2026-12-04",
         title="Hisense Frame TV: CanvasTV vs Samsung The Frame (2026)",
         desc="The Hisense frame TV, CanvasTV, vs Samsung The Frame: screen, art library, subscription and software, plus a free way to get the look on your TV.",
         intro="""Hisense's frame TV, the CanvasTV, is the most direct rival to Samsung's The Frame: a matte-screen TV that hangs flat
and shows art when you are not watching. The biggest practical differences are the art library, whether it costs extra,
and which operating system your region's model runs. If you already own a Google TV, you may not need either.""",
         sections=[
          ("The short answer", """<div class="table-wrap"><table>
     <thead><tr><th></th><th>Hisense CanvasTV</th><th>Samsung The Frame</th><th>Google TV + Art Frame TV</th></tr></thead>
     <tbody>
     <tr><td>Matte anti-glare screen</td><td>Yes</td><td>Yes</td><td>Depends on your TV</td></tr>
     <tr><td>Art library</td><td>Built in; size and pricing vary by region</td><td>Some included; full Art Store by subscription</td><td>30 public-domain works free, plus your photos</td></tr>
     <tr><td>Operating system</td><td>Google TV (US); VIDAA (UK, Australia)</td><td>Samsung Tizen</td><td>Google TV or Android TV</td></tr>
     <tr><td>Extra cost for art</td><td>None in the US, per Hisense's spec sheet</td><td>Subscription for the full library</td><td>Free; one-time Studio Unlock for extras</td></tr>
     <tr><td>New TV needed</td><td>Yes</td><td>Yes</td><td>No</td></tr>
     </tbody></table></div>
   <p>Pick a CanvasTV or a Frame if you are buying a new TV anyway and it will face a window. If you are not, an art app on
   the TV you have gets you most of the look for nothing.</p>"""),
          ("What the CanvasTV gets right", """<p>Hisense launched CanvasTV in 2024 as a lifestyle TV with a matte, anti-glare
   panel, a flush wall mount and a magnetic frame, and added larger sizes in 2025. In the US, Hisense's own 2025 spec sheet
   lists Google TV and over 1,000 artworks with no subscription required. That makes the US model cheaper to run than a
   Frame with the full Art Store.</p>"""),
          ("Where it differs by region", """<p>Outside the US the picture changes. Hisense Australia describes CanvasTV as
   running VIDAA, and a UK review from July 2025 found VIDAA there too, with around 300 free artworks and more through a
   paid VIDAA Art tier. VIDAA does not run Android apps, so check your region's spec sheet before you assume Google TV
   apps will install. Features change by model year, so confirm on Hisense's site for your country.</p>"""),
          ("What The Frame still does better", """<p>Samsung has been refining The Frame since 2017. It has the largest
   curated art catalogue through the Samsung Art Store, a motion sensor that turns the screen off when the room is empty,
   and the widest range of third-party bezels. The trade-off is the Art Store subscription if you want the full library.
   See <a href="/articles/samsung-art-store-alternative">what the Art Store costs and the free alternatives</a>.</p>"""),
          ("The option that costs nothing", """<p>If you already own a Google TV or Android TV, including a US CanvasTV,
   <a href="/">Art Frame TV</a> (our app) shows public-domain paintings and your own photos inside a rendered mat and frame,
   and runs as the screensaver. 30 artworks are free with no account, ads or subscription. What it cannot change is your
   panel: a glossy TV still reflects the room. Our guide to
   <a href="/articles/diy-frame-tv">making any TV look like a Frame TV</a> covers the settings and the bezel.</p>"""),
         ],
         faq=[
          ("Does Hisense make a frame TV?", "Yes. Hisense's frame TV is the CanvasTV: a matte-screen TV that mounts flush to the wall, takes magnetic frames and shows art when you are not watching. Hisense launched it in 2024 and added larger sizes in 2025."),
          ("Is the Hisense CanvasTV better than the Samsung Frame?", "It depends on region and budget. In the US the CanvasTV runs Google TV and Hisense says its art needs no subscription. The Frame has the larger curated art library and a motion sensor, but the full Art Store is a subscription."),
          ("Does the Hisense CanvasTV run Google TV?", "In the US, yes, according to Hisense's 2025 spec sheet. In the UK and Australia it runs Hisense's VIDAA system, which does not install Android apps."),
          ("Does the Hisense CanvasTV need an art subscription?", "Hisense's US spec sheet lists over 1,000 artworks with no subscription required. A UK review found a smaller free selection and a paid VIDAA Art tier."),
          ("Can I get the CanvasTV look without buying one?", "Mostly. An art app such as Art Frame TV on a Google TV shows framed art as the screensaver. You will not get the matte panel, which matters most in a bright room."),
          ("Can I install Art Frame TV on a Hisense CanvasTV?", "On the Google TV models, yes, from the TV's Google Play Store. On VIDAA models, plug in a Google TV streaming device and install it there."),
         ]),
    dict(slug="tcl-nxtframe-vs-frame-tv", kw="tcl frame tv", vol=5400, kd=7,
         published="2026-12-04", updated="2026-12-04",
         title="TCL Frame TV (NXTFRAME) vs Samsung Frame: which art TV?",
         desc="The TCL frame TV (NXTFRAME, now NXTVISION in the US) is a Google TV with a matte screen and free art. How it compares with The Frame, and a cheaper route.",
         intro="""TCL's answer to The Frame is NXTFRAME, a Google TV with a matte, anti-glare screen, a flush wall mount and a
free art collection. TCL's US site now sells its frame TVs under the NXTVISION name; elsewhere, and on many retailer
listings, they are still NXTFRAME. Because they run Google TV, they are also the art TVs that work best with Android art apps. Here is how it
compares, and what you can do if you do not want a new TV.""",
         sections=[
          ("The short answer", """<p>NXTFRAME suits someone who wants Google TV and a matte art TV without an art
   subscription. The Frame suits someone who wants Samsung's larger curated catalogue and its motion sensor and does not mind
   paying for the Art Store. Both cost more than an ordinary TV of the same size.</p>"""),
          ("What the TCL frame TV includes", """<ul>
     <li><strong>Google TV.</strong> The full Google Play Store, so art and screensaver apps install as normal.</li>
     <li><strong>Ultra matte anti-glare screen</strong> and a <strong>flush wall mount included</strong>, according to TCL's US listing.</li>
     <li><strong>Free art.</strong> At launch in 2024, TCL said the whole collection, a few hundred works plus animated scenes
     and clocks, was free rather than a subscription.</li>
     <li><strong>Magnetic frames</strong> sold to change the look.</li>
   </ul>
   <p>9to5Google reported new NXTFRAME models in September 2026 starting at $899. Prices move a lot with sales, so check TCL or
   a retailer before buying.</p>"""),
          ("How it compares with The Frame", """<div class="table-wrap"><table>
     <thead><tr><th></th><th>TCL NXTFRAME</th><th>Samsung The Frame</th></tr></thead>
     <tbody>
     <tr><td>Software</td><td>Google TV</td><td>Samsung Tizen</td></tr>
     <tr><td>Android art apps</td><td>Install from Google Play</td><td>Not supported</td></tr>
     <tr><td>Art library</td><td>Included free (per TCL at launch)</td><td>Some included; full Art Store by subscription</td></tr>
     <tr><td>Matte screen</td><td>Yes</td><td>Yes</td></tr>
     <tr><td>Track record</td><td>Since 2024</td><td>Since 2017</td></tr>
     </tbody></table></div>"""),
          ("Add framed art and your photos", """<p>On an NXTFRAME, or any Google TV, <a href="/">Art Frame TV</a> (our
   app) mounts public-domain paintings and your own Google Photos in a bevelled passe-partout mat and frame, and runs as the
   screensaver. 30 artworks are free. See the <a href="/articles/set-up-art-frame-tv">setup guide</a> to make it start
   when the TV is idle.</p>"""),
          ("Not buying a new TV?", """<p>The matte panel is the one thing software cannot copy. Everything else, framed art
   on the idle screen, mats and a warm low-brightness picture, works on a TV you already own. Start with
   <a href="/articles/diy-frame-tv">the DIY Frame TV guide</a> or compare
   <a href="/articles/samsung-frame-tv-alternative">all the Frame TV alternatives</a>.</p>"""),
         ],
         faq=[
          ("Does TCL make a frame TV?", "Yes. TCL's frame TV is sold as NXTFRAME, and in the US now as NXTVISION: a Google TV with a matte anti-glare screen, a flush wall mount, magnetic frames and a free art collection."),
          ("Is TCL NXTFRAME a good alternative to the Samsung Frame?", "Yes, if you want Google TV and free art. It has a matte anti-glare screen and a flush mount like The Frame. The Frame has the longer track record and a larger curated art store."),
          ("Does TCL NXTFRAME run Google TV?", "Yes. TCL sells it as a Google TV, so apps from Google Play, including art apps, install on it."),
          ("Is the art on TCL NXTFRAME free?", "At launch TCL said its whole art collection was free, unlike Samsung's subscription Art Store. Check the current model's listing."),
          ("Can I install Art Frame TV on a TCL NXTFRAME?", "Yes. Install it from the TV's Google Play Store, then set it as the screensaver."),
         ]),
    dict(slug="samsung-art-store-alternative", kw="samsung art store subscription", vol=2400, kd=0,
         published="2026-12-04", updated="2026-12-04",
         title="Samsung Art Store: cost and free alternatives (2026)",
         desc="What the Samsung Art Store subscription costs, what you get without it, and free ways to put framed art on a Frame TV or any Google TV.",
         intro="""The Samsung Art Store is a subscription that unlocks Samsung's full art library on The Frame and, since 2026,
some other Samsung TVs. Reports in late 2026 put it at $4.99 a month or $49.99 a year in the US. You do not need it to show
art: The Frame displays your own uploads for free, and plenty of museum art is public domain.""",
         sections=[
          ("What the Art Store costs", """<p>SamMobile reported US pricing of $4.99 a month or $49.99 a year in October 2026.
   Samsung's UK announcement listed £3.99 a month or £39.99 a year. Prices and trials vary by country, and Samsung's own
   support pages do not list a price, so check the Art Store menu on your TV.</p>"""),
          ("What you get without subscribing", """<ul>
     <li>A small selection of included artworks, which varies by model and region.</li>
     <li>Your own photos and images, uploaded with the SmartThings app or a USB stick.</li>
     <li>Art Mode itself, the mats and the motion sensor. These do not need the subscription.</li>
   </ul>"""),
          ("Free art for a Frame TV", """<p>Major museums publish high-resolution public-domain paintings that you can
   download and upload to The Frame at no cost. Our guide to <a href="/articles/free-art-for-frame-tv">free Frame TV
   art</a> lists the collections and the right image size.</p>"""),
          ("If your TV is not a Samsung", """<p>The Art Store only runs on Samsung TVs. On a Google TV or Android TV,
   <a href="/">Art Frame TV</a> (our app) shows 30 public-domain masterworks free in a rendered mat and frame, and a one-time
   Studio Unlock adds your Google Photos and more frames, with no subscription. Other options, some with large paid
   catalogues, are compared in <a href="/articles/art-mode-apps-for-google-tv">art mode apps for Google TV</a>.</p>"""),
          ("Is it worth subscribing?", """<p>If you want a rotating, curated catalogue of contemporary and licensed work on a
   Frame, the subscription is the easiest route. If you mostly want famous paintings or family photos, you can skip it.
   Cancel through your Samsung account before a trial renews.</p>"""),
         ],
         faq=[
          ("How much is the Samsung Art Store?", "Reported US pricing in October 2026 was $4.99 a month or $49.99 a year. Samsung's UK pricing was £3.99 a month or £39.99 a year. Check the Art Store menu on your TV for your country."),
          ("Can I use a Frame TV without the Art Store?", "Yes. Art Mode works with the included artworks and with your own photos uploaded through SmartThings or USB."),
          ("Is there a free alternative to the Samsung Art Store?", "Yes. Public-domain paintings from museum open-access collections are free to download and upload. On Google TV, Art Frame TV shows 30 framed artworks free."),
          ("Does the Samsung Art Store work on other TVs?", "No. It is a Samsung service. Other brands have their own art services, and Google TV can run art apps."),
         ]),
    dict(slug="diy-frame-tv", kw="diy frame tv", vol=2900, kd=0,
         published="2026-12-04", updated="2026-12-04",
         title="DIY Frame TV: make any TV look like a picture frame",
         desc="Turn the TV you own into a Frame-style picture frame: a bezel or DIY wooden frame, a flush mount, the right picture settings, and framed art on the idle screen.",
         intro="""You can make an ordinary TV look like a picture frame for a fraction of what an art TV costs. It takes four
parts: a frame around the edge, a mount that pulls the TV close to the wall, a picture tuned to look like paper, and art
that is matted and framed on screen. Only the matte panel of a real art TV is out of reach.""",
         sections=[
          ("What you need", """<ul>
     <li><strong>A frame for the edge:</strong> a ready-made bezel for your TV size, or a DIY moulding frame.</li>
     <li><strong>A low-profile or flush wall mount.</strong></li>
     <li><strong>A way to hide the cable:</strong> an in-wall kit or a paintable raceway.</li>
     <li><strong>An art app:</strong> on Google TV or Android TV, <a href="/">Art Frame TV</a> is free with 30 artworks.</li>
   </ul>"""),
          ("1. Frame the edge", """<p>Ready-made bezels clip or stick to the TV and are sold by size, typically from
   around $100. A DIY frame is picture-frame moulding cut with mitred corners and fixed to a thin backer, not to the TV.
   Leave a gap at the sides and top for ventilation and never cover the vents or the IR receiver.</p>"""),
          ("2. Mount it flat", """<p>A slim or flush mount takes the TV close to the wall so it reads as a picture rather
   than an appliance. Hang it at picture height, with the centre around eye level, not above a fireplace if you can help
   it.</p>"""),
          ("3. Tune the picture to look like paper", """<ul>
     <li>Backlight or brightness at <strong>25–35%</strong>.</li>
     <li><strong>Warm</strong> colour temperature or Filmmaker Mode.</li>
     <li>Motion smoothing and dynamic contrast <strong>off</strong>.</li>
   </ul>
   <p>This step does more than any hardware. A full-brightness TV glows; a dim, warm one looks lit by the room.</p>"""),
          ("4. Put framed art on the idle screen", """<p>Showing a painting full screen still looks like a TV. A
   bevelled passe-partout mat with a heavier bottom border, the way framers cut them, is what makes it read as a print.
   Art Frame TV renders that mat and frame and runs as the screensaver. See
   <a href="/articles/what-is-a-passe-partout">what a passe-partout is</a> and the
   <a href="/articles/set-up-art-frame-tv">setup guide</a>.</p>"""),
          ("What DIY cannot fix", """<p>A glossy panel reflects windows and lamps. Place the TV away from direct light, or
   if it must face a window, that is the case for a matte art TV. Compare
   <a href="/articles/hisense-canvas-tv-vs-frame-tv">Hisense CanvasTV</a>,
   <a href="/articles/tcl-nxtframe-vs-frame-tv">TCL NXTFRAME</a> and
   <a href="/articles/is-the-frame-tv-worth-it">whether The Frame is worth it</a>. On an OLED, read the
   <a href="/articles/tv-as-digital-photo-frame">burn-in advice</a> before leaving art on for hours.</p>"""),
         ],
         faq=[
          ("Can I make my TV look like a Frame TV?", "Yes, mostly. Add a bezel or frame, mount it flat, lower the brightness to 25-35% with a warm picture mode, and show art in a mat and frame. Only the matte anti-glare panel cannot be copied."),
          ("How do you put a frame around a TV?", "Use a ready-made bezel sold for your screen size, or build a mitred moulding frame on a backer. Keep the vents and the remote's IR receiver clear."),
          ("What app makes a TV look like a picture frame?", "On Google TV and Android TV, Art Frame TV shows paintings and your photos in a rendered mat and frame and runs as the screensaver. 30 artworks are free."),
          ("Is a DIY Frame TV cheaper than buying one?", "Usually. A bezel and an app cost far less than the price gap between an art TV and a standard TV of the same size."),
         ]),
    dict(slug="is-the-frame-tv-worth-it", kw="is the frame tv worth it", vol=260, kd=2,
         published="2026-12-04", updated="2026-12-04",
         title="Is the Samsung Frame TV worth it? An honest answer",
         desc="When Samsung's The Frame is worth the premium over a regular TV, when it is not, and the cheaper ways to get most of the look.",
         intro="""The Frame is worth it if your TV will face a window or bright room and you want it to vanish into the wall
as art. It is less worth it if you mainly watch films in a dim room, or if what you want is framed art on the idle
screen, which a cheaper TV and an app can do. We make an art app, so weigh that, but here is the trade-off.""",
         sections=[
          ("What you pay extra for", """<ul>
     <li><strong>The matte anti-glare screen.</strong> The real hardware advantage. It looks like paper in a bright room.</li>
     <li><strong>The slim design and flush mount.</strong></li>
     <li><strong>Art Mode with a motion sensor</strong> that turns the screen off when nobody is there.</li>
     <li><strong>The Samsung Art Store</strong>, which is an extra
     <a href="/articles/samsung-art-store-alternative">subscription</a> for the full library.</li>
   </ul>"""),
          ("Frame TV vs a regular TV", """<p>For watching, a regular TV at the same price usually has the better picture,
   because part of The Frame's price goes on design. A matte screen also lifts blacks slightly in a dark room. For showing
   art, The Frame wins in daylight; in a dim or evening room the gap is much smaller.</p>"""),
          ("It is worth it if", """<ul>
     <li>The TV will hang opposite a window or in a bright living room.</li>
     <li>It will be off or showing art most of the day.</li>
     <li>You are buying a new TV anyway.</li>
   </ul>"""),
          ("It is probably not worth it if", """<ul>
     <li>You already own a decent TV and mainly want art on it when idle.</li>
     <li>You watch mostly in a dark room and care about contrast first.</li>
     <li>You would not pay for the Art Store and do not want to upload your own images.</li>
   </ul>"""),
          ("Cheaper ways to get most of the look", """<p>Art TVs from other makers, such as the
   <a href="/articles/hisense-canvas-tv-vs-frame-tv">Hisense CanvasTV</a> and
   <a href="/articles/tcl-nxtframe-vs-frame-tv">TCL NXTFRAME</a>, include their art at no extra cost in some regions. Or keep
   your TV: add a bezel, lower the brightness and run <a href="/">Art Frame TV</a> on Google TV for framed art as the
   screensaver. The <a href="/articles/diy-frame-tv">DIY Frame TV guide</a> walks through it.</p>"""),
         ],
         faq=[
          ("Is the Samsung Frame TV worth the money?", "It is worth it if the TV faces a bright room and will show art most of the day, because its matte screen hides reflections. If you mostly watch in a dim room, a regular TV gives a better picture for the price."),
          ("What is the difference between a Frame TV and a regular TV?", "The Frame adds a matte anti-glare screen, a slim flush-mount design, Art Mode with a motion sensor and access to the Samsung Art Store. A regular TV of the same price usually has the better picture for films."),
          ("Do you have to pay for art on the Frame TV?", "No for your own photos and the included works. The full Samsung Art Store library is a subscription."),
          ("What is a cheaper alternative to the Frame TV?", "Hisense CanvasTV and TCL NXTFRAME are rival art TVs. To keep your current TV, add a bezel and use an art app such as Art Frame TV on Google TV."),
         ]),
 dict(
  slug="new-year-countdown-for-pubs-and-bars",
  kw="new year countdown for pub tv", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="New Year countdown for a pub or bar TV",
  desc="Put a New Year countdown with fireworks on a pub or bar TV. It runs on Google TV or Android TV, counts to midnight in any time zone and needs no one to press play.",
  intro="""<strong>To run a New Year countdown on a pub or bar TV, you need a Google TV or Android TV and the Art Frame TV app.</strong>
The countdown is part of the app's one-time Studio Unlock, not the free version. It counts to midnight on the TV's own clock, so it is right in any
time zone, and it shows over a fireworks film that nobody has to start.""",
  sections=[
   ("What you need", """<ul>
     <li>A TV running <strong>Google TV or Android TV</strong>, or a streaming box such as Chromecast with Google TV or an Nvidia Shield plugged into it.</li>
     <li><a href="/">Art Frame TV</a> from Google Play. The app is free, with 30 artworks.</li>
     <li><strong>Studio Unlock</strong>, a one-time purchase of $5.49 in the US (the price varies by country) with no subscription. The New Year countdown is part of it. It is not included in the free version.</li>
   </ul>
   <p>A TV with no Google TV or Android TV, such as a Samsung Tizen or LG webOS set, cannot run the app. Plug in a Google TV streaming box instead.</p>"""),
   ("Set it up before opening time", """<ol>
     <li>Install Art Frame TV from Google Play on the TV, or <a href="/articles/install-app-on-google-tv-from-phone">send it from your phone</a>.</li>
     <li>Open the app, press the remote's centre button to open the Studio and buy Studio Unlock.</li>
     <li>Choose <strong>New Year countdown</strong>.</li>
   </ol>
   <p>Gold-and-ivory numbers count the days, hours, minutes and seconds to midnight. In the last minute only the seconds remain, large enough to
   read from the far end of the bar. At midnight the TV shows <strong>Happy New Year</strong> and the new year for 30 minutes, then goes back to your art.</p>"""),
   ("Make it run without anyone touching it", """<p>Set Art Frame TV as the TV's screensaver and the countdown appears whenever the screen is idle. Staff do not
   need to find a remote at 11:55 pm. On most Android TV devices choose <strong>Settings → Device Preferences → Screen saver</strong>. Google TV hides this
   list, so follow the <a href="/articles/set-up-art-frame-tv">setup guide</a>. You can also switch it from a phone, using the page whose code is
   shown in the Studio.</p>
   <p>The screensaver only starts when the TV is idle. If the TV is showing sport or a stream, switch to the home screen at the point you want the
   countdown on show.</p>"""),
   ("Why not a YouTube countdown?", """<p>A YouTube countdown is set to one time zone and has to be started at the right moment. Adverts can land at the
   worst time. A countdown that runs from the TV counts to your own midnight, not New York's or London's. The trade-off: it has no Times Square
   broadcast and no music. See <a href="/articles/new-year-countdown-screen-options">every way to put a countdown on a screen</a> and
   <a href="/articles/new-year-screensaver-for-tv">the New Year screensaver in more detail</a>.</p>"""),
   ("Before the big night", """<ul>
     <li>Test it a few days ahead. Check that the TV's clock and time zone are right under <strong>Settings → System → Date &amp; time</strong>.</li>
     <li>Install the app and check the screensaver start delay while the TV is on a stable Wi-Fi connection.</li>
     <li>The countdown moves slightly every minute and the fireworks are always moving, so nothing sits in one place for long on a TV that stays on all evening.</li>
     <li>Put the TV where the whole room can see it. See <a href="/articles/fireworks-on-tv-at-midnight">fireworks on a TV at midnight</a> for picture settings.</li>
   </ul>"""),
  ],
  faq=[
   ("Is the New Year countdown free?",
    "No. Art Frame TV is free with 30 artworks, but the New Year countdown is part of the one-time Studio Unlock. There is no subscription."),
   ("Does it work in any time zone?",
    "Yes. It counts down to midnight on the TV's own clock, so it is correct wherever the pub or bar is."),
   ("Does the TV need to be a Google TV?",
    "It needs Google TV or Android TV. A streaming box that runs Google TV, plugged into any TV, works too."),
   ("Does someone have to press play at midnight?",
    "No. Once the countdown is chosen and the app is the screensaver, it starts when the TV goes idle and shows Happy New Year at midnight."),
  ]),
 dict(
  slug="new-year-house-party-countdown-tv",
  kw="new year party countdown tv", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="New Year's Eve party countdown on your TV",
  desc="Run a New Year house-party countdown on your TV: numbers to midnight over fireworks, set from your phone, with no video to find. Needs Google TV or Android TV.",
  intro="""<strong>For a house party, put the countdown on the TV before guests arrive and leave it running.</strong>
On a Google TV or Android TV, Art Frame TV counts down to your local midnight over a fireworks film, then wishes everyone a Happy New Year. The countdown is part of
the one-time Studio Unlock, so it is a small purchase, not a free feature.""",
  sections=[
   ("The 5-minute setup", """<ol>
     <li>Install <a href="/">Art Frame TV</a> from Google Play on the TV. The app is free, with 30 artworks.</li>
     <li>Buy <strong>Studio Unlock</strong> in the Studio. It is a one-time purchase with no subscription.</li>
     <li>Choose <strong>New Year countdown</strong>.</li>
     <li>Optionally make the app the TV's screensaver so the countdown starts by itself. See the <a href="/articles/set-up-art-frame-tv">setup guide</a>.</li>
   </ol>"""),
   ("Be the host, not the remote", """<p>Open the app's phone page from the code shown in the Studio and pick the countdown from your phone. The TV switches
   straight away, so you do not have to look for the remote while guests are arriving. The same page is handy for switching back to art afterwards.</p>"""),
   ("Plan the evening", """<div class="table-wrap"><table>
     <thead><tr><th>Time</th><th>On the TV</th></tr></thead>
     <tbody>
       <tr><td>Guests arrive</td><td>The countdown, already running, or your <a href="/articles/christmas-art-for-tv">festive art</a></td></tr>
       <tr><td>11:50 pm</td><td>Turn the music down and check the TV is on the countdown</td></tr>
       <tr><td>Last minute</td><td>Only the seconds are shown, large, for counting out loud</td></tr>
       <tr><td>Midnight</td><td>Happy New Year and the new year, shown for 30 minutes</td></tr>
       <tr><td>After</td><td>Back to your art or <a href="/articles/fireplace-screensaver-for-tv">fireplace</a></td></tr>
     </tbody>
   </table></div>"""),
   ("If your guests are in another time zone", """<p>The countdown follows the TV's clock. If you also want to mark midnight for family
   elsewhere, see our <a href="/articles/new-year-eve-time-zones-countdown">New Year's Eve time zones guide</a> for when each place reaches midnight.</p>"""),
   ("Alternatives", """<p>If you do not want to buy anything, a free countdown video on YouTube works, as long as you start it at the right time. Compare
   <a href="/articles/new-year-countdown-screen-options">the options</a>, or read about the
   <a href="/articles/new-year-screensaver-for-tv">New Year countdown screensaver</a>.</p>"""),
  ],
  faq=[
   ("Can I put a New Year countdown on my TV?",
    "Yes, on Google TV or Android TV. Art Frame TV's New Year countdown counts to midnight over fireworks. It is part of the one-time Studio Unlock."),
   ("Is it free?",
    "The app is free with 30 artworks, but the countdown needs the one-time Studio Unlock."),
   ("Can I start it from my phone?",
    "Yes. Use the app's phone page, opened with the code shown in the Studio, and pick the countdown there."),
   ("What happens after midnight?",
    "The TV shows Happy New Year and the new year for 30 minutes, then goes back to your art."),
  ]),
 dict(
  slug="new-year-countdown-screen-options",
  kw="new year countdown screen for tv", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="New Year's Eve countdown on a TV: 5 ways compared",
  desc="Five ways to show a New Year countdown on a TV: YouTube, a live broadcast, casting, a website and Art Frame TV on Google TV. Cost, time zone and effort compared.",
  intro="""<strong>The simplest countdown is a YouTube video. The most hands-off is an app that counts to your own midnight.</strong>
Here are the five realistic ways to put a countdown on a TV, what each costs and where each can go wrong.""",
  sections=[
   ("The options at a glance", """<div class="table-wrap"><table>
     <thead><tr><th>Option</th><th>Cost</th><th>Right time zone?</th><th>Effort</th></tr></thead>
     <tbody>
       <tr><td>YouTube countdown video</td><td>Free, may show adverts</td><td>Only if made for your zone</td><td>Find it and press play on time</td></tr>
       <tr><td>Live TV broadcast</td><td>Free to air in most places</td><td>Usually your country</td><td>Tune in, no choice of look</td></tr>
       <tr><td>Cast from a phone or laptop</td><td>Free</td><td>Depends on the page</td><td>Phone must stay awake</td></tr>
       <tr><td>A countdown website in the TV browser</td><td>Free</td><td>Uses the device clock</td><td>Type the address, keep the screen on</td></tr>
       <tr><td><strong>Art Frame TV</strong> on Google TV or Android TV</td><td>App free; countdown needs Studio Unlock</td><td>Yes, TV clock</td><td>Set once, runs by itself</td></tr>
     </tbody>
   </table></div>"""),
   ("1. A YouTube countdown video", """<p>Free, and fine for a short countdown. The risks are the ones that bite at midnight:
   it was made for one time zone, you must press play at the right moment, and adverts can interrupt. We publish a free 10-minute countdown video
   for people without Google TV, and the <a href="/articles/new-year-screensaver-for-tv">New Year screensaver guide</a> has it.</p>"""),
   ("2. A live broadcast", """<p>Best if you want the real thing: a presenter, the crowd and fireworks from the city. You cannot choose the look and it only
   suits the zone it is broadcast in.</p>"""),
   ("3. Casting from a phone or laptop", """<p>Works with a site or video on the screen, but the phone has to stay awake and connected, and notifications can
   appear on the big screen.</p>"""),
   ("4. A countdown website", """<p>A web page in the TV's browser uses the device clock, so the time is right. TV browsers can be fiddly, the screen
   may go idle, and you rely on the page staying up.</p>"""),
   ("5. An app that counts to your midnight", """<p><a href="/">Art Frame TV</a> counts days, hours, minutes and seconds to midnight on the TV's own clock,
   over a fireworks film, then shows Happy New Year for 30 minutes. It needs a Google TV or Android TV and the one-time Studio Unlock. It is
   not free, and it has no live broadcast. Setup is in the guide for
   <a href="/articles/new-year-countdown-for-pubs-and-bars">pubs and bars</a> and for a
   <a href="/articles/new-year-house-party-countdown-tv">house party</a>.</p>"""),
   ("Which should you choose?", """<ul>
     <li><strong>Want the broadcast:</strong> tune in to it.</li>
     <li><strong>No Google TV and no budget:</strong> a YouTube video, tested earlier.</li>
     <li><strong>Hosting, or a venue, and want it hands-off:</strong> a countdown that runs on the TV.</li>
   </ul>
   <p>Read <a href="/articles/new-year-eve-time-zones-countdown">the time zones guide</a> before picking any video made for one place.</p>"""),
  ],
  faq=[
   ("What is the easiest way to show a New Year countdown on a TV?",
    "Play a countdown video on YouTube, as long as you start it at the right moment and it matches your time zone."),
   ("What is the most hands-off way?",
    "An app on Google TV or Android TV that counts to the TV's own midnight and runs as the screensaver, such as Art Frame TV with Studio Unlock."),
   ("Is Art Frame TV's countdown free?",
    "No. The app is free, with 30 artworks, but the New Year countdown is part of the one-time Studio Unlock."),
   ("Do I need a smart TV?",
    "For an app, you need Google TV or Android TV. For a video, any TV that can play YouTube or cast will do."),
  ]),
 dict(
  slug="fireworks-on-tv-at-midnight",
  kw="fireworks on tv new year", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="Fireworks on your TV at midnight: how to set it up",
  desc="Show fireworks on your TV at New Year's midnight on Google TV or Android TV: a looping fireworks film behind a countdown, what to set on the TV and what is free.",
  intro="""<strong>For fireworks on the TV at midnight, run the New Year countdown on Google TV or Android TV.</strong>
Art Frame TV shows a looping fireworks film behind the numbers, then Happy New Year at midnight. The countdown is part of the one-time Studio Unlock; the rest of the app is free.""",
  sections=[
   ("What you get", """<p>A looping fireworks film runs behind gold-and-ivory numbers counting to midnight. In the last minute only the seconds remain. At midnight the TV shows
   <strong>Happy New Year</strong> and the new year for 30 minutes, then returns to your art. Set up is in the
   <a href="/articles/new-year-screensaver-for-tv">New Year screensaver guide</a>.</p>"""),
   ("Get the picture right", """<ul>
     <li>Try a <strong>Cinema or Movie</strong> picture mode if the fireworks look washed out, and a brighter one if the room is bright.</li>
     <li>Turn off motion smoothing if fast bursts look unnatural.</li>
     <li>Keep the TV's backlight up for an evening party and lower it afterwards.</li>
   </ul>
   <p>Menu names differ between TV makers.</p>"""),
   ("Make it work without a remote", """<p>Make the app the screensaver (<a href="/articles/set-up-art-frame-tv">how</a>) so the fireworks begin when the TV
   is idle. You can also pick the countdown from your phone.</p>"""),
   ("A free option", """<p>If you do not have Studio Unlock, YouTube has plenty of fireworks videos. Pick one and start it early so adverts do not hit at midnight. Our
   <a href="/articles/new-year-countdown-screen-options">countdown options guide</a> compares the ways to do it.</p>"""),
   ("For pubs and parties", """<p>The same setup works for a venue, see
   <a href="/articles/new-year-countdown-for-pubs-and-bars">pubs and bars</a>, or a <a href="/articles/new-year-house-party-countdown-tv">house party</a>.</p>"""),
  ],
  faq=[
   ("How do I show fireworks on my TV at midnight?",
    "Use a New Year countdown over a fireworks film. On Google TV or Android TV, Art Frame TV's countdown does this and shows Happy New Year at midnight."),
   ("Is it free?",
    "The countdown with fireworks is part of the one-time Studio Unlock. The app itself is free with 30 artworks."),
   ("Does it work in my time zone?",
    "Yes. It counts down to midnight on the TV's own clock."),
   ("What happens after midnight?",
    "It shows Happy New Year for 30 minutes, then goes back to your art."),
  ]),
 dict(
  slug="new-year-eve-time-zones-countdown",
  kw="new year time zones", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="New Year's Eve time zones: when is midnight where?",
  desc="When midnight arrives in each time zone on New Year's Eve, in London time, and how to get a TV countdown that is right for yours.",
  intro="""<strong>New Year arrives first in Kiribati's Line Islands and last at Baker Island, 26 hours later.</strong>
This table gives midnight in major cities as London time (GMT), and then shows how to get a TV countdown that matches your own clock.""",
  sections=[
   ("Midnight around the world, in London time", """<div class="table-wrap"><table>
     <thead><tr><th>Place</th><th>UTC offset</th><th>Midnight is at this London time</th></tr></thead>
     <tbody>
       <tr><td>Kiritimati (Kiribati)</td><td>UTC+14</td><td>10:00 on 31 Dec</td></tr>
       <tr><td>Auckland</td><td>UTC+13</td><td>11:00 on 31 Dec</td></tr>
       <tr><td>Sydney</td><td>UTC+11</td><td>13:00 on 31 Dec</td></tr>
       <tr><td>Tokyo</td><td>UTC+9</td><td>15:00 on 31 Dec</td></tr>
       <tr><td>Delhi</td><td>UTC+5:30</td><td>18:30 on 31 Dec</td></tr>
       <tr><td>Dubai</td><td>UTC+4</td><td>20:00 on 31 Dec</td></tr>
       <tr><td>Berlin, Paris</td><td>UTC+1</td><td>23:00 on 31 Dec</td></tr>
       <tr><td>London</td><td>UTC+0</td><td>00:00 on 1 Jan</td></tr>
       <tr><td>São Paulo</td><td>UTC-3</td><td>03:00 on 1 Jan</td></tr>
       <tr><td>New York</td><td>UTC-5</td><td>05:00 on 1 Jan</td></tr>
       <tr><td>Chicago</td><td>UTC-6</td><td>06:00 on 1 Jan</td></tr>
       <tr><td>Los Angeles</td><td>UTC-8</td><td>08:00 on 1 Jan</td></tr>
       <tr><td>Honolulu</td><td>UTC-10</td><td>10:00 on 1 Jan</td></tr>
       <tr><td>Baker Island</td><td>UTC-12</td><td>12:00 on 1 Jan</td></tr>
     </tbody>
   </table></div>
   <p>These are standard-time offsets, which apply on 31 December. Some places use half-hour or 45-minute offsets, so check your own.</p>"""),
   ("Why a video can be wrong for you", """<p>A countdown video is made for one time zone. Started at the wrong moment, it ends at someone else's midnight.
   A countdown that counts to the time on your own TV avoids the problem.</p>"""),
   ("A countdown that follows your TV's clock", """<p>On Google TV or Android TV, <a href="/">Art Frame TV</a> counts to midnight on the TV's own clock, over fireworks, then shows
   Happy New Year for 30 minutes. It is part of the one-time Studio Unlock. See the
   <a href="/articles/new-year-screensaver-for-tv">New Year screensaver guide</a>.</p>
   <p>Check <strong>Settings → System → Date &amp; time</strong> on the TV: the time zone should be set automatically or to your place.</p>"""),
   ("If you celebrate with family elsewhere", """<p>Use the table to see when they reach midnight, and plan a call at that moment. Compare
   <a href="/articles/new-year-countdown-screen-options">the ways to show a countdown</a> or use a
   <a href="/articles/new-year-house-party-countdown-tv">house party setup</a>.</p>"""),
  ],
  faq=[
   ("Where does New Year arrive first?",
    "In Kiribati's Line Islands, such as Kiritimati, at UTC+14, which is 10:00 London time on 31 December."),
   ("Where does New Year arrive last?",
    "At Baker Island, at UTC-12, which is 12:00 London time on 1 January."),
   ("Will a TV countdown be right in my time zone?",
    "Art Frame TV counts down to midnight on the TV's own clock, so it is right wherever the TV is set."),
   ("Is the countdown free?",
    "The app is free with 30 artworks. The New Year countdown is part of the one-time Studio Unlock."),
  ]),
 dict(
  slug="samsung-frame-vs-art-frame-tv",
  kw="samsung frame tv vs art frame tv app", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="Samsung Frame TV vs the Art Frame TV app",
  desc="Samsung's The Frame is the original art TV. Art Frame TV is an app that brings a similar framed-art look to any Google TV or Android TV. What each is and what differs.",
  intro="""<strong>The Samsung Frame is the original art TV; Art Frame TV is an app that gives a similar framed-art look on a Google TV or Android TV.</strong>
They are different things at different prices. We are not affiliated with Samsung, and this page says where The Frame is better.""",
  sections=[
   ("The short comparison", """<div class="table-wrap"><table>
     <thead><tr><th></th><th>Samsung The Frame</th><th>Art Frame TV app</th></tr></thead>
     <tbody>
       <tr><td>What it is</td><td>A TV with an art mode</td><td>An app for Google TV and Android TV</td></tr>
       <tr><td>Hardware</td><td>Matte anti-glare panel, slim design, motion sensor</td><td>Uses the TV you own</td></tr>
       <tr><td>Art</td><td>Samsung Art Store plus your own</td><td>30 artworks free, your photos with Studio Unlock</td></tr>
       <tr><td>Price</td><td>The cost of a TV</td><td>Free; Studio Unlock is a one-time purchase</td></tr>
       <tr><td>Subscription</td><td>For the full Art Store</td><td>None</td></tr>
     </tbody>
   </table></div>"""),
   ("Where The Frame is better", """<p>The matte anti-glare screen is the real hardware advantage, most of all opposite a window.
   The Frame also has the slim mount and a motion sensor. An app cannot add these. See
   <a href="/articles/is-the-frame-tv-worth-it">whether The Frame is worth it</a>.</p>"""),
   ("Where an app makes sense", """<p>If you already own a Google TV or Android TV, you can have framed art on the idle screen for little or no cost.
   Art Frame TV places artworks in a rendered frame and mat, and works as the screensaver. Studio Unlock adds your own photos and extras such as the
   <a href="/articles/new-year-screensaver-for-tv">New Year countdown</a>.</p>"""),
   ("Which should you pick?", """<ul>
     <li><strong>Buying a new TV for a bright room:</strong> The Frame is worth a look.</li>
     <li><strong>Already own a Google TV or Android TV:</strong> try the app first.</li>
   </ul>
   <p>For all the options, see <a href="/articles/samsung-frame-tv-alternative">Samsung Frame TV alternatives</a> and
   <a href="/articles/samsung-frame-alternative-any-google-tv">a Samsung Frame alternative for any Google TV</a>.</p>"""),
  ],
  faq=[
   ("Is Art Frame TV made by Samsung?",
    "No. Art Frame TV is an independent app and is not affiliated with Samsung. It runs on Google TV and Android TV."),
   ("Can the Art Frame TV app replace a Samsung Frame?",
    "It gives a similar framed-art look on a TV you own. It cannot replace the matte panel or motion sensor."),
   ("Is the app free?",
    "Yes, with 30 artworks. Studio Unlock is a one-time purchase that adds your own photos and extras. There is no subscription."),
   ("Does it run on a Samsung TV?",
    "Samsung TVs use Tizen, not Google TV or Android TV, so the app does not run on them directly."),
  ]),
 dict(
  slug="samsung-frame-alternative-any-google-tv",
  kw="samsung frame alternative google tv", vol=0, kd=0,
  published="2026-12-18", updated="2026-12-18",
  title="A Samsung Frame alternative for any Google TV or Android TV",
  desc="Get a Samsung Frame-style art display on any Google TV or Android TV with the free Art Frame TV app: install, set it as the screensaver and choose a frame.",
  intro="""<strong>The Samsung Frame is the original art TV. If you have a Google TV or Android TV, Art Frame TV is a free alternative that frames art on the idle screen.</strong>
It is not made by or affiliated with Samsung. Here is how to set it up in a few minutes.""",
  sections=[
   ("What you get for free", """<p>Art Frame TV is free, with 30 artworks, no account and no ads. Each is shown in a rendered frame with a passe-partout mat.
   Studio Unlock, a one-time purchase with no subscription, adds your own photos and extras. See the
   <a href="/articles/what-is-a-passe-partout">mat guide</a> to understand the look.</p>"""),
   ("Set it up", """<ol>
     <li>Install <a href="/">Art Frame TV</a> from Google Play, or <a href="/articles/install-app-on-google-tv-from-phone">send it from your phone</a>.</li>
     <li>Open it and pick an artwork and frame.</li>
     <li>Make it the screensaver so it appears when the TV is idle. See the <a href="/articles/set-up-art-frame-tv">setup guide</a>.</li>
   </ol>"""),
   ("Make the TV look the part", """<p>Lower the backlight, use a warm picture mode and consider a clip-on bezel. The
   <a href="/articles/art-mode-without-a-frame-tv">art mode without a Frame TV guide</a> and the
   <a href="/articles/diy-frame-tv">DIY Frame TV guide</a> go through each step.</p>"""),
   ("What you give up", """<p>No matte panel and no motion sensor, so reflections stay in a bright room. If that matters, see
   <a href="/articles/samsung-frame-vs-art-frame-tv">Samsung Frame vs the Art Frame TV app</a> and
   <a href="/articles/samsung-frame-tv-alternative">the other alternatives</a>.</p>"""),
   ("Seasonal extras", """<p>The same TV can show a <a href="/articles/fireplace-screensaver-for-tv">fireplace</a> in winter, and
   Studio Unlock adds the <a href="/articles/new-year-screensaver-for-tv">New Year countdown</a>.</p>"""),
  ],
  faq=[
   ("What is a good Samsung Frame alternative for Google TV?",
    "Art Frame TV frames artworks and photos on the idle screen of any Google TV or Android TV. It is free with 30 artworks."),
   ("Is it affiliated with Samsung?",
    "No. Art Frame TV is independent and not affiliated with Samsung or Google."),
   ("Do I need to buy a new TV?",
    "No. It runs on a Google TV or Android TV you already own."),
   ("What does Studio Unlock add?",
    "A one-time purchase with no subscription that adds your own photos and extras such as the New Year countdown."),
  ]),
]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Art Frame TV</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#121820">
<meta name="color-scheme" content="dark">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Art Frame TV">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{site}/images/social-1200x630.png?v=2">
<meta property="og:image:alt" content="A painting hung on a TV inside a walnut frame with a cream mat">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/images/social-1200x630.png?v=2">
<link rel="icon" type="image/png" sizes="16x16" href="/images/icon-16.png?v=3">
<link rel="icon" type="image/png" sizes="32x32" href="/images/icon-32.png?v=3">
<link rel="icon" type="image/png" sizes="48x48" href="/images/icon-48.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png?v=3">
<link rel="apple-touch-icon" href="/images/icon-180.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
{schema}
<script src="/analytics.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav}
"""

NAV = """<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="/" aria-label="Art Frame TV, home">
      <img class="brand-mark" src="/images/icon-192.png?v=3" width="30" height="30" alt="" aria-hidden="true">
      <span class="brand-name">Art Frame <b>TV</b></span>
    </a>
    <ul class="nav-links">
      <li><a href="/#craft">The framing</a></li>
      <li><a href="/#materials">Materials</a></li>
      <li><a href="/#photos">Your photos</a></li>
      <li><a href="/articles/">Guides</a></li>
      <li><a href="/privacy">Privacy</a></li>
    </ul>
    <a class="btn btn-ghost btn-sm" href="https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer=utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Darticle">Get it on Google Play</a>
  </div>
</header>
"""

FOOT = """<footer class="foot">
  <div class="wrap">
    <p class="foot-legal">
      © <span id="year">2026</span> Digital Space Agency UG ·
      <a href="/">Art Frame TV</a> · <a href="/articles/">Guides</a> ·
      <a href="/privacy">Privacy</a> · <a href="mailto:info@dsa.team">info@dsa.team</a><br>
      Art Frame TV is not affiliated with, endorsed by, or sponsored by Google or Samsung.
      Google TV, Android TV and Google Photos are trademarks of Google LLC.
    </p>
  </div>
</footer>
<script>document.getElementById('year').textContent = new Date().getFullYear();
const nav=document.getElementById('nav');const f=()=>{nav.dataset.stuck=String(scrollY>12)};f();addEventListener('scroll',f,{passive:true});</script>
</body>
</html>
"""

PICKER = """        <div class="picker" id="picker" hidden>
          <div class="picker-group" data-group="route">
            <span class="picker-label">How</span>
            <button type="button" data-value="adb">ADB (computer)</button>
            <button type="button" data-value="launcher">Launcher (no computer)</button>
          </div>
          <div class="picker-group" data-group="os">
            <span class="picker-label">Your computer</span>
            <button type="button" data-value="mac">macOS</button>
            <button type="button" data-value="win">Windows</button>
            <button type="button" data-value="linux">Linux</button>
          </div>
        </div>
        <script>
        (function(){
          var picker=document.getElementById('picker'); if(!picker) return;
          var st={route:'adb',os:'mac'};
          try{
            var ua=(navigator.userAgentData&&navigator.userAgentData.platform)||navigator.platform||'';
            if(/win/i.test(ua)) st.os='win'; else if(/linux|x11/i.test(ua)&&!/android/i.test(navigator.userAgent)) st.os='linux';
            var saved=JSON.parse(localStorage.getItem('setupPrefs')||'{}');
            if(saved.os) st.os=saved.os; if(saved.route) st.route=saved.route;
          }catch(e){}
          function apply(){
            document.querySelectorAll('[data-os]:not(button)').forEach(function(el){
              el.hidden = el.getAttribute('data-os').split(' ').indexOf(st.os)<0 || st.route!=='adb';
            });
            document.querySelectorAll('[data-route]').forEach(function(el){ el.hidden = el.getAttribute('data-route')!==st.route; });
            picker.querySelector('[data-group=os]').hidden = st.route!=='adb';
            picker.querySelectorAll('button').forEach(function(b){
              var on = st[b.parentNode.getAttribute('data-group')]===b.getAttribute('data-value');
              b.setAttribute('aria-pressed', on); });
            try{ localStorage.setItem('setupPrefs', JSON.stringify(st)); }catch(e){}
          }
          picker.addEventListener('click',function(e){
            var b=e.target.closest('button'); if(!b) return;
            st[b.parentNode.getAttribute('data-group')]=b.getAttribute('data-value'); apply();
          });
          function init(){ picker.hidden=false; apply(); }
          if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
        })();
        </script>"""

def fmt_date(iso):
    import datetime
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"

def schema_for(a, canon):
    faq = ",\n".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
        % (jstr(q), jstr(ans)) for q, ans in a["faq"])
    return f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@graph":[
{{"@type":"Article","headline":{jstr(a['title'])},"description":{jstr(a['desc'])},
 "mainEntityOfPage":{jstr(canon)},"image":{jstr(SITE + '/images/social-1200x630.png')},
 "datePublished":"{a.get('published','2026-10-20')}","dateModified":"{a.get('updated','2026-10-20')}",
 "author":{{"@type":"Organization","name":"Digital Space Agency UG","url":{jstr(SITE + '/')}}},
 "publisher":{{"@type":"Organization","name":"Art Frame TV","url":{jstr(SITE + '/')},
  "logo":{{"@type":"ImageObject","url":{jstr(SITE + '/images/icon-192.png')}}}}}}},
{{"@type":"BreadcrumbList","itemListElement":[
 {{"@type":"ListItem","position":1,"name":"Home","item":{jstr(SITE + '/')}}},
 {{"@type":"ListItem","position":2,"name":"Guides","item":{jstr(SITE + '/articles/')}}},
 {{"@type":"ListItem","position":3,"name":{jstr(a['title'])}}}]}},
{{"@type":"FAQPage","mainEntity":[
{faq}]}}
]}}</script>"""

def jstr(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ') + '"'


def slug(text):
    """Stable heading anchor, so the table of contents and the <h2> ids agree."""
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')

# Pages that show the festive picture instead of the everyday one.
FESTIVE = {"christmas-art-for-tv", "christmas-frame-tv-art", "winter-screensaver-for-tv",
           "new-year-screensaver-for-tv",
           "new-year-countdown-for-pubs-and-bars", "new-year-house-party-countdown-tv",
           "new-year-countdown-screen-options", "fireworks-on-tv-at-midnight",
           "new-year-eve-time-zones-countdown"}

def install_card(slug):
    """Picture of the app and a Play button, right under the intro."""
    if slug in FESTIVE:
        img = "tv-christmas-frame-960.jpg"
        alt = "Bruegel's Hunters in the Snow on a TV in a green frame with falling snow"
        note = "Free with a Christmas gallery. The festive frame and snow shown need Studio Unlock."
        if slug.startswith(("new-year", "fireworks")):
            note = "Free app. The New Year countdown needs the one-time Studio Unlock."
    else:
        img = "tv-framed-art-960.jpg"
        alt = "Seurat's La Grande Jatte on a TV in a dark walnut frame with a cream mat"
        note = "Free on Google TV and Android TV. No account, no ads."
    hint = "" if slug == "install-app-on-google-tv-from-phone" else (
        '        <p class="install-hint">On a phone or computer? '
        '<a href="/articles/install-app-on-google-tv-from-phone">Send it to your TV</a>.</p>\n')
    return f"""    <aside class="install-card" aria-label="Get Art Frame TV">
      <img src="/images/{img}" width="960" height="540" alt="{html.escape(alt, quote=True)}">
      <div>
        <p class="install-title">Art Frame TV</p>
        <p>{note}</p>
        <a class="btn btn-primary btn-sm" href="{PLAY}">Get it on Google Play</a>
{hint}      </div>
    </aside>
"""

# Written with a placeholder campaign; tag() swaps in the page it is on, so Play Console
# can show which guide an install came from.
PLAY = ("https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer="
        "utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Darticle")

def tag(page, campaign):
    return re.sub(r"utm_campaign%3D(?:article|claude)", "utm_campaign%3D" + campaign, page)

# Our own YouTube videos. Only a local thumbnail loads with the page; YouTube is contacted
# when the visitor presses play. Without JavaScript it is an ordinary link.
VIDEOS = {
    "christmas-art-for-tv": ("MKwRyT9ts_E", "christmas-art",
        "One hour of Christmas TV art",
        "No app yet? Play an hour of our Christmas gallery from YouTube. It is silent."),
    "fireplace-screensaver-for-tv": ("jaJ2wkMuOh8", "christmas-fireplace",
        "One hour Christmas fireplace",
        "An hour of log fire with its own crackle, to play from YouTube."),
    "new-year-screensaver-for-tv": ("j15WzKf52NQ", "new-year-countdown",
        "New Year's Eve countdown 2027, 10 minutes",
        "Our free 10-minute countdown video: press play at exactly 11:50 pm."),
}

VIDEO_JS = """<script>document.querySelectorAll('a[data-video]').forEach(a=>a.addEventListener('click',e=>{
if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();const f=document.createElement('iframe');
f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.video+'?autoplay=1&rel=0';f.title=a.getAttribute('aria-label');
f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;
f.referrerPolicy='strict-origin-when-cross-origin';a.replaceWith(f);f.focus();
if(window.gtag)gtag('event','video_play',{video_id:a.dataset.video,page_path:location.pathname})}));</script>
"""

def video_block(slug):
    vid, img, title, caption = VIDEOS[slug]
    label = html.escape("Play video: " + title, quote=True)
    return f"""        <figure class="video">
          <a href="https://youtu.be/{vid}" data-video="{vid}" aria-label="{label}">
            <img src="/images/video-{img}.jpg" width="1280" height="720" alt="" loading="lazy">
            <span class="video-play" aria-hidden="true"></span>
          </a>
          <figcaption>{html.escape(caption)} Playing it loads YouTube (<a href="/privacy#website">details</a>).</figcaption>
        </figure>"""

os.makedirs(OUT, exist_ok=True)

for a in ARTICLES:
    canon = f"{SITE}/articles/{a['slug']}"
    def rattr(sec):
        return f' data-route="{sec[2]}"' if len(sec) > 2 else ""
    toc = "\n".join(
        f'          <li{rattr(x)}><a href="#{slug(x[0])}">{x[0]}</a></li>' for x in a["sections"])
    parts = [
        f'        <section{rattr(x)}>\n        <h2 id="{slug(x[0])}">{x[0]}</h2>\n        {x[1].strip()}\n        </section>'
        for x in a["sections"]]
    if a["slug"] in VIDEOS:
        parts.insert(1, video_block(a["slug"]))
    body = "\n".join(parts)
    if a.get("picker"):
        body = PICKER + "\n" + body
    faq = "\n".join(
        f'''        <details>
          <summary>{html.escape(q)}</summary>
          <div class="answer">{html.escape(ans)}</div>
        </details>''' for q, ans in a["faq"])
    related = "\n".join(
        f'            <li><a href="/articles/{o["slug"]}">{o["title"]}</a></li>'
        for o in ARTICLES if o["slug"] != a["slug"])

    page = HEAD.format(title=html.escape(a["title"]), desc=html.escape(a["desc"]),
                       canon=canon, site=SITE, schema=schema_for(a, canon), nav=NAV)
    page += f"""
<main id="main" class="doc">
  <div class="wrap">
    <div class="doc-head">
      <p class="eyebrow"><a href="/articles/" style="color:inherit;text-decoration:none">Guides</a></p>
      <h1>{html.escape(a['title'])}</h1>
      <p class="lede">{a['intro'].strip()}</p>
      <div class="doc-meta">
        <span><strong style="color:var(--muted)">Updated</strong> <time datetime="{a.get('updated','2026-10-20')}">{fmt_date(a.get('updated','2026-10-20'))}</time></span>
        <span><strong style="color:var(--muted)">For</strong> Google TV &amp; Android TV</span>
      </div>
    </div>

{install_card(a['slug'])}
    <div class="doc-body">
      <aside class="toc" aria-label="On this page">
        <h4>On this page</h4>
        <ol>
{toc}
          <li><a href="#faq">Common questions</a></li>
        </ol>
      </aside>

      <article class="prose">
{body}

        <h2 id="faq">Common questions</h2>
        <div class="faq" style="border-top:0">
{faq}
        </div>

        <div class="callout" style="margin-top:44px">
          <p><strong>Art Frame TV</strong> puts your photos and gallery classics inside
          photorealistic frames with real passe-partout matting, on Google TV and Android TV.
          Free, no account, no ads. <a href="https://play.google.com/store/apps/details?id=team.dsa.artframetv&amp;referrer=utm_source%3Dgetframetv%26utm_medium%3Dwebsite%26utm_campaign%3Darticle">Get it on Google Play →</a> · <a href="/">See how it works</a></p>
        </div>

        <h2 id="more">More guides</h2>
        <ul>
{related}
        </ul>
      </article>
    </div>
  </div>
</main>
"""
    page += FOOT
    if a["slug"] in VIDEOS:
        page = page.replace("</body>", VIDEO_JS + "</body>")
    open(os.path.join(OUT, a["slug"] + ".html"), "w").write(tag(page, a["slug"]))

# ---- hub ----------------------------------------------------------------
cards = "\n".join(f"""        <article class="craft-cell">
          <h3 style="margin-bottom:10px"><a href="/articles/{a['slug']}" style="text-decoration:none">{html.escape(a['title'])}</a></h3>
          <p>{html.escape(a['desc'])}</p>
        </article>""" for a in ARTICLES)

hub = HEAD.format(
    title="Guides", desc="Practical guides to screensavers, art and photo framing on Google TV and Android TV.",
    canon=f"{SITE}/articles/", site=SITE, nav=NAV,
    schema=f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"CollectionPage","name":"Art Frame TV Guides",
"url":{jstr(SITE + '/articles/')},"hasPart":[{",".join(
  '{"@type":"Article","headline":%s,"url":%s}' % (jstr(a['title']), jstr(SITE + '/articles/' + a['slug']))
  for a in ARTICLES)}]}}</script>""")
hub += f"""
<main id="main" class="doc">
  <div class="wrap">
    <div class="doc-head">
      <p class="eyebrow">Guides</p>
      <h1>Screensavers, art and framing on Google TV</h1>
      <p class="lede">
        What we learned building a framing engine for the television — the settings that matter,
        the ones that don't, and how to get a screen to read as a print.
      </p>
    </div>
    <div class="craft">
{cards}
    </div>
  </div>
</main>
"""
hub += FOOT
open(os.path.join(OUT, "index.html"), "w").write(tag(hub, "guides-index"))
print("\n".join(a["slug"] for a in ARTICLES))
print("index.html")
