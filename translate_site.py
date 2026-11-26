from pathlib import Path
from html.parser import HTMLParser
import re,html,json
ROOT=Path(__file__).parent
translations={}
def pairs(block):
 for line in block.strip().splitlines():
  a,b=line.split('|',1);translations[a]=b
pairs('''
Passfolio — 旅行的片刻，值得被記得|Passfolio — Keep the moments that matter
跳至主要內容|Skip to content
核心功能|Features
常見問題|FAQ
立即下載 ↗|Download now ↗
你的私人旅行手帳|YOUR PERSONAL TRAVEL JOURNAL
旅行的片刻，|Travel moments,
值得被|worth 
記得。|remembering.
用照片、票根與文字記錄旅行，|Tell your story with photos, tickets and words.
收藏走過的地方，隨時翻閱你的回憶。|Keep the places you visit and the moments you love.
立即下載 |Download now 
看看核心功能 ↓|Explore the features ↓
現已於 App Store 上架|Available now on the App Store
把捨不得忘記的，留在這裡。|Keep what you never want to forget.
一張照片、一段心情、一枚旅行足跡，|A photo, a feeling, a souvenir from somewhere new.
讓那些小小的片刻，成為隨時能翻開的回憶。|Turn little moments into memories you can revisit.
01 · 自由編排旅行手帳|01 · MAKE IT YOUR OWN
照片、票根、文字，|Photos, tickets, words.
怎麼放，都由你。|Your page. Your way.
加上紙膠帶與貼紙，調整位置、大小和角度，|Add washi tape and stickers. Move, resize and rotate.
把旅行片刻排成自己的樣子。|Make a page that feels like your journey.
02 · 收集旅行足跡|02 · COLLECT TRAVEL FOOTPRINTS
每一次抵達，|Every arrival,
都有一份紀念。|a little keepsake.
造訪國家、城市與機場，收集專屬足跡。|Collect footprints from countries, cities and airports.
從足跡收藏選一枚，貼進手帳，自由安排位置。|Choose one from your collection and place it in your journal.
國家紀念章|Country stamps
城市勳章|City badges
機場行李便條|Airport luggage tags
03 · 翻閱與分享回憶|03 · REVISIT & SHARE
翻一頁，|Turn a page.
回到旅行的那一天。|Return to that day.
雙頁翻閱你的旅程，|Browse your journey in a two-page view.
也能分享給想一起回味的人。|Share a page with someone who was part of it.
更多頁面，更多創作自由。|More pages. More room to create.
無限頁數、客製化紙面、專屬素材庫與自動去背。|Unlimited pages, custom paper, a personal asset library and background removal.
一次買斷，無需訂閱。|One-time purchase. No subscription.
查看 Pro 功能與比較 ↗|Explore Pro & compare ↗
無限頁數|Unlimited pages
客製化紙面樣式|Custom paper styles
專屬素材庫與自動去背|Personal asset library & background removal
下一次出發，也把回憶帶回來。|Bring the memories home, too.
帶上 Passfolio，記錄旅行中的美好片刻。|Take Passfolio along and keep the moments that matter.
於 App Store 下載 Passfolio。|Download Passfolio on the App Store.
有想法想告訴我們？|Have something to share?
歡迎分享使用心得與功能建議。|We would love to hear your feedback and ideas.
聯絡信箱：|Email: 
填寫意見回饋 ↗|Send feedback ↗
使用條款|Terms of Use
隱私政策|Privacy Policy
意見回饋|Feedback
聯絡我們|Contact us
回到頂端 ↑|Back to top ↑
知道了|Got it
首頁|Home
回到首頁 ↗|Back to home ↗
Passfolio Pro — 讓回憶，多一點自由|Passfolio Pro — More freedom for your memories
讓回憶，|Your memories.
多一點自由。|A little more freedom.
把旅途收藏，做成你喜歡的樣子。|Keep your journey, just the way you like it.
想多記幾頁、多一點變化，|Want a few more pages and more ways to create?
也想把路上遇見的小東西，變成自己的素材？|Turn the little things you find along the way into your own assets.
Passfolio Pro，為你的故事留出更多空間。|Passfolio Pro gives your story more room.
一次買斷，無需訂閱。實際售價以 App Store 顯示為準。|One-time purchase. No subscription. See the App Store for the current price.
故事，還有下一頁。|Your story has another page.
解鎖無限頁數，自由新增頁面，整理旅程順序。從一趟週末小旅行，到一段長長的冒險，都能繼續記下去。|Unlock unlimited pages. Add pages and arrange your journey in order, from a weekend escape to a long adventure.
每一頁，都襯托你的心情。|A backdrop for every memory.
客製化紙面樣式，保留經典護照圖案，或換成乾淨純色。為照片、文字和當天的心情，選擇喜歡的底色。|Customize your paper. Keep the classic passport pattern or choose a clean solid color to complement your photos, words and mood.
路上的小物，也能留下。|Keep the little things, too.
上傳喜歡的貼紙與插圖，或拍下旅途小物，建立專屬素材庫。完成後可自動去背，收藏一次，就能在不同頁面反覆使用。|Upload your favorite stickers and illustrations, or photograph small travel keepsakes to build your personal asset library. Remove backgrounds automatically and reuse your saved assets across pages.
先開始收藏，再慢慢探索更多。|Start with a memory. Discover more as you go.
功能|Feature
免費版|Free
照片、票根、文字自由編排|Arrange photos, tickets and text freely
包含|Included
收集旅行足跡|Collect travel footprints
記錄頁數|Journal pages
8 頁（第 0–7 頁）|8 pages (pages 0–7)
新增頁面與整理順序|Add and reorder pages
付費方式|Payment
免費使用|Free to use
一次買斷，無需訂閱|One-time purchase, no subscription
方案內容與購買價格以 App 內正式版本及 App Store 顯示為準。去背效果依圖片內容而異。|Features and pricing are subject to the current in-app offer and App Store listing. Background removal results vary by image.
不用一次記下整個世界。|You do not have to capture the whole world.
從你想留下的那一刻開始。|Start with one moment you want to keep.
立即下載 Passfolio ↗|Download Passfolio now ↗
常見問題 — Passfolio|FAQ — Passfolio
使用前，或旅途中遇到疑問|BEFORE YOU START, OR ALONG THE WAY
關於記錄旅行、收藏足跡與保存回憶，你可能想知道的事。|Things you may want to know about journaling, footprints and keeping your memories safe.
開始使用 ↓|Getting started ↓
資料與隱私 ↓|Data & privacy ↓
Pro 與購買 ↓|Pro & purchases ↓
聯絡與建議 ↓|Contact & feedback ↓
開始使用|Getting started
Passfolio 可以拿來做什麼？|What can I do with Passfolio?
旅行中，值得留下的不只有風景，還有出發時的期待、偶然走進的小店，以及當下的心情。|A journey is more than the scenery. It is the excitement before you leave, a little shop you discover by chance, and how you felt in that moment.
Passfolio 是陪你記錄海外旅程的私人旅行手帳。你可以把照片、票根與文字自由編排，收藏旅途中喜歡的片刻；也能透過定位，收集造訪國家、城市與機場的旅行足跡，再把這些紀念放進頁面裡。|Passfolio is a personal travel journal for your trips abroad. Arrange photos, tickets and text freely to keep your favorite moments. With location access, you can also collect footprints from the countries, cities and airports you visit, then add those keepsakes to your pages.
旅程結束後，隨時翻閱，也能分享給想一起回味的人。|After your trip, revisit your pages whenever you like, or share them with someone you want to remember it with.
旅行足跡可以收集什麼？|What travel footprints can I collect?
國家足跡：|Country footprints: 
在本籍以外的國家或地區，收藏抵達的紀念。|Collect a keepsake of your arrival in a country or region outside your home country.
城市足跡：|City footprints: 
到訪支援的城市，收集屬於那座城市的足跡。|Visit a supported city and collect its footprint.
機場足跡：|Airport footprints: 
在符合定位範圍的機場，收藏旅程出發或抵達的記號。|Collect a reminder of your departure or arrival when you are within an airport's eligible location range.
足跡依實際定位、支援地點與領取規則判定，並非所有城市或機場都能取得。收集後，可以把足跡加入旅行頁面，和照片、票根一起留下。|Eligibility depends on your actual location, supported places and collection rules. Not every city or airport offers a footprint. Once collected, footprints can be added to your pages alongside photos and tickets.
免費版可以用哪些功能？|What is included in the free version?
免費版提供八頁（第 0–7 頁），可使用照片、票根、文字與素材編排，也能收集旅行足跡、翻閱與分享頁面。|The free version includes eight pages (pages 0–7). Arrange photos, tickets, text and assets, collect travel footprints, and browse and share your pages.
想記錄更多內容時，可升級 Pro，解鎖無限頁數、客製化紙面樣式與專屬素材庫。|Upgrade to Pro when you want more room, with unlimited pages, custom paper styles and a personal asset library.
查看免費版與 Pro 比較 ↗|Compare Free and Pro ↗
為什麼到了當地，卻沒有取得足跡？|Why did I not receive a footprint after arriving?
請先確認已允許 Passfolio 使用定位、開啟「精確位置」，並保持網路連線。室內或定位訊號較弱時，可以到安全、開闊的位置稍後再試。|Make sure Passfolio has location access, Precise Location is enabled, and you have an internet connection. If you are indoors or the signal is weak, try again later from a safe, open area.
足跡還會受到支援地點、判定範圍與領取規則影響。國家足跡僅在本籍以外地區發放；目前國家與機場足跡每日各限領一次，城市足跡同一城市只領一次。抵達某地不一定代表已符合判定條件。|Footprints also depend on supported places, location boundaries and collection rules. Country footprints are only issued outside your home country. Currently, country and airport footprints can each be collected once per day; each city footprint can be collected once. Arriving somewhere does not necessarily meet all eligibility requirements.
請以 App 當下顯示的結果與說明為準，不要為了取得足跡進入危險或限制區域。|Refer to the current results and guidance in the app. Never enter unsafe or restricted areas to collect a footprint.
資料與隱私|Data & privacy
我的照片與旅行紀錄會被上傳嗎？|Are my photos and travel journals uploaded?
目前旅行頁面、照片、個人資料與足跡主要儲存在你的裝置，沒有由我們提供的帳號雲端同步服務。|Your pages, photos, profile and footprints are currently stored primarily on your device. We do not provide account-based cloud sync.
你主動分享或備份到 iCloud Drive 等服務時，資料會交給你選擇的服務處理；定位辨識則會使用 Apple 的地理編碼服務。因此，主要存於本機不代表所有功能都完全離線。|When you choose to share or back up to a service such as iCloud Drive, that service handles the data. Location identification uses Apple's geocoding service. Local storage therefore does not mean every feature works entirely offline.
閱讀隱私政策 ↗|Read the Privacy Policy ↗
換手機或刪除 App，回憶還在嗎？|What happens to my memories if I change phones or delete the app?
目前沒有帳號雲端同步。換手機、移除 App 或重置資料前，請先到 App「設定 → 備份與還原」匯出完整備份，確認檔案已成功保存，再於新裝置還原。|There is currently no account-based cloud sync. Before changing devices, removing the app or resetting your data, export a full backup from Settings → Backup & Restore in the app. Confirm the file was saved successfully before restoring it on your new device.
完整備份包含照片原圖、個人資料、排版與足跡，目前未加密，請妥善保管。還原會取代目前內容；若沒有可用備份，移除或重置後的資料可能無法找回。|A full backup contains original photos, profile information, layouts and footprints. Backups are currently unencrypted; store them securely. Restoring replaces your current content. Without a usable backup, data may be unrecoverable after removal or reset.
不開定位，也可以使用嗎？會一直追蹤我嗎？|Can I use Passfolio without location access? Does it track me continuously?
可以。照片、票根、文字編排及翻閱等功能不需要定位；收集足跡與辨識抵達地區才需要位置資訊。|Yes. Arranging photos, tickets and text, and browsing pages do not require location access. Location information is needed to collect footprints and identify the region you have arrived in.
背景旅行提醒需另外開啟並授予系統要求的定位權限，會使用 iOS 提供的重大位置變化事件。你可隨時在 App 關閉提醒，或在 iPhone 設定調整定位與通知權限；提醒不保證即時送達。我們沒有接收你定位軌跡的後台。|Background travel reminders must be enabled separately with the required system location permissions. They use significant location-change events provided by iOS. You can turn reminders off in the app or adjust location and notification permissions in iPhone Settings. Delivery is not guaranteed to be immediate. We do not operate a backend that receives your location history.
Pro 與購買|Pro & purchases
Pro 是訂閱嗎？買了之後還要付費嗎？|Is Pro a subscription? Will I need to pay again?
目前 Pro 採一次買斷，無自動續訂，解鎖無限頁數、客製化紙面樣式、專屬素材庫與自動去背等現行 Pro 功能。|Pro is currently a one-time purchase with no automatic renewal. It unlocks current Pro features including unlimited pages, custom paper styles, a personal asset library and automatic background removal.
實際價格與方案內容以購買當下的 App 與 Apple 確認畫面為準。無限頁數仍會受到裝置容量與效能影響；一次買斷也不代表所有未來新產品或服務均包含在內。|The app and Apple's purchase confirmation screen show the applicable price and features at the time of purchase. Unlimited pages remain subject to device storage and performance. A one-time purchase does not mean all future new products or services are included.
換手機後，需要重新買 Pro 嗎？|Do I need to buy Pro again on a new phone?
使用原購買的 Apple 帳號，在 App 方案頁選擇「恢復購買」，即可核對仍有效的 Pro 購買權益。若沒有恢復成功，請先確認帳號與交易狀態，再聯絡我們協助查明。|Use the Apple Account used for your original purchase and select Restore Purchases on the app's plan screen to check your valid Pro entitlement. If restoration fails, check your account and transaction status, then contact us for help.
恢復 Pro 權益與還原旅行內容是兩件事。|Restoring Pro and restoring your travel content are separate.
恢復購買不會帶回照片或頁面，旅行紀錄仍需透過你保存的完整備份還原。|Restoring purchases does not bring back photos or pages. Restore your travel content using a full backup you have saved.
聯絡與建議|Contact & feedback
遇到問題或有功能建議，要怎麼聯絡？|How can I report a problem or suggest a feature?
你可以填寫 |You can use our 
意見回饋表單 ↗|feedback form ↗
，或寄信至 |, or email 
回報問題時，附上 App 版本、iPhone 型號、iOS 版本與操作步驟，會更容易釐清。若附截圖，請先遮住姓名、照片、護照或其他敏感個資；不用寄送完整私人備份。|When reporting a problem, include the app version, iPhone model, iOS version and steps to reproduce it. If you attach screenshots, hide names, photos, passport details and other sensitive personal information first. Do not send your full private backup.
還有其他問題？|Still have a question?
告訴我們，你在使用時遇到了什麼。|Tell us what happened while using Passfolio.
寄信聯絡我們 ↗|Email us ↗
''')
pairs('''
使用條款 — Passfolio|Terms of Use — Passfolio
關於使用 Passfolio、保存旅行紀錄與購買 Pro，你需要了解的事。|What you need to know about using Passfolio, keeping your travel journals and purchasing Pro.
版本日期：2026 年 11 月 17 日|Version date: November 17, 2026
適用範圍與服務提供者|Scope and service provider
Passfolio 提供的服務|Services provided by Passfolio
使用資格與合理使用|Eligibility and acceptable use
你的內容與智慧財產權|Your content and intellectual property
免費版、Pro 與購買|Free version, Pro and purchases
定位、足跡與通知|Location, footprints and notifications
資料保存、備份與分享|Data storage, backups and sharing
第三方服務、更新與責任|Third-party services, updates and liability
停止使用、條款變更與爭議|Discontinuing use, changes and disputes
歡迎使用 Passfolio。本使用條款適用於 Passfolio iPhone App 及本介紹網站。「我們」指 Passfolio 的開發者／營運者 Jerry Jhang；「你」指使用本服務的人。|Welcome to Passfolio. These Terms apply to the Passfolio iPhone app and this website. “We” means Jerry Jhang, the developer/operator of Passfolio; “you” means the person using the service.
下載、購買及使用 App 亦受適用的 Apple 媒體服務條款及 App Store 使用規則約束。若 App Store 未提供另行適用的自訂軟體授權契約，軟體授權依 |Downloading, purchasing and using the app are also subject to the applicable Apple Media Services terms and App Store usage rules. Where no separate applicable custom license is provided in the App Store, the software is licensed under 
Apple 標準終端使用者授權合約|Apple's Standard End User License Agreement
辦理；本條款補充說明服務使用方式，不排除強制法律保障。|. These Terms supplement how the service is used and do not exclude mandatory legal protections.
Passfolio 是私人旅行紀錄工具，讓你編排照片、票根、文字與素材，收藏旅行足跡，並依功能支援分享頁面、匯出備份及還原內容。|Passfolio is a personal travel journaling tool for arranging photos, tickets, text and assets, collecting travel footprints, and sharing pages, exporting backups and restoring content where supported.
App 中的護照、印章、票根與足跡是個人紀念及設計元素，不是政府核發的證件、入出境紀錄、有效機票或官方造訪證明，不得用於身分驗證、通關或登機。|Passports, stamps, tickets and footprints in the app are personal keepsakes and design elements. They are not government-issued identification, immigration records, valid tickets or official proof of a visit, and must not be used for identity verification, border clearance or boarding.
你應具備依所在地法律使用本服務及進行購買所需的資格；依法需法定代理人同意者，應先取得同意。|You must meet the legal requirements in your jurisdiction to use the service and make purchases. Obtain a legal representative's consent first where required by law.
請勿利用本服務侵害他人著作權、肖像、隱私或其他權利，製作詐欺或違法內容，或干擾服務安全與正常運作。法律允許的研究、互通或其他法定使用不受不合理限制。|Do not use the service to infringe copyright, image rights, privacy or other rights, create fraudulent or unlawful content, or interfere with security or normal operation. Research, interoperability and other uses permitted by law are not unreasonably restricted.
你自行建立或匯入的內容，其權利仍屬於你或原權利人。你應確認自己有權使用、編輯及分享這些內容；單純匯入 App 不代表取得他人的授權。|Rights to content you create or import remain with you or the original rights holder. Make sure you have the right to use, edit and share it. Importing content into the app does not grant you permission from others.
你允許 App 在提供你選擇的儲存、編輯、預覽、去背、備份及分享功能所需範圍處理內容，不因此授權我們將私人旅行紀錄用於廣告或公開展示。|You allow the app to process content as needed for the storage, editing, preview, background removal, backup and sharing functions you choose. This does not authorize us to use private travel journals for advertising or public display.
App 程式、介面、品牌及內建素材由我們或授權人保有權利。你可依 App 功能把素材用於自己的旅行頁面與分享成果，不得將內建素材獨立擷取後轉售或再散布；第三方素材如附另行授權，依其規定辦理。|We or our licensors retain rights to the app software, interface, brand and built-in assets. You may use assets in your travel pages and shared creations through the app's features, but may not extract built-in assets for standalone resale or redistribution. Separate licenses accompanying third-party assets apply to those assets.
免費版提供八頁（第 0–7 頁）及現行免費功能。Pro 提供無限頁數、客製化紙面樣式、專屬素材庫等功能，實際內容以購買當下 App 內的方案說明為準。|The free version includes eight pages (pages 0–7) and current free features. Pro offers unlimited pages, custom paper styles, a personal asset library and other features as described in the in-app offer at the time of purchase.
現行 Pro 採一次買斷，無自動續訂；「無限頁數」不代表裝置儲存容量或效能沒有限制，也不代表承諾永久營運、所有未來新產品或所有新增服務均免費。|Pro is currently a one-time purchase without automatic renewal. “Unlimited pages” does not remove device storage or performance limits, promise perpetual operation, or mean that all future new products or added services are free.
價格、幣別及稅費依 Apple 購買確認畫面為準。款項由 Apple 處理；我們不取得完整付款卡號。請在確認商品及價格後購買；購買紀錄與授權可透過 App 的恢復購買功能核對，仍受 Apple 帳號與商品資格限制。|Apple's purchase confirmation screen determines the price, currency and taxes. Apple processes payment; we do not receive full payment card numbers. Check the product and price before buying. You can verify purchase records and entitlements through Restore Purchases, subject to Apple Account and product eligibility requirements.
退款可透過 |Refunds may be requested through 
Apple 問題回報|Apple's Report a Problem
提出，依適用法律及 Apple 流程處理；本條款不限制你依法享有的解除、退款或其他消費者權利。交易退款或授權撤銷後，Pro 功能可能停止適用。| and are handled under applicable law and Apple's procedures. These Terms do not limit your statutory cancellation, refund or other consumer rights. Pro features may become unavailable after a refund or entitlement revocation.
足跡辨識須取得你允許的位置資料，並受定位精確度、網路、地理資料、支援地點與領取規則影響，可能無法即時或正確識別每個國家、城市或機場。請勿為取得足跡進入危險或限制區域。|Footprint identification requires location information you permit and depends on accuracy, connectivity, geographic data, supported places and collection rules. It may not identify every country, city or airport accurately or immediately. Do not enter unsafe or restricted areas to collect footprints.
背景旅行提醒需要另外開啟相關設定並取得系統要求的權限。提醒會受 iOS 背景執行、電量、網路與通知設定影響，不保證必定送達，不得作為緊急、安全或行程必要通知。|Background travel reminders require separate activation and system permissions. Delivery depends on iOS background execution, battery, connectivity and notification settings and is not guaranteed. Do not rely on them for emergency, safety or essential itinerary notifications.
旅行內容主要儲存在你的裝置，現行版本沒有由我們提供的帳號雲端同步或代管備份服務。請定期匯出備份，特別是在更換裝置、移除 App、重置資料或還原備份之前。|Travel content is stored primarily on your device. The current version does not provide account-based cloud sync or hosted backups from us. Export backups regularly, especially before changing devices, removing the app, resetting data or restoring a backup.
完整備份目前未加密，可能包含照片原圖、個人資料、排版與足跡。請存放在可信任的位置，避免公開連結或交給不適當的對象。還原備份可能取代目前內容；重置或刪除後未必能復原。|Full backups are currently unencrypted and may contain original photos, personal information, layouts and footprints. Store them in a trusted location; avoid public links or inappropriate recipients. Restoring may replace current content. Reset or deleted data may not be recoverable.
你主動分享或匯出後，資料會依你選擇的對象、App 或儲存服務處理。我們無法替你收回已傳出的副本。裝置損壞、儲存空間不足、作業系統或其他因素可能造成資料遺失；這不排除我們依法應負的責任。|When you share or export data, it is handled by the recipient, app or storage service you choose. We cannot retrieve copies you have sent. Device damage, insufficient storage, operating systems or other factors may cause data loss. This does not exclude liability imposed on us by law.
Apple 的定位、購買及系統功能，以及你自行使用的雲端硬碟、分享 App 或回饋表單，另受各該服務條款與隱私政策規範。|Apple's location, purchase and system features, and any cloud storage, sharing apps or feedback forms you use, are governed separately by their respective terms and privacy policies.
我們會依產品維護需要調整功能或相容性。重大變更或停止服務，將以適當方式事先通知，並在可行範圍提供資料匯出機會；不以單方變更不合理剝奪你已取得的付費權益。|We may adjust features or compatibility as needed to maintain the product. We will provide appropriate advance notice of major changes or discontinuation and, where feasible, an opportunity to export data. We will not unreasonably deprive you of acquired paid entitlements through unilateral changes.
我們不保證服務在所有裝置與環境下完全不中斷或沒有錯誤。任何責任限制均以法律允許為限，不免除故意、重大過失或依法不得排除的責任，也不限制消費者的法定權利。|We do not guarantee uninterrupted or error-free service on every device or in every environment. Any limitation of liability applies only as permitted by law and does not exclude intentional misconduct, gross negligence, non-excludable liability or statutory consumer rights.
你可隨時停止使用服務、移除 App 或透過 App 重置本機資料。停止使用不會自動刪除已匯出的備份或第三方保存的內容，也不會自動辦理退款。|You may stop using the service, remove the app or reset local data through the app at any time. Stopping use does not automatically delete exported backups or third-party copies, or initiate a refund.
條款重大變更時，我們會更新本頁版本與日期，並以網站或 App 適當通知；依法需另行取得同意者，將另外徵求，不以單純繼續使用取代必要同意。|For material changes to these Terms, we will update this page's version and date and provide appropriate notice on the website or in the app. Where separate consent is legally required, we will request it; continued use alone does not replace required consent.
爭議優先以誠信溝通處理；準據法與管轄依適用法律決定。本條款不以指定專屬法院或外國法律，排除你所在地強制性的消費者保障與合法救濟途徑。|We aim to resolve disputes first through good-faith communication. Applicable law determines governing law and jurisdiction. These Terms do not exclude mandatory local consumer protections or lawful remedies by designating an exclusive court or foreign law.
營運者／開發者名稱：Jerry Jhang|Operator/developer: Jerry Jhang
服務與權利申請 Email：|Support and rights requests: 
你可透過上述 Email 聯絡我們。一般意見亦可透過 |You can contact us at the email above. General feedback can also be submitted through our 
意見回饋表單|feedback form
提交。|.
隱私政策 — Passfolio|Privacy Policy — Passfolio
你的回憶屬於你。這裡說明資料如何被處理，以及你可以如何選擇。|Your memories belong to you. Here is how data is handled and the choices available to you.
適用範圍與資料處理者|Scope and data controller
我們如何處理你的旅行內容|How we handle your travel content
相機、照片、檔案與辨識|Camera, photos, files and recognition
精確位置、旅行足跡與背景提醒|Precise location, footprints and background reminders
通知與裝置驗證|Notifications and device authentication
購買資料|Purchase data
備份、分享與資料安全|Backups, sharing and data security
網站、Google 表單與聯絡資料|Website, Google Forms and contact information
資料利用範圍、第三方與跨境處理|Purposes, third parties and international processing
保留期間、刪除與你的權利|Retention, deletion and your rights
未成年人、政策更新與聯絡|Minors, policy updates and contact
本政策說明 Passfolio iPhone App、本介紹網站，以及未來開放之回饋管道如何處理資料。「我們」指 Passfolio 開發者／營運者。開發者／營運者為 Jerry Jhang。|This Policy explains how data is handled by the Passfolio iPhone app, this website and feedback channels made available in the future. “We” means Jerry Jhang, the developer/operator of Passfolio.
本政策依目前已核對的功能撰寫；功能或資料處理方式改變時，我們會更新說明。第三方服務自行處理資料的方式，另適用其隱私政策。|This Policy describes the features currently reviewed. We will update it when features or data handling change. Third-party services handle data under their own privacy policies.
現行 App 不需建立 Passfolio 線上帳號。你填寫的姓名、暱稱、簡介、國家或地區、頭像，以及加入的照片、票根、文字、素材、頁面排版及足跡，主要儲存在你的裝置，供編輯、顯示、保存及還原旅行紀錄使用。|The current app does not require a Passfolio online account. Your name, nickname, bio, country or region, profile photo, and the photos, tickets, text, assets, layouts and footprints you add are stored primarily on your device to edit, display, save and restore your travel journals.
現行版本未設置由我們營運的伺服器來接收你的私人旅行頁面，亦未整合廣告追蹤或第三方使用行為分析 SDK。我們不出售你的個人資料，不將私人旅行內容用於廣告投放。|The current version has no server operated by us to receive your private travel pages and includes no advertising tracking or third-party behavioral analytics SDKs. We do not sell your personal information or use private travel content for ad targeting.
這不表示所有功能完全離線：Apple 的定位地理編碼、App Store 購買、你主動分享或備份至第三方服務，可能涉及對外連線。|This does not mean all features are entirely offline. Apple's location geocoding, App Store purchases, and sharing or backups you initiate with third-party services may involve external connections.
相機用於拍攝旅行素材或辨識護照封面的國家名稱；照片與檔案權限用於選取、匯入或依你操作儲存內容。選取的圖片可能包含人物、文件、時間或其他個人資訊，請只匯入你有權處理的內容。|The camera is used to capture travel assets or recognize the country name on a passport cover. Photo and file access supports selecting, importing or saving content at your direction. Selected images may include people, documents, times or other personal information. Only import content you are entitled to process.
目前護照封面辨識及圖片去背使用 Apple 裝置端框架，並未將圖片上傳至我們的伺服器辨識。封面辨識用於啟用時選擇國家或地區，不是要求提供護照內頁、護照號碼或完整證件影本；也可手動啟用。|Passport-cover recognition and background removal currently use Apple's on-device frameworks. Images are not uploaded to our servers for recognition. Cover recognition selects a country or region during activation; it does not request passport inner pages, passport numbers or full document copies. Manual activation is also available.
你可拒絕或調整相機、相簿及檔案存取權限。拒絕後相關拍攝或匯入功能可能無法使用，但不因此同意我們取得其他資料。|You may refuse or adjust camera, photo library and file permissions. This may disable related capture or import features, but does not grant us access to other data.
你啟用點亮足跡時，App 會取得經緯度、精確度與定位時間，用來判斷所在國家、支援的城市或機場，以及是否符合足跡領取條件。Apple 的地理編碼服務會處理位置查詢，將位置轉換為國家或地區等資訊；相關處理依 |When you activate footprint collection, the app obtains latitude, longitude, accuracy and location time to determine your country, supported city or airport, and footprint eligibility. Apple's geocoding service processes location queries to convert locations into country or region information, under 
Apple 隱私權政策|Apple's Privacy Policy
及其服務規範辦理。| and its service terms.
取得的足跡、地點與日期，以及旅行抵達相關紀錄會留在 App 本機資料中。我們未設置接收你定位軌跡的後台，也未將定位資料用於廣告。|Collected footprints, places, dates and travel-arrival records remain in local app data. We do not operate a backend receiving your location history or use location data for advertising.
如果你另外開啟背景旅行提醒，App 會請求「永遠」定位等系統權限，並在 iOS 提供重大位置變化事件時檢查所在區域，以支援新國家抵達提醒與足跡功能；不保證持續或即時執行。|If you separately enable background travel reminders, the app requests system permissions such as Always location access and checks your region when iOS provides significant location-change events, supporting new-country arrival reminders and footprints. Continuous or immediate execution is not guaranteed.
你可在 App 關閉背景旅行提醒，或在 iPhone「設定 → 隱私權與安全性 → 定位服務」調整授權及精確位置。拒絕定位會影響足跡與抵達辨識，仍可使用不需定位的頁面編輯功能。|You can disable background travel reminders in the app or adjust permissions and Precise Location in iPhone Settings → Privacy & Security → Location Services. Refusing location affects footprints and arrival recognition, but page editing that does not require location remains available.
通知目前使用裝置本機通知，呈現旅行抵達、足跡或 App 內相關訊息；現行版本未使用我們的遠端推播伺服器。你可在 iPhone 通知設定中關閉或調整顯示，鎖定畫面上的內容可能被旁人看見。|Notifications currently use local device notifications for travel arrivals, footprints and related app messages. The current version does not use a remote push server operated by us. You can disable or adjust notifications in iPhone Settings. Others may see content displayed on the lock screen.
如啟用 Face ID、Touch ID 或裝置密碼保護，驗證由 iOS 處理，App 取得驗證結果，不取得你的臉部、指紋範本或裝置密碼。App 鎖定功能不等於匯出備份已加密。|If Face ID, Touch ID or device-passcode protection is enabled, iOS handles authentication. The app receives the result, not your facial or fingerprint templates or device passcode. App locking does not mean exported backups are encrypted.
Pro 交易透過 Apple StoreKit 處理。App 會讀取 Apple 提供的商品、交易驗證及有效權益狀態，以解鎖、恢復購買或反映退款與撤銷。Apple 另依其政策處理付款與帳務資料。|Pro transactions are handled through Apple StoreKit. The app reads product information, transaction verification and entitlement status provided by Apple to unlock features, restore purchases or reflect refunds and revocations. Apple handles payment and billing data under its own policies.
我們不取得完整付款卡號。你使用 Apple 的購買、支援或診斷服務時，相關資料處理依 Apple 政策及你的系統設定辦理。|We do not receive full payment card numbers. Data handling when you use Apple's purchase, support or diagnostic services is governed by Apple's policies and your system settings.
你匯出完整備份時，檔案包含照片原圖、個人資料、頁面排版與足跡等內容。目前備份未加密，請妥善保管，避免傳送給不應接觸這些資料的人。|Full backup exports include original photos, personal information, page layouts and footprints. Backups are currently unencrypted. Keep them secure and do not send them to people who should not access this information.
你選擇 iCloud Drive、其他雲端儲存、檔案 App 或分享服務後，該服務將依自己的政策處理檔案。iOS 或你啟用的裝置備份也可能包含 App 資料，這與我們提供帳號雲端同步不同。|When you choose iCloud Drive, another cloud storage provider, the Files app or a sharing service, that service handles files under its policies. iOS or device backups you enable may also include app data. This is different from account-based cloud sync provided by us.
我們透過系統提供的儲存與權限機制保護資料，但任何裝置或傳輸方式都無法保證絕對安全。請保護裝置密碼、適時更新系統並定期備份。|We protect data using system storage and permission mechanisms, but no device or transfer method can guarantee absolute security. Protect your device passcode, keep the system updated and back up regularly.
目前網站原始碼未加入廣告追蹤、網站分析、非必要 Cookie 或自動嵌入的 Google 表單。網站上的連結只有在你主動開啟後才前往相關第三方服務。|The current website code includes no advertising tracking, website analytics, non-essential cookies or automatically embedded Google Forms. Links only take you to third-party services when you choose to open them.
目前本機預覽不透過 GitHub Pages。日後網站部署於 GitHub Pages 時，GitHub 可能為提供與保護服務處理 IP 位址、瀏覽器資訊、請求時間及其他連線紀錄，詳見 |The current local preview does not use GitHub Pages. If the website is later hosted on GitHub Pages, GitHub may process IP addresses, browser information, request times and other connection records to provide and protect its services. See the 
GitHub 隱私聲明|GitHub Privacy Statement
你可主動開啟 |You may choose to open the 
Google 意見回饋表單|Google feedback form
提交意見，實際提交欄位以表單顯示為準。你提交的回饋文字、選填聯絡資訊或主動附上的截圖，將用於回覆問題、修正錯誤與改善產品，不應包含護照內頁、完整付款資料或無關的敏感資訊。Google 將另依 | to submit feedback; the form shows the actual fields. Feedback text, optional contact details and screenshots you choose to submit are used to respond, fix errors and improve the product. Do not include passport inner pages, full payment information or unrelated sensitive information. Google handles its service data under its 
Google 隱私權政策|Privacy Policy
處理其服務資料。|.
你主動以 Email 聯絡時，我們會處理信件內容與寄件資訊，以處理該次聯絡事項；如需額外資料，我們會先說明用途並只請求必要範圍。|If you contact us by email, we process the message and sender information to address your request. If more information is needed, we will explain why and request only what is necessary.
資料僅在提供你選擇的功能、處理購買權益、回覆支援及依法履行義務所需範圍利用。本機內容主要由你與獲你授權的裝置使用者存取；分享或備份的接收對象由你選擇。|Data is used only as necessary to provide features you choose, manage purchase entitlements, respond to support requests and meet legal obligations. Local content is primarily accessed by you and authorized device users. You choose sharing and backup recipients.
Apple、未來網站託管商、Google 表單或你選擇的儲存服務，可能在你所在地以外的地區處理資料，依各自服務條件與政策辦理。我們不因此取得讀取你所有第三方資料的權限。|Apple, future website hosts, Google Forms and storage services you choose may process data outside your region under their own terms and policies. This does not give us permission to read all of your third-party data.
若依法應提供我們實際持有的資料，我們僅在合法且必要範圍處理；我們無法提供未持有、僅存在你裝置上的內容。|If the law requires us to provide data we actually hold, we act only to the extent lawful and necessary. We cannot provide content we do not hold that exists only on your device.
本機旅行內容保留至你刪除、重置或移除 App；系統備份及你匯出的副本可能仍存在，須至各儲存位置另外管理。移除 App 不代表第三方副本一併刪除。|Local travel content is retained until you delete it, reset it or remove the app. System backups and exported copies may remain and must be managed separately where stored. Removing the app does not delete third-party copies.
我們實際收到的支援聯絡資料，於處理事項及必要追蹤期間保留；目的消失後刪除或去識別化，法律要求保留或處理爭議所必要者除外。|Support contact information we receive is retained while addressing the matter and any necessary follow-up. It is then deleted or de-identified when no longer needed, except where retention is required by law or necessary for disputes.
你可依適用法律請求查詢、閱覽、複製、更正、停止蒐集處理利用或刪除我們持有的個人資料；法律允許的限制與必要身分核對仍適用。我們無法遠端修改僅存在你裝置的內容，你可在 App 編輯、匯出或重置。|Subject to applicable law, you may request access to, review, copies, correction, cessation of collection, processing or use, or deletion of personal data we hold. Lawful limitations and necessary identity checks apply. We cannot remotely change content stored only on your device; you can edit, export or reset it in the app.
權限與選填資訊可由你自由選擇；不提供時可能僅影響相應功能。必要的購買驗證資料若無法取得，付費功能可能無法解鎖或恢復。|Permissions and optional information are your choice. Withholding them may affect the corresponding features. Paid features may not unlock or restore if required purchase-verification data is unavailable.
本服務非專為兒童設計。未成年人使用或購買時，應依所在地法律取得所需的法定代理人同意。如你認為我們收到不應處理的未成年人資料，請聯絡我們處理。|The service is not designed specifically for children. Minors should obtain any legal representative's consent required by local law before using or purchasing it. Contact us if you believe we have received minors' data that we should not process.
資料處理方式重大變更時，我們會更新政策及日期，並於網站或 App 提供適當通知；依法需要同意者，將另外取得同意。|For material changes to data handling, we will update this Policy and its date and provide appropriate notice on the website or in the app. Where consent is legally required, we will obtain it separately.
資料處理者／營運者：Jerry Jhang|Data controller/operator: Jerry Jhang
隱私權與權利申請 Email：|Privacy and rights requests: 
你可查閱 |See our 
了解服務範圍。| for the scope of the service.
''')
pairs('''
旅行中的美好片刻，值得被記錄。帶上 Passfolio，自由編排照片、票根與文字，收藏旅程，也點亮你的旅行足跡。|Keep the moments that matter. Arrange photos, tickets and words in Passfolio, collect travel footprints and revisit your journey.
主要導覽|Main navigation
切換裝置|Switch device
Passfolio 在 Duo 上從護照封面展開為旅行雙頁|Passfolio on Duo unfolding from its cover into a two-page travel journal
Passfolio 真實雙頁畫面|Passfolio two-page view, captured in the app
Passfolio 首頁|Passfolio home screen
Passfolio 旅行內容頁|Passfolio travel journal page
Passfolio 真實編輯頁：日本照片、票根、文字、紙膠帶與貼紙|Actual Passfolio editor with Japan travel photos, tickets, text, washi tape and stickers
Passfolio 真實足跡通知：收集日本國家紀念章與 UKB、TPE 機場足跡|Actual footprint notifications with a Japan country stamp and UKB and TPE airport tags
Passfolio 真實雙頁模式，第 2、3 頁|Actual Passfolio two-page view, pages 2 and 3
Passfolio App 圖示|Passfolio app icon
立即於 App Store 下載 Passfolio|Download Passfolio on the App Store
頁尾導覽|Footer navigation
關閉|Close
本頁目錄|On this page
Passfolio Pro：無限頁數、客製化紙面樣式、專屬素材庫與自動去背，讓旅行回憶有更多自由。|Passfolio Pro: unlimited pages, custom paper styles, a personal asset library and automatic background removal.
Passfolio Pro 方案畫面，介紹無限頁數、紙面樣式與專屬素材庫|Passfolio Pro plan screen featuring unlimited pages, custom paper and a personal asset library
Pro 功能介紹|Pro features
Passfolio 常見問題：了解旅行手帳、國家城市機場足跡、備份與隱私，以及 Pro 購買與恢復。|Passfolio FAQ: travel journals, country, city and airport footprints, backups, privacy, Pro purchases and restoration.
問題分類|Question categories
''')
translations={k.strip():v for k,v in translations.items()}
missing=set()
def tr(text):
 if not re.search(r'[\u4e00-\u9fff]',text):return text.replace('。','.')
 key=text.strip()
 if key in translations:return translations[key]
 prefix=re.match(r'^(\d+)[　 ]+(.*)$',key)
 if prefix and prefix[2] in translations:return prefix[1]+'  '+translations[prefix[2]]
 missing.add(key);return text
