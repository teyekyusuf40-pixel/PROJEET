# iPhone projesini kurar: python3 iphone-kur.py ANDROID_PROJESI CIKTI_KLASORU YAPIM_NO
import os,plistlib,re,shutil,sys
AND,K,NO=sys.argv[1],os.path.join(sys.argv[2],''),int(sys.argv[3])
def yaz(yol,s):
    os.makedirs(os.path.dirname(K+yol),exist_ok=True);open(K+yol,'w',encoding='utf-8').write(s)
shutil.rmtree(K,ignore_errors=True);shutil.copytree(AND+'/app/src/main/assets/www',K+'www')
def duzelt(f,a,b):yaz(f,open(K+f,encoding='utf-8').read().replace(a,b))
duzelt('www/index.html',"Google Play'deki Android uygulamasında","App Store'daki uygulamada");duzelt('www/gizlilik.html','Play Store','App Store')
if os.environ.get('SUNUCU_ADRESI'):yaz('www/sunucu.txt',''.join(os.environ['SUNUCU_ADRESI'].split()))

# simge: Android simgesinin çizimlerinden
import io,resvg_py;from PIL import Image
d=''
for f in('ic_arka','ic_on'):
    for m in re.finditer(r'<path ([^>]*?)/?>',open(AND+'/app/src/main/res/drawable/'+f+'.xml').read()):
        r=re.search('fillColor="(.*?)"',m[1]);d+='<path d="%s" fill="%s"/>'%(re.search('pathData="(.*?)"',m[1])[1],r[1] if r else 'url(#g)')
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="14 14 80 80"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="78"><stop offset="0" stop-color="#0b6fae"/><stop offset=".55" stop-color="#38b0dc"/><stop offset="1" stop-color="#ffd79a"/></linearGradient></defs>'+d+'</svg>'
A='Antalya/Assets.xcassets/';bilgi='"info":{"author":"xcode","version":1}'
yaz(A+'Contents.json','{'+bilgi+'}')
yaz(A+'AppIcon.appiconset/Contents.json','{"images":[{"filename":"simge-1024.png","idiom":"universal","platform":"ios","size":"1024x1024"}],'+bilgi+'}')
yaz(A+'Zemin.colorset/Contents.json','{"colors":[{"idiom":"universal","color":{"color-space":"srgb","components":{"red":"0x10","green":"0x16","blue":"0x1C","alpha":"1.000"}}}],'+bilgi+'}')
Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert('RGB').save(K+A+'AppIcon.appiconset/simge-1024.png')

Y='UIInterfaceOrientation'
plistlib.dump({'CFBundleDevelopmentRegion':'tr','CFBundleDisplayName':'Antalya Tram','CFBundleName':'$(PRODUCT_NAME)','CFBundleExecutable':'$(EXECUTABLE_NAME)','CFBundleIdentifier':'$(PRODUCT_BUNDLE_IDENTIFIER)','CFBundleInfoDictionaryVersion':'6.0','CFBundlePackageType':'APPL','CFBundleShortVersionString':'$(MARKETING_VERSION)','CFBundleVersion':'$(CURRENT_PROJECT_VERSION)','LSRequiresIPhoneOS':True,'LSApplicationCategoryType':'public.app-category.simulation-games','ITSAppUsesNonExemptEncryption':False,
 'NSMicrophoneUsageDescription':'Çok oyunculu odada Konuş düğmesine basınca sesin yakındaki oyunculara gider.','NSCameraUsageDescription':'Tramvayına kendi reklam görselini eklerken fotoğraf çekebilirsin.',
 'UIApplicationSceneManifest':{'UIApplicationSupportsMultipleScenes':False},'UILaunchScreen':{'UIColorName':'Zemin'},'UIRequiresFullScreen':True,'UIStatusBarHidden':True,'UIRequiredDeviceCapabilities':['arm64'],
 'UISupportedInterfaceOrientations':[Y+'Portrait',Y+'LandscapeLeft',Y+'LandscapeRight'],'UISupportedInterfaceOrientations~ipad':[Y+'Portrait',Y+'PortraitUpsideDown',Y+'LandscapeLeft',Y+'LandscapeRight']},open(K+'Antalya/Info.plist','wb'))
