import os, html
OUT = '/home/claude/webbo-site/'
UPDATED = ('10 December 2026', '১০ ডিসেম্বর ২০২৬')

PAGES = {
 'terms': {
  'title': ('Terms & Conditions', 'শর্তাবলী'),
  'intro': ('These terms explain how working with Webbo works. Every project also has its own written agreement, signed before work starts. If the agreement and these terms ever differ, the signed agreement wins.',
            'Webbo-র সাথে কাজ কীভাবে হয়, এই শর্তাবলীতে তা বলা আছে। প্রতিটি প্রজেক্টের জন্য কাজ শুরুর আগে আলাদা লিখিত চুক্তি স্বাক্ষর হয়। এই শর্তাবলী আর চুক্তির মধ্যে কোনো পার্থক্য থাকলে স্বাক্ষরিত চুক্তিই প্রযোজ্য।'),
  'sections': [
   (('Who we are', 'আমরা কারা'),
    ('Webbo is a digital studio based in Dhaka, Bangladesh. We build websites, online stores and business software, run social media pages and manage events. You can reach us on WhatsApp at +880 1998-076384 or by email at webbostudioz@yahoo.com.',
     'Webbo ঢাকা, বাংলাদেশভিত্তিক একটি ডিজিটাল স্টুডিও। আমরা ওয়েবসাইট, অনলাইন স্টোর আর বিজনেস সফটওয়্যার তৈরি করি, সোশ্যাল মিডিয়া পেজ চালাই এবং ইভেন্ট ম্যানেজ করি। হোয়াটসঅ্যাপে +880 1998-076384 অথবা ইমেইলে webbostudioz@yahoo.com-এ যোগাযোগ করুন।')),
   (('Mockups and consultations', 'মকআপ ও আলোচনা'),
     ('Your first website mockup is free and you are under no obligation to hire us. The mockup design stays Webbo\'s work until you sign an agreement with us. For software, social media and events, scope, price and timeline are confirmed with you in a consultation or meeting before any work begins.',
      'ওয়েবসাইটের প্রথম মকআপ ফ্রি, আর এর জন্য আমাদের সাথে কাজ করার কোনো বাধ্যবাধকতা নেই। চুক্তি স্বাক্ষর না হওয়া পর্যন্ত মকআপের ডিজাইন Webbo-র কাজ হিসেবেই থাকে। সফটওয়্যার, সোশ্যাল মিডিয়া ও ইভেন্টে কাজ শুরুর আগে কনসালটেশন বা মিটিংয়ে সুযোগ, দাম ও সময়সীমা আপনার সাথে নিশ্চিত করা হয়।')),
   (('Agreement and payment', 'চুক্তি ও পেমেন্ট'),
    ('Before work starts, we both sign a written agreement that sets out the scope, price, timeline and payment schedule. The payment schedule is agreed separately for each project. Payments are made only through official payment methods, and you receive a record for every payment.',
     'কাজ শুরুর আগে আমরা দুই পক্ষ একটি লিখিত চুক্তি স্বাক্ষর করি, যেখানে কাজের পরিধি, দাম, সময়সীমা আর পেমেন্টের সময়সূচি থাকে। পেমেন্টের সময়সূচি প্রতিটি প্রজেক্টের জন্য আলাদাভাবে ঠিক করা হয়। পেমেন্ট শুধু অফিশিয়াল মাধ্যমে নেওয়া হয়, আর প্রতিটি পেমেন্টের রেকর্ড আপনি পাবেন।')),
   (('Timeline', 'সময়সীমা'),
    ('Most website projects take 10–15 days on average, depending on how custom the site is. For software, social media and events, the timeline is set in your written agreement. We confirm a delivery date after you approve the mockup. If content, photos or approvals from your side arrive late, the date moves by the same amount.',
     'বেশিরভাগ ওয়েবসাইট প্রজেক্টে গড়ে ১০–১৫ দিন লাগে, সাইট কতটা কাস্টম তার উপর নির্ভর করে। সফটওয়্যার, সোশ্যাল মিডিয়া আর ইভেন্টের সময়সীমা আপনার লিখিত চুক্তিতে ঠিক করা থাকে। মকআপ অনুমোদনের পর আমরা ডেলিভারির তারিখ নিশ্চিত করি। আপনার দিক থেকে কনটেন্ট, ছবি বা অনুমোদন দেরিতে এলে তারিখও ততদিন পিছিয়ে যায়।')),
   (('Changes and support', 'পরিবর্তন ও সাপোর্ট'),
    ('Each project includes 3 rounds of changes before launch. After launch, we fix any problem in what we built for free for 1 month. Once the 3 rounds are used and the free month has ended, our free support ends. Any extra round of changes, fix, update or new feature after that is paid work, and we tell you the cost before we start.',
     'প্রতিটি প্রজেক্টে লঞ্চের আগে ৩ দফা পরিবর্তন অন্তর্ভুক্ত। লঞ্চের পর ১ মাস পর্যন্ত আমাদের তৈরি অংশের যেকোনো সমস্যা ফ্রিতে ঠিক করে দিই। ৩ দফা পরিবর্তন শেষ হলে এবং ফ্রি মাস পার হলে আমাদের ফ্রি সাপোর্ট শেষ হয়। এরপর বাড়তি দফার পরিবর্তন, সমস্যা সমাধান, আপডেট বা নতুন ফিচার সবই পেইড কাজ, আর কাজ শুরুর আগেই খরচ জানিয়ে দিই।')),
   (('Your responsibilities', 'আপনার দায়িত্ব'),
    ('You provide accurate content and confirm you have the right to use every photo, logo and text you give us. You are responsible for your products, prices, delivery and how your business follows the law.',
     'আপনি সঠিক কনটেন্ট দেবেন এবং নিশ্চিত করবেন যে আমাদের দেওয়া প্রতিটি ছবি, লোগো আর লেখা ব্যবহারের অধিকার আপনার আছে। আপনার পণ্য, দাম, ডেলিভারি আর ব্যবসা আইন মেনে চলছে কি না, সেই দায়িত্ব আপনার।')),
   (('Payment providers and other services', 'পেমেন্ট প্রোভাইডার ও অন্যান্য সার্ভিস'),
    ('Services such as bKash, Nagad, card gateways, SMS, domains and hosting are run by other companies. They approve your accounts, set their own fees and follow their own terms. We help you set them up, but we are not responsible for their decisions, fees or outages.',
     'বিকাশ, নগদ, কার্ড গেটওয়ে, এসএমএস, ডোমেইন আর হোস্টিংয়ের মতো সার্ভিস অন্য কোম্পানি চালায়। তারাই আপনার অ্যাকাউন্ট অনুমোদন করে, নিজেদের ফি ঠিক করে আর নিজেদের শর্ত মানে। আমরা সেটআপে সাহায্য করি, তবে তাদের সিদ্ধান্ত, ফি বা সার্ভিস বন্ধ থাকার দায় আমাদের নয়।')),
   (('Ownership', 'মালিকানা'),
    ('Once you have paid in full, you own your site, your content, your data and your domain. Webbo keeps the reusable tools and code it builds with, and you get a permanent licence to use them in your site. See our Copyright page for details.',
     'পুরো পেমেন্টের পর আপনার সাইট, কনটেন্ট, ডেটা আর ডোমেইনের মালিক আপনি। Webbo তার পুনরায় ব্যবহারযোগ্য টুল আর কোড নিজের কাছে রাখে, আর আপনি আপনার সাইটে সেগুলো ব্যবহারের স্থায়ী অনুমতি পান। বিস্তারিত আমাদের কপিরাইট পেজে।')),
   (('Security', 'নিরাপত্তা'),
    ('We use the protections described on our homepage, such as HTTPS, server-side keys, 2-step login and backups. No website can be guaranteed to be completely safe from attacks, so we cannot promise that a breach will never happen, but we will act quickly to fix any problem we find.',
     'আমরা হোমপেজে উল্লেখ করা সুরক্ষা ব্যবহার করি, যেমন HTTPS, সার্ভারে রাখা কী, ২-ধাপের লগইন আর ব্যাকআপ। কোনো ওয়েবসাইটই আক্রমণ থেকে শতভাগ নিরাপদ, এমন নিশ্চয়তা দেওয়া যায় না। তাই কখনো সমস্যা হবে না, এমন প্রতিশ্রুতি দিতে পারি না, তবে কোনো সমস্যা পেলে দ্রুত ঠিক করব।')),
   (('Limits of liability', 'দায়ের সীমা'),
    ('Our total responsibility for any project is limited to the amount you paid us for that project. After the free month ends, we are no longer responsible for the site\'s upkeep or for problems that appear later, including problems caused by changes made by you or others, or by updates to other services. We are not responsible for indirect losses, such as lost sales, caused by outages of other services. Nothing in these terms limits any responsibility that the law does not allow to be limited.',
     'যেকোনো প্রজেক্টের জন্য আমাদের মোট দায় সেই প্রজেক্টে আপনার পরিশোধিত অর্থের সমান পর্যন্ত সীমিত। ফ্রি মাস শেষ হওয়ার পর সাইটের রক্ষণাবেক্ষণ বা পরে দেখা দেওয়া সমস্যার দায় আমাদের নয়, আপনার বা অন্য কারো করা পরিবর্তন কিংবা অন্য সার্ভিসের আপডেটের কারণে হওয়া সমস্যাও এর মধ্যে পড়ে। অন্য কোনো সার্ভিস বন্ধ থাকার কারণে বিক্রি কমে যাওয়ার মতো পরোক্ষ ক্ষতির দায় আমাদের নয়। আইন যে দায় সীমিত করার অনুমতি দেয় না, এই শর্তাবলি তা সীমিত করে না।')),
   (('Ending a project', 'প্রজেক্ট বাতিল'),
    ('Either of us can end a project by giving written notice. You pay for the work done up to that point, as set out in the agreement, and we hand over everything that has been paid for.',
     'যেকোনো পক্ষ লিখিত নোটিশ দিয়ে প্রজেক্ট বাতিল করতে পারে। চুক্তি অনুযায়ী সেই পর্যন্ত হওয়া কাজের পেমেন্ট আপনি করবেন, আর যে অংশের পেমেন্ট হয়েছে তার সবকিছু আমরা বুঝিয়ে দেব।')),
   (('Law and changes', 'আইন ও পরিবর্তন'),
    ('These terms follow the laws of Bangladesh, and any dispute will be handled by the courts of Dhaka. We may update these terms; the date at the top shows the latest version, and signed agreements are not changed by later updates.',
     'এই শর্তাবলী বাংলাদেশের আইন অনুযায়ী পরিচালিত, আর যেকোনো বিরোধ ঢাকার আদালতে নিষ্পত্তি হবে। আমরা এই শর্তাবলী হালনাগাদ করতে পারি; উপরের তারিখে সর্বশেষ সংস্করণ দেখা যায়, আর পরের পরিবর্তনে আগে স্বাক্ষরিত চুক্তি বদলায় না।')),
  ]},
 'privacy': {
  'title': ('Privacy Policy', 'গোপনীয়তা নীতি'),
  'intro': ('We collect as little as possible, we never sell your information, and we do not use tracking or advertising cookies.',
            'আমরা যতটা সম্ভব কম তথ্য নিই, আপনার তথ্য কখনো বিক্রি করি না, আর কোনো ট্র্যাকিং বা বিজ্ঞাপনের কুকি ব্যবহার করি না।'),
  'sections': [
   (('What we collect on this website', 'এই ওয়েবসাইটে আমরা কী নিই'),
    ('When you use the “Tell us what you need” form, it opens WhatsApp with what you need, your name and your WhatsApp number filled in. Nothing is stored on this website; we only receive the message if you press send in WhatsApp.',
     '“আপনার দরকারটা বলুন” ফর্ম ব্যবহার করলে আপনার দরকার, নাম আর হোয়াটসঅ্যাপ নম্বরসহ হোয়াটসঅ্যাপ খোলে। এই ওয়েবসাইটে কিছুই সংরক্ষণ হয় না; আপনি হোয়াটসঅ্যাপে সেন্ড চাপলেই কেবল আমরা মেসেজটি পাই।')),
   (('Cookies and tracking', 'কুকি ও ট্র্যাকিং'),
    ('This website does not use tracking or advertising cookies, and we do not run ads or analytics trackers on it. Sites we build with owner logins use one essential cookie to keep you signed in.',
     'এই ওয়েবসাইটে কোনো ট্র্যাকিং বা বিজ্ঞাপনের কুকি নেই, আর আমরা এখানে কোনো বিজ্ঞাপন বা অ্যানালিটিক্স ট্র্যাকার চালাই না। আমাদের তৈরি যেসব সাইটে মালিকের লগইন আছে, সেখানে লগইন ধরে রাখতে শুধু একটি দরকারি কুকি থাকে।')),
   (('Hosting', 'হোস্টিং'),
    ('This website is hosted on GitHub Pages. Like any web host, GitHub may keep basic technical logs, such as IP addresses, to run and protect its service. Fonts are loaded from Google Fonts.',
     'এই ওয়েবসাইট GitHub Pages-এ হোস্ট করা। যেকোনো হোস্টের মতো GitHub তাদের সার্ভিস চালাতে ও সুরক্ষিত রাখতে আইপি অ্যাড্রেসের মতো সাধারণ টেকনিক্যাল লগ রাখতে পারে। ফন্ট লোড হয় Google Fonts থেকে।')),
   (('How we use what you send us', 'আপনার পাঠানো তথ্য কীভাবে ব্যবহার করি'),
    ('We use your details only to reply to you, make your mockup and work on your project. We do not sell or share them with anyone, except services you ask us to set up for you.',
     'আপনার তথ্য আমরা শুধু উত্তর দিতে, মকআপ বানাতে আর আপনার প্রজেক্টের কাজে ব্যবহার করি। এগুলো কারো কাছে বিক্রি বা শেয়ার করি না, তবে আপনি যেসব সার্ভিস সেটআপ করতে বলেন, সেগুলো ছাড়া।')),
   (('Your customers\' data', 'আপনার কাস্টমারদের তথ্য'),
    ('On sites we build for you, your customers\' orders and details belong to you. We only access them to build, fix or support your site, and we never use them for anything else.',
     'আপনার জন্য তৈরি সাইটে কাস্টমারদের অর্ডার আর তথ্যের মালিক আপনি। শুধু সাইট তৈরি, ঠিক করা বা সাপোর্টের জন্য আমরা এগুলো দেখি, অন্য কোনো কাজে কখনো ব্যবহার করি না।')),
   (('Your choices', 'আপনার পছন্দ'),
    ('You can ask us at any time what information we have about you, and ask us to correct or delete it. Message us on WhatsApp or email webbostudioz@yahoo.com.',
     'যেকোনো সময় জানতে চাইতে পারেন আপনার কোন তথ্য আমাদের কাছে আছে, আর সেটা ঠিক করতে বা মুছে দিতে বলতে পারেন। হোয়াটসঅ্যাপে মেসেজ দিন অথবা webbostudioz@yahoo.com-এ ইমেইল করুন।')),
  ]},
 'copyright': {
  'title': ('Copyright', 'কপিরাইট'),
  'intro': ('Who owns what, in plain words.', 'কোনটার মালিক কে, সহজ ভাষায়।'),
  'sections': [
   (('This website', 'এই ওয়েবসাইট'),
    ('The design, text, graphics and code of this website are © 2026 Webbo. Please do not copy them without our written permission.',
     'এই ওয়েবসাইটের ডিজাইন, লেখা, গ্রাফিক্স আর কোড © ২০২৬ Webbo। আমাদের লিখিত অনুমতি ছাড়া এগুলো কপি করবেন না।')),
   (('Demo sites', 'ডেমো সাইট'),
    ('OSTHIR and Moyna are made-up brands created by Webbo to show what we can build. They are not real businesses, and any resemblance to a real business is unintended.',
     'OSTHIR আর Moyna আমাদের কাজ দেখাতে Webbo-র বানানো কাল্পনিক ব্র্যান্ড। এগুলো আসল কোনো ব্যবসা নয়, আর কোনো আসল ব্যবসার সাথে মিল থাকলে তা অনিচ্ছাকৃত।')),
   (('Client work we show', 'ক্লায়েন্টের যে কাজ দেখাই'),
    ('We only show client projects with permission. When a client asks, we hide their name and details, as we do for our creator portfolio client.',
     'ক্লায়েন্টের প্রজেক্ট আমরা শুধু অনুমতি নিয়ে দেখাই। ক্লায়েন্ট চাইলে তাদের নাম আর তথ্য লুকিয়ে রাখি, যেমন আমাদের ক্রিয়েটর পোর্টফোলিও ক্লায়েন্টের ক্ষেত্রে করেছি।')),
   (('Your site after full payment', 'পুরো পেমেন্টের পর আপনার সাইট'),
    ('Once a project is paid in full, you own your site\'s design, your content, your data and your domain. Webbo keeps ownership of its reusable tools and code, and you receive a permanent licence to use them as part of your site.',
     'প্রজেক্টের পুরো পেমেন্টের পর আপনার সাইটের ডিজাইন, কনটেন্ট, ডেটা আর ডোমেইনের মালিক আপনি। Webbo তার পুনরায় ব্যবহারযোগ্য টুল আর কোডের মালিকানা রাখে, আর আপনি আপনার সাইটের অংশ হিসেবে সেগুলো ব্যবহারের স্থায়ী অনুমতি পান।')),
   (('Your content', 'আপনার কনটেন্ট'),
    ('Photos, logos and text you give us stay yours. By sending them, you confirm you have the right to use them on your site.',
     'আপনার দেওয়া ছবি, লোগো আর লেখা আপনারই থাকে। এগুলো পাঠানোর মাধ্যমে আপনি নিশ্চিত করেন যে সাইটে এগুলো ব্যবহারের অধিকার আপনার আছে।')),
   (('Other people\'s work', 'অন্যদের কাজ'),
    ('Fonts, icons, payment logos and services from other companies belong to their owners and are used under their own licences. Brand names such as bKash, Nagad, Visa and Mastercard belong to their owners.',
     'অন্য কোম্পানির ফন্ট, আইকন, পেমেন্ট লোগো আর সার্ভিস তাদের মালিকদের, এবং তাদের নিজস্ব লাইসেন্সে ব্যবহার করা হয়। বিকাশ, নগদ, ভিসা আর মাস্টারকার্ডের মতো ব্র্যান্ড নাম তাদের মালিকদের।')),
   (('Reporting a problem', 'সমস্যা জানাতে'),
    ('If you believe something on this website uses your work without permission, email webbostudioz@yahoo.com and we will review it and remove it quickly if needed.',
     'এই ওয়েবসাইটের কিছু যদি অনুমতি ছাড়া আপনার কাজ ব্যবহার করছে বলে মনে হয়, webbostudioz@yahoo.com-এ ইমেইল করুন। আমরা দেখে প্রয়োজনে দ্রুত সরিয়ে দেব।')),
  ]},
}
NAV = [('terms', ('Terms', 'শর্তাবলী')), ('privacy', ('Privacy', 'গোপনীয়তা')), ('copyright', ('Copyright', 'কপিরাইট'))]

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#09090B;color:#F4F4F0;font-family:Inter,'Hind Siliguri',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:#F4F4F0}
.bg{position:fixed;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(900px 500px at 80% -120px,rgba(200,255,61,.09),rgba(200,255,61,0) 70%)}
nav{position:sticky;top:0;z-index:5;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px clamp(18px,4vw,56px);background:rgba(9,9,11,.86);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(244,244,240,.06)}
.logo{display:inline-flex;align-items:center;gap:2px;text-decoration:none;font-family:'Space Grotesk',sans-serif;font-size:26px;font-weight:700;letter-spacing:-.04em}
.logo i{width:8px;height:8px;border-radius:50%;background:#C8FF3D;margin-top:10px}
.lang{position:relative;display:inline-flex;padding:3px;border-radius:999px;border:1px solid #2A2A33;background:#111116}
.lang button{position:relative;z-index:1;width:46px;height:36px;border:0;border-radius:999px;background:transparent;color:#9A9AA3;font:600 13px Inter,'Hind Siliguri',sans-serif;cursor:pointer;transition:color .3s}
.lang span{position:absolute;top:3px;left:3px;width:46px;height:36px;border-radius:999px;background:#F4F4F0;transition:transform .4s cubic-bezier(.16,1,.3,1)}
html[lang=bn] .lang span{transform:translateX(46px)}html[lang=en] .lang .en,html[lang=bn] .lang .bn{color:#0B0B0E}
html[lang=en] [lang=bn],html[lang=bn] [lang=en]{display:none!important}
main{max-width:820px;margin:0 auto;padding:64px clamp(18px,4vw,40px) 40px}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.16em;color:#8A8A93;text-transform:uppercase}
h1{margin:14px 0 0;font-family:'Space Grotesk','Hind Siliguri',sans-serif;font-size:clamp(38px,6vw,60px);font-weight:700;letter-spacing:-.04em;line-height:1.04}
.upd{margin-top:14px;font-size:13px;color:#6E6E78}
.intro{margin:28px 0 0;padding:20px 22px;border-radius:18px;background:linear-gradient(180deg,#15151A,#101014);border:1px solid #24242B;font-size:16px;line-height:1.65;color:#C9C9CF}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}.tabs a{display:inline-flex;align-items:center;min-height:40px;padding:0 16px;border-radius:999px;border:1px solid #2E2E36;text-decoration:none;font-size:14px;color:#C9C9CF}.tabs a.on{background:#F4F4F0;color:#0B0B0E;border-color:#F4F4F0}
section{display:grid;grid-template-columns:48px minmax(0,1fr);gap:14px;padding:26px 0;border-bottom:1px solid #1F1F26;animation:rise .6s cubic-bezier(.16,1,.3,1) both}
section b.n{font-family:'Space Grotesk',sans-serif;font-size:14px;font-weight:600;color:#C8FF3D;padding-top:3px}
section h2{margin:0;font-family:'Space Grotesk','Hind Siliguri',sans-serif;font-size:21px;font-weight:700;letter-spacing:-.02em}
section p{margin:8px 0 0;font-size:15px;line-height:1.7;color:#B4B4BC}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
footer{max-width:820px;margin:0 auto;padding:32px clamp(18px,4vw,40px) 60px;display:flex;flex-wrap:wrap;gap:10px 22px;font-size:13px;color:#8A8A93}footer a{color:#C9C9CF}
@media (prefers-reduced-motion: reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
"""


LEGAL_JS = """<script>(function(){function sp(el){var w=el.textContent.trim().split(/\\s+/);el.setAttribute('aria-label',el.textContent.trim());el.textContent='';w.forEach(function(x,i){var s=document.createElement('span');s.className='lg-w';s.setAttribute('aria-hidden','true');s.style.setProperty('--i',i);s.textContent=x;el.appendChild(s)})}document.querySelectorAll('main>h1 span[lang], section h2 span[lang]').forEach(sp);if(window.IntersectionObserver&&Element.prototype.animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var run=new WeakMap();var io=new IntersectionObserver(function(es){es.forEach(function(e){var t=e.target;if(!e.isIntersecting){var a=run.get(t);if(a){a.cancel();run.delete(t)}return}if(e.intersectionRatio<.1||run.has(t))return;var w=t.classList.contains('lg-w'),i=parseFloat(t.style.getPropertyValue('--i'))||0;run.set(t,t.animate([{opacity:0,translate:w?'0 .6em':'0 26px',filter:'blur(8px)'},{opacity:1,translate:'0 0',filter:'blur(0px)'}],{duration:850,delay:w?i*80:0,easing:'cubic-bezier(.16,1,.3,1)',fill:'both'}))})},{threshold:[0,.1]});document.querySelectorAll('section h2 .lg-w, section').forEach(function(x){x.style.animation='none';x.style.opacity=0;io.observe(x)})}})()</script>"""
LEGAL_FX = """
@keyframes lg-in{from{opacity:0;translate:0 26px;filter:blur(8px)}to{opacity:1;translate:0 0;filter:blur(0)}}
@keyframes lg-h{from{opacity:0;translate:0 44px;filter:blur(12px);letter-spacing:.01em}to{opacity:1;translate:0 0;filter:blur(0)}}
main>.eyebrow{animation:lg-in .8s cubic-bezier(.16,1,.3,1) .05s both}
main>h1{animation:lg-h 1s cubic-bezier(.16,1,.3,1) .18s both}
main>.upd{animation:lg-in .8s cubic-bezier(.16,1,.3,1) .4s both}
main>.tabs{animation:lg-in .8s cubic-bezier(.16,1,.3,1) .5s both}
main>.intro{animation:lg-in .9s cubic-bezier(.16,1,.3,1) .62s both}
.lg-w{display:inline-block;margin-right:.25em}
main>h1 .lg-w{animation:lg-w .9s cubic-bezier(.16,1,.3,1) calc(.2s + var(--i) * .08s) both}
@keyframes lg-w{from{opacity:0;translate:0 .6em;filter:blur(10px)}to{opacity:1;translate:0 0;filter:blur(0)}}
main>h1{animation:none}


"""
def bn_num(s):
    return ''.join('০১২৩৪৫৬৭৮৯'[int(c)] if c.isdigit() else c for c in s)

for key, pg in PAGES.items():
    en_t, bn_t = pg['title']
    secs = []
    for i, ((ten, tbn), (pen, pbn)) in enumerate(pg['sections'], 1):
        n = '%02d' % i
        secs.append('<section style="animation-delay:%.2fs"><b class="n"><span lang="en">%s</span><span lang="bn">%s</span></b><div><h2><span lang="en">%s</span><span lang="bn">%s</span></h2><p lang="en">%s</p><p lang="bn">%s</p></div></section>'
                    % (min(i, 8) * 0.04, n, bn_num(n), html.escape(ten), html.escape(tbn), html.escape(pen), html.escape(pbn)))
    tabs = ''.join('<a href="../%s/" class="%s"><span lang="en">%s</span><span lang="bn">%s</span></a>' % (k, 'on' if k == key else '', a, b) for k, (a, b) in NAV)
    doc = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · Webbo</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#09090B">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>%s</style>
<script>try{var l=localStorage.getItem('webbo-lang');if(l==='bn'||l==='en')document.documentElement.lang=l;}catch(e){}</script>
</head>
<body>
<div class="bg" aria-hidden="true"></div>
<nav>
  <a class="logo" href="../" aria-label="Webbo home"><svg viewBox="-40 -760 3399.4 820" width="88.3" height="21.3" role="img" aria-label="Webbo" style="display: block"><path d="M110 0 40 -496H165L209 -85H227L291 -496H493L557 -85H575L619 -496H744L674 0H465L401 -411H383L319 0Z M1050 14Q976 14 919.5 -17.5Q863 -49 831.5 -106.5Q800 -164 800 -242V-254Q800 -332 831.0 -389.5Q862 -447 918.0 -478.5Q974 -510 1048 -510Q1121 -510 1175.0 -477.5Q1229 -445 1259.0 -387.5Q1289 -330 1289 -254V-211H928Q930 -160 966.0 -128.0Q1002 -96 1054 -96Q1107 -96 1132.0 -119.0Q1157 -142 1170 -170L1273 -116Q1259 -90 1232.5 -59.5Q1206 -29 1162.0 -7.5Q1118 14 1050 14ZM929 -305H1161Q1157 -348 1126.5 -374.0Q1096 -400 1047 -400Q996 -400 966.0 -374.0Q936 -348 929 -305Z M1669 14Q1602 14 1566.0 -9.0Q1530 -32 1513 -60H1495V0H1371V-700H1497V-439H1515Q1526 -457 1544.5 -473.0Q1563 -489 1593.5 -499.5Q1624 -510 1669 -510Q1729 -510 1780.0 -480.5Q1831 -451 1862.0 -394.0Q1893 -337 1893 -256V-240Q1893 -159 1862.0 -102.0Q1831 -45 1780.0 -15.5Q1729 14 1669 14ZM1631 -96Q1689 -96 1728.0 -133.5Q1767 -171 1767 -243V-253Q1767 -325 1728.5 -362.5Q1690 -400 1631 -400Q1573 -400 1534.0 -362.5Q1495 -325 1495 -253V-243Q1495 -171 1534.0 -133.5Q1573 -96 1631 -96Z M2277 14Q2210 14 2174.0 -9.0Q2138 -32 2121 -60H2103V0H1979V-700H2105V-439H2123Q2134 -457 2152.5 -473.0Q2171 -489 2201.5 -499.5Q2232 -510 2277 -510Q2337 -510 2388.0 -480.5Q2439 -451 2470.0 -394.0Q2501 -337 2501 -256V-240Q2501 -159 2470.0 -102.0Q2439 -45 2388.0 -15.5Q2337 14 2277 14ZM2239 -96Q2297 -96 2336.0 -133.5Q2375 -171 2375 -243V-253Q2375 -325 2336.5 -362.5Q2298 -400 2239 -400Q2181 -400 2142.0 -362.5Q2103 -325 2103 -253V-243Q2103 -171 2142.0 -133.5Q2181 -96 2239 -96Z" fill="#F4F4F0"/><rect x="2587" y="-412" width="722.4" height="420" rx="210.0" fill="#C8FF3D"/><circle class="" cx="3099.4" cy="-202.0" r="158.0" fill="#09090B"/></svg></a>
  <div class="lang" role="group" aria-label="Language"><span aria-hidden="true"></span><button type="button" class="en" onclick="setLang('en')">EN</button><button type="button" class="bn" onclick="setLang('bn')" style="font-family:'Hind Siliguri',sans-serif">বাং</button></div>
</nav>
<main>
  <span class="eyebrow"><span lang="en">Webbo · Legal</span><span lang="bn">Webbo · আইনি তথ্য</span></span>
  <h1><span lang="en">%s</span><span lang="bn">%s</span></h1>
  <div class="upd"><span lang="en">Last updated: %s</span><span lang="bn">সর্বশেষ হালনাগাদ: %s</span></div>
  <div class="tabs">%s</div>
  <p class="intro"><span lang="en">%s</span><span lang="bn">%s</span></p>
  %s
</main>
<footer><span>© 2026 Webbo · <span lang="en">Dhaka</span><span lang="bn">ঢাকা</span></span><a href="../"><span lang="en">Home</span><span lang="bn">হোম</span></a><a href="https://wa.me/8801998076384">WhatsApp</a><a href="mailto:webbostudioz@yahoo.com">webbostudioz@yahoo.com</a></footer>
<script>function setLang(l){document.documentElement.lang=l;try{localStorage.setItem('webbo-lang',l);}catch(e){}}</script>
</body>
</html>
""" % (en_t, html.escape(pg['intro'][0]), CSS, en_t, bn_t, UPDATED[0], UPDATED[1], tabs, html.escape(pg['intro'][0]), html.escape(pg['intro'][1]), '\n  '.join(secs))
    os.makedirs(OUT + key, exist_ok=True)
    doc = doc.replace('</style>', LEGAL_FX + '</style>', 1).replace('</body>', LEGAL_JS + '</body>', 1)
    open(OUT + key + '/index.html', 'w').write(doc)
    print(key, len(doc))