class Translate(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=False);self.out=[]
 def handle_starttag(self,tag,attrs):
  result=[]
  for k,v in attrs:
   if v is None:result.append(k);continue
   if k=='lang':v='en'
   elif k in ('alt','title','aria-label','content'):v=tr(v)
   if k in ('href','src') and not v.startswith(('https:','http:','mailto:','#','data:')):
    if not re.match(r'(index|pro|faq|terms|privacy)\.html(?:#.*)?$',v):v='../'+v
   result.append(k+'="'+html.escape(v,quote=True)+'"')
  self.out.append('<'+tag+(' '+ ' '.join(result) if result else '')+'>')
 def handle_endtag(self,tag):self.out.append('</'+tag+'>')
 def handle_data(self,text):self.out.append(html.escape(tr(text),quote=False))
 def handle_entityref(self,name):self.out.append('&'+name+';')
 def handle_charref(self,name):self.out.append('&#'+name+';')
 def handle_decl(self,d):self.out.append('<!'+d+'>')
 def handle_comment(self,d):self.out.append('<!--'+d+'-->')
globe='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 6.5h14M5 17.5h14"/></svg>'
def language_menu(name,en=False):
 zh='../'+name if en else name;english=name if en else 'en/'+name
 return '<details class="language-switch"><summary aria-label="'+('Choose language' if en else '選擇語言')+'">'+globe+'<span class="language-current">'+('EN' if en else '中')+'</span></summary><div class="language-options"><a href="'+zh+'" lang="zh-Hant" hreflang="zh-Hant"'+('' if en else ' aria-current="page"')+'>繁體中文</a><a href="'+english+'" lang="en" hreflang="en"'+(' aria-current="page"' if en else '')+'>English</a></div></details>'