N='NSPrivacyCollectedDataType'
plistlib.dump({'NSPrivacyTracking':False,'NSPrivacyTrackingDomains':[],'NSPrivacyAccessedAPITypes':[],N+'s':[{N:N+x,N+'Linked':False,N+'Tracking':False,N+'Purposes':[N+'PurposeAppFunctionality']} for x in('AudioData','EmailsOrTextMessages','OtherUserContent','GameplayContent','UserID')]},open(K+'Antalya/PrivacyInfo.xcprivacy','wb'))

yaz('Antalya/Uygulama.swift',r'''import AVFoundation
import UIKit
@main
final class Uygulama: UIResponder, UIApplicationDelegate {
    func application(_ application: UIApplication,
                     didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        try? AVAudioSession.sharedInstance().setCategory(.playback, mode: .default, options: [.mixWithOthers])
        return true
    }
    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let ayar = UISceneConfiguration(name: "Ana", sessionRole: connectingSceneSession.role)
        ayar.delegateClass = Sahne.self
        return ayar
    }
}
final class Sahne: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?
    func scene(_ scene: UIScene, willConnectTo session: UISceneSession,
               options connectionOptions: UIScene.ConnectionOptions) {
        guard let sahne = scene as? UIWindowScene else { return }
        let pencere = UIWindow(windowScene: sahne)
        pencere.rootViewController = OyunEkrani()
        pencere.makeKeyAndVisible()
        window = pencere
    }
    func sceneDidBecomeActive(_ scene: UIScene) {
        UIApplication.shared.isIdleTimerDisabled = true
    }
    func sceneWillResignActive(_ scene: UIScene) {
        UIApplication.shared.isIdleTimerDisabled = false
    }
}
''')
yaz('Antalya/OyunEkrani.swift',r'''import UIKit
import WebKit
final class OyunEkrani: UIViewController, WKNavigationDelegate, WKUIDelegate {
    static let sema = "oyun"
    private let baslangic = URL(string: "oyun://app/index.html")!
    private let dosyalar = DosyaVerici()
    private var web: WKWebView!
    private var sonYenileme = Date.distantPast
    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { [.bottom] }
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask { .all }
    private static let sesAyari = """
    (function(){try{var a=navigator.audioSession,m=navigator.mediaDevices;if(!a)return;a.type='playback';
    if(m&&m.getUserMedia){var g=m.getUserMedia.bind(m);m.getUserMedia=function(c){try{a.type='play-and-record'}catch(e){}return g(c)}}}catch(e){}})();
    """
    override func viewDidLoad() {
        super.viewDidLoad()
        let zemin = UIColor(red: 16 / 255, green: 22 / 255, blue: 28 / 255, alpha: 1)
        view.backgroundColor = zemin
        let ayar = WKWebViewConfiguration()
        ayar.setURLSchemeHandler(dosyalar, forURLScheme: Self.sema)
        ayar.allowsInlineMediaPlayback = true
        ayar.mediaTypesRequiringUserActionForPlayback = []
        ayar.defaultWebpagePreferences.preferredContentMode = .mobile
        ayar.userContentController.addUserScript(
            WKUserScript(source: Self.sesAyari, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web = WKWebView(frame: view.bounds, configuration: ayar)
        web.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        web.navigationDelegate = self
        web.uiDelegate = self
        web.isOpaque = false
        web.backgroundColor = zemin
        web.scrollView.backgroundColor = zemin
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.scrollView.bounces = false
        web.scrollView.pinchGestureRecognizer?.isEnabled = false
        web.allowsLinkPreview = false
        #if DEBUG
        if #available(iOS 16.4, *) { web.isInspectable = true }
        #endif
        view.addSubview(web)
        web.load(URLRequest(url: baslangic))
    }
    @objc(webView:decidePolicyForNavigationAction:decisionHandler:)
    func webView(_ webView: WKWebView, decidePolicyFor eylem: WKNavigationAction,
                 decisionHandler: @escaping @MainActor (WKNavigationActionPolicy) -> Void) {
        guard let adres = eylem.request.url, let s = adres.scheme?.lowercased() else {
            decisionHandler(.cancel)
            return
        }
        if s == Self.sema || s == "about" || s == "blob" {
            decisionHandler(.allow)
            return
        }
        if eylem.navigationType == .linkActivated, s == "https" || s == "http" || s == "mailto" {
            UIApplication.shared.open(adres)
        }
        decisionHandler(.cancel)
    }
    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                 for eylem: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let adres = eylem.request.url {
            if adres.scheme == Self.sema {
                webView.load(eylem.request)
            } else if adres.scheme == "https" || adres.scheme == "http" {
                UIApplication.shared.open(adres)
            }
        }
        return nil
    }
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        let bekle = Date().timeIntervalSince(sonYenileme) < 10 ? 2.0 : 0.1
        sonYenileme = Date()
        DispatchQueue.main.asyncAfter(deadline: .now() + bekle) { [weak self] in
            guard let self = self else { return }
            self.web.load(URLRequest(url: self.baslangic))
        }
    }
    @objc(webView:requestMediaCapturePermissionForOrigin:initiatedByFrame:type:decisionHandler:)
    func webView(_ webView: WKWebView, requestMediaCapturePermissionFor origin: WKSecurityOrigin,
                 initiatedByFrame frame: WKFrameInfo, type: WKMediaCaptureType,
                 decisionHandler: @escaping @MainActor (WKPermissionDecision) -> Void) {
        decisionHandler(origin.protocol == Self.sema && type == .microphone ? .grant : .deny)
    }
}
''')
yaz('Antalya/DosyaVerici.swift',r'''import Foundation
import WebKit
final class DosyaVerici: NSObject, WKURLSchemeHandler {
    private let kok = Bundle.main.bundleURL.appendingPathComponent("www", isDirectory: true).standardizedFileURL
    private let kuyruk = DispatchQueue(label: "dosya", qos: .userInitiated, attributes: .concurrent)
    private var suren = Set<ObjectIdentifier>()
    func webView(_ webView: WKWebView, start gorev: WKURLSchemeTask) {
        let kimlik = ObjectIdentifier(gorev)
        suren.insert(kimlik)
        let istek = gorev.request
        kuyruk.async { [weak self] in
            guard let self = self else { return }
            let (cevap, veri) = self.oku(istek)
            DispatchQueue.main.async {
                guard self.suren.remove(kimlik) != nil else { return }
                gorev.didReceive(cevap)
                gorev.didReceive(veri)
                gorev.didFinish()
            }
        }
    }
    func webView(_ webView: WKWebView, stop gorev: WKURLSchemeTask) {
        suren.remove(ObjectIdentifier(gorev))
    }
    private func oku(_ istek: URLRequest) -> (URLResponse, Data) {
        let adres = istek.url ?? URL(string: "oyun://app/")!
        var yol = adres.path
        if yol.isEmpty || yol == "/" { yol = "/index.html" }
        var bas = ["Access-Control-Allow-Origin": "*", "Cache-Control": "no-cache"]
        let dosya = kok.appendingPathComponent(String(yol.dropFirst())).standardizedFileURL
        guard dosya.path.hasPrefix(kok.path + "/"),
              let veri = try? Data(contentsOf: dosya, options: .mappedIfSafe) else {
            bas["Content-Type"] = "text/plain; charset=utf-8"
            bas["Content-Length"] = "0"
            return (cevap(adres, 404, bas), Data())
        }
        bas["Content-Type"] = Self.tur(dosya.pathExtension.lowercased())
        bas["Accept-Ranges"] = "bytes"
        if let aralik = istek.value(forHTTPHeaderField: "Range"),
           let (ilk, son) = Self.aralik(aralik, veri.count) {
            bas["Content-Range"] = "bytes \(ilk)-\(son)/\(veri.count)"
            bas["Content-Length"] = String(son - ilk + 1)
            return (cevap(adres, 206, bas), veri.subdata(in: ilk..<(son + 1)))
        }
        bas["Content-Length"] = String(veri.count)
        return (cevap(adres, 200, bas), veri)
    }
    private func cevap(_ adres: URL, _ kod: Int, _ bas: [String: String]) -> URLResponse {
        if let c = HTTPURLResponse(url: adres, statusCode: kod, httpVersion: "HTTP/1.1", headerFields: bas) {
            return c
        }
        return URLResponse(url: adres, mimeType: nil, expectedContentLength: 0, textEncodingName: nil)
    }
    static func aralik(_ yazi: String, _ boy: Int) -> (Int, Int)? {
        guard boy > 0, yazi.hasPrefix("bytes=") else { return nil }
        let p = yazi.dropFirst(6).split(separator: "-", maxSplits: 1, omittingEmptySubsequences: false)
        guard p.count == 2 else { return nil }
        if p[0].isEmpty {
            guard let n = Int(p[1]), n > 0 else { return nil }
            return (max(0, boy - n), boy - 1)
        }
        guard let ilk = Int(p[0]), ilk >= 0, ilk < boy else { return nil }
        let son = min(Int(p[1]) ?? (boy - 1), boy - 1)
        return son >= ilk ? (ilk, son) : nil
    }
    static func tur(_ uzanti: String) -> String {
        switch uzanti {
        case "html": return "text/html; charset=utf-8"
        case "js": return "text/javascript; charset=utf-8"
        case "css": return "text/css; charset=utf-8"
        case "json": return "application/json; charset=utf-8"
        case "txt": return "text/plain; charset=utf-8"
        case "webp": return "image/webp"
        case "jpg", "jpeg": return "image/jpeg"
        case "png": return "image/png"
        case "svg": return "image/svg+xml"
        case "mp3": return "audio/mpeg"
        case "woff2": return "font/woff2"
        default: return "application/octet-stream"
        }
    }
}
''')

# Xcode proje dosyası
n=[0]
def I():n[0]+=1;return 'A17A1A%018X'%n[0]
F=[('Uygulama.swift','sourcecode.swift','S'),('OyunEkrani.swift','sourcecode.swift','S'),('DosyaVerici.swift','sourcecode.swift','S'),('Assets.xcassets','folder.assetcatalog','R'),('PrivacyInfo.xcprivacy','text.xml','R'),('Info.plist','text.plist.xml','')]
ref={f:I() for f,_,_ in F};bf={f:I() for f,_,k in F if k};www,wwwb,app=I(),I(),I();G,GA,GP,T,PR,S,R,FW=[I() for _ in range(8)];PC,TC=I(),I();pd,prl,td,tr=[I() for _ in range(4)]
o='// !$*UTF8*$!\n{\n\tarchiveVersion = 1;\n\tclasses = {\n\t};\n\tobjectVersion = 56;\n\tobjects = {\n'
def W(i,d):
    global o;o+=f'\t\t{i} = {{{d}}};\n'
for f,ty,k in F:
    W(ref[f],f'isa = PBXFileReference; lastKnownFileType = {ty}; path = {f}; sourceTree = "<group>"; ')
    if k:W(bf[f],f'isa = PBXBuildFile; fileRef = {ref[f]}; ')