for name in ['index.html','pro.html','faq.html','terms.html','privacy.html']:
 path=ROOT/name;s=path.read_text()
 s=re.sub(r'<details class="language-switch">.*?</details>','',s,flags=re.S)
 s=re.sub(r'<link[^>]+href="(?:\.\./)?language.css[^>]*>','',s)
 s=re.sub(r'<script[^>]+src="(?:\.\./)?language.js[^>]*></script>','',s)
 s=re.sub(r'<link[^>]+rel="alternate"[^>]*>','',s)
 # Generate English before adding language labels to avoid translating language names.
 parser=Translate();parser.feed(s);en=''.join(parser.out)
 for is_en,content,target in [(False,s,path),(True,en,ROOT/'en'/name)]:
  base='../' if is_en else ''
  content=content.replace('</head>',f'<link rel="stylesheet" href="{base}language.css?v=20261126"><script defer src="{base}language.js?v=20261126"></script><link rel="alternate" hreflang="zh-Hant" href="{base}{name}"><link rel="alternate" hreflang="en" href="'+('' if is_en else 'en/')+name+'"></head>')
  content=content.replace('</header>',language_menu(name,is_en)+'</header>',1)
  target.write_text(content)
if missing:raise SystemExit('Missing translations: '+json.dumps(sorted(missing),ensure_ascii=False))
print('Created all five English pages with localized navigation, metadata and image descriptions.')