W(www,'isa = PBXFileReference; lastKnownFileType = folder; path = www; sourceTree = "<group>"; ');W(wwwb,f'isa = PBXBuildFile; fileRef = {www}; ')
W(app,'isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = Antalya.app; sourceTree = BUILT_PRODUCTS_DIR; ')
W(GA,f'isa = PBXGroup; children = ({", ".join(ref.values())}, ); path = Antalya; sourceTree = "<group>"; ')
W(GP,f'isa = PBXGroup; children = ({app}, ); name = Products; sourceTree = "<group>"; ')
W(G,f'isa = PBXGroup; children = ({GA}, {www}, {GP}, ); sourceTree = "<group>"; ')
X='buildActionMask = 2147483647; runOnlyForDeploymentPostprocessing = 0; '
W(S,f'isa = PBXSourcesBuildPhase; files = ({", ".join(bf[f] for f,_,k in F if k=="S")}, ); '+X)
W(R,f'isa = PBXResourcesBuildPhase; files = ({", ".join(bf[f] for f,_,k in F if k=="R")}, {wwwb}, ); '+X)
W(FW,'isa = PBXFrameworksBuildPhase; files = (); '+X)
W(T,f'isa = PBXNativeTarget; buildConfigurationList = {TC}; buildPhases = ({S}, {FW}, {R}, ); buildRules = (); dependencies = (); name = Antalya; productName = Antalya; productReference = {app}; productType = "com.apple.product-type.application"; ')
W(PR,f'isa = PBXProject; attributes = {{BuildIndependentTargetsInParallel = 1; LastUpgradeCheck = 2600; }}; buildConfigurationList = {PC}; compatibilityVersion = "Xcode 14.0"; developmentRegion = tr; hasScannedForEncodings = 0; knownRegions = (tr, Base, ); mainGroup = {G}; productRefGroup = {GP}; projectDirPath = ""; projectRoot = ""; targets = ({T}, ); ')
P='ALWAYS_SEARCH_USER_PATHS = NO; CLANG_ENABLE_MODULES = YES; CLANG_ENABLE_OBJC_ARC = YES; ENABLE_USER_SCRIPT_SANDBOXING = YES; IPHONEOS_DEPLOYMENT_TARGET = 15.0; SDKROOT = iphoneos; SWIFT_VERSION = 5.0; '
C='ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; CODE_SIGN_STYLE = Manual; "CODE_SIGN_IDENTITY[sdk=iphoneos*]" = "iPhone Distribution"; CURRENT_PROJECT_VERSION = '+str(NO)+'; MARKETING_VERSION = 2.5; GENERATE_INFOPLIST_FILE = NO; INFOPLIST_FILE = Antalya/Info.plist; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks", ); PRODUCT_BUNDLE_IDENTIFIER = com.antalyatramvay.surucu; PRODUCT_NAME = "$(TARGET_NAME)"; TARGETED_DEVICE_FAMILY = "1,2"; SUPPORTED_PLATFORMS = "iphoneos iphonesimulator"; SUPPORTS_MACCATALYST = NO; '
W(pd,f'isa = XCBuildConfiguration; buildSettings = {{{P}DEBUG_INFORMATION_FORMAT = dwarf; ENABLE_TESTABILITY = YES; ONLY_ACTIVE_ARCH = YES; SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG; SWIFT_OPTIMIZATION_LEVEL = "-Onone"; }}; name = Debug; ')
W(prl,f'isa = XCBuildConfiguration; buildSettings = {{{P}DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym"; SWIFT_COMPILATION_MODE = wholemodule; SWIFT_OPTIMIZATION_LEVEL = "-O"; VALIDATE_PRODUCT = YES; }}; name = Release; ')
for i,nm in((td,'Debug'),(tr,'Release')):W(i,f'isa = XCBuildConfiguration; buildSettings = {{{C}}}; name = {nm}; ')
for i,a,b in((PC,pd,prl),(TC,td,tr)):W(i,f'isa = XCConfigurationList; buildConfigurations = ({a}, {b}, ); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; ')
o+=f'\t}};\n\trootObject = {PR};\n}}\n';yaz('Antalya.xcodeproj/project.pbxproj',o)
B=f'<BuildableReference BuildableIdentifier="primary" BlueprintIdentifier="{T}" BuildableName="Antalya.app" BlueprintName="Antalya" ReferencedContainer="container:Antalya.xcodeproj"></BuildableReference>'
yaz('Antalya.xcodeproj/xcshareddata/xcschemes/Antalya.xcscheme',f'''<?xml version="1.0" encoding="UTF-8"?>
<Scheme LastUpgradeVersion="2600" version="1.7">
   <BuildAction parallelizeBuildables="YES" buildImplicitDependencies="YES"><BuildActionEntries><BuildActionEntry buildForTesting="YES" buildForRunning="YES" buildForProfiling="YES" buildForArchiving="YES" buildForAnalyzing="YES">{B}</BuildActionEntry></BuildActionEntries></BuildAction>
   <LaunchAction buildConfiguration="Debug"><BuildableProductRunnable runnableDebuggingMode="0">{B}</BuildableProductRunnable></LaunchAction>
   <ProfileAction buildConfiguration="Release"></ProfileAction>
   <AnalyzeAction buildConfiguration="Debug"></AnalyzeAction>
   <ArchiveAction buildConfiguration="Release" revealArchiveInOrganizer="YES"></ArchiveAction>
</Scheme>
''')
print('iPhone projesi hazir, yapim',NO)
