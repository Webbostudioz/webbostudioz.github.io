# Wording pass (10 Dec 2026): process, FAQ and page text no longer assume "website only". Runs after services_tabs, before build.
OUT = '/home/claude/webbo-canvas/project/'
MARK = "Do you only build websites?"
R = [
 # --- process ---
 ("L('Message us on WhatsApp. What do you sell, who are your customers, and what should the site do?', 'হোয়াটসঅ্যাপে মেসেজ দিন। কী বিক্রি করেন, আপনার গ্রাহক কারা, আর সাইটে কী কী থাকা দরকার?')",
  "L('Message us on WhatsApp. What do you do, who are your customers, and what do you need: a website, software, social media or an event?', 'হোয়াটসঅ্যাপে মেসেজ দিন। আপনার ব্যবসা কী, গ্রাহক কারা, আর কী দরকার: ওয়েবসাইট, সফটওয়্যার, সোশ্যাল মিডিয়া নাকি ইভেন্ট?')"),
 ("L('Ask the right questions and plan the pages', 'সঠিক প্রশ্ন করে পেজগুলোর পরিকল্পনা করি')", "L('Ask the right questions and plan the work', 'সঠিক প্রশ্ন করে কাজের পরিকল্পনা করি')"),
 ("t: L('Free mockup', 'ফ্রি মকআপ'), kicker: L('STEP 02 · FREE MOCKUP', 'ধাপ ০২ · ফ্রি মকআপ')", "t: L('Mockup or meeting', 'মকআপ বা মিটিং'), kicker: L('STEP 02 · MOCKUP OR MEETING', 'ধাপ ০২ · মকআপ বা মিটিং')"),
 ("L('We design how your website will look and send it to you, free. Ask for changes until it feels right.', 'আপনার সাইট দেখতে কেমন হবে, তা ফ্রিতে ডিজাইন করে পাঠাই। পছন্দ না হওয়া পর্যন্ত পরিবর্তন চাইতে পারেন।')",
  "L('For websites, we design how it will look and send it to you, free. Ask for changes until it feels right. For software, social media and events, we talk it through in a consultation or meeting first, then confirm the plan with you.', 'ওয়েবসাইটের ক্ষেত্রে দেখতে কেমন হবে তা ফ্রিতে ডিজাইন করে পাঠাই। পছন্দ না হওয়া পর্যন্ত পরিবর্তন চাইতে পারেন। সফটওয়্যার, সোশ্যাল মিডিয়া ও ইভেন্টে আগে কনসালটেশন বা মিটিংয়ে বসে সবটা আলোচনা করি, তারপর পরিকল্পনা নিশ্চিত করি।')"),
 ("L('After you approve and we sign the agreement, we build it with your photos, products and details, mobile first.', 'আপনি রাজি হলে ও চুক্তি স্বাক্ষরের পর, আপনার ছবি, প্রোডাক্ট ও তথ্য দিয়ে মোবাইল-ফার্স্ট সাইট বানাই।')",
  "L('After you approve and we sign the agreement, we get to work with your content and details. Websites and software are built mobile first.', 'আপনি রাজি হলে ও চুক্তি স্বাক্ষরের পর, আপনার কনটেন্ট ও তথ্য নিয়ে কাজ শুরু করি। ওয়েবসাইট ও সফটওয়্যার মোবাইল-ফার্স্ট করে বানাই।')"),
 ("L('Build, test on phones and keep you updated', 'বানাই, ফোনে পরীক্ষা করি, আপডেট জানাই')", "L('Build, test and keep you updated', 'বানাই, পরীক্ষা করি, আপডেট জানাই')"),
 ("head: L('Your site goes live', 'আপনার সাইট লাইভ')", "head: L('It goes live', 'সবকিছু লাইভ')"),
 ("L('We put it online and show you the simple panel, so you can update photos, products or menus yourself.', 'সাইট অনলাইনে চালু করি আর সহজ প্যানেলটি দেখিয়ে দিই, যাতে ছবি, প্রোডাক্ট বা মেনু নিজেই আপডেট করতে পারেন।')",
  "L('We put it live and show you how to run it, so you can update photos, products or menus yourself.', 'চালু করে দিই আর কীভাবে চালাতে হয় দেখিয়ে দিই, যাতে ছবি, প্রোডাক্ট বা মেনু নিজেই আপডেট করতে পারেন।')"),
 ("L('Share your new link with customers', 'নতুন লিংক গ্রাহকদের সাথে শেয়ার করুন')", "L('Show it to your customers', 'গ্রাহকদের দেখান')"),
 ("L('Launch it and show you the panel', 'লঞ্চ করি আর প্যানেল দেখিয়ে দিই')", "L('Launch it and walk you through it', 'লঞ্চ করি আর বুঝিয়ে দিই')"),
 ("L('Four steps · about 10–15 days in total', 'চারটি ধাপ · মোট গড়ে ১০–১৫ দিন')", "L('Four steps · websites take about 10–15 days', 'চারটি ধাপ · ওয়েবসাইটে গড়ে ১০–১৫ দিন')"),
 # --- FAQ ---
 ("[L('How long does a website take?', 'ওয়েবসাইট বানাতে কত দিন লাগে?'), L(\"On average 10–15 days, depending on how custom your site is. We'll give you a clear date after the mockup.\", 'গড়ে ১০–১৫ দিন, সাইট কতটা কাস্টমাইজড তার ওপর নির্ভর করে। মকআপের পর নির্দিষ্ট তারিখ জানিয়ে দেব।')],",
  "[L('How long does a project take?', 'একটা প্রজেক্টে কত দিন লাগে?'), L('Websites take 10–15 days on average, depending on how custom they are. Software, social media and events depend on the size of the job. Either way, you get a clear date or plan before we start.', 'ওয়েবসাইটে গড়ে ১০–১৫ দিন লাগে, কতটা কাস্টমাইজড তার ওপর নির্ভর করে। সফটওয়্যার, সোশ্যাল মিডিয়া আর ইভেন্টের সময় কাজের আকারের ওপর নির্ভর করে। যেকোনোটাতেই কাজ শুরুর আগে নির্দিষ্ট তারিখ বা পরিকল্পনা জানিয়ে দেব।')],"),
 ("L('Do I need a domain?', 'আমার কি ডোমেইন লাগবে?')", "L('Do I need a domain for my website?', 'ওয়েবসাইটের জন্য কি ডোমেইন লাগবে?')"),
 ("L('Hosting is free on our setup. You only pay the yearly fee for a custom domain if you want one.', 'আমাদের সেটআপে হোস্টিং ফ্রি। নিজস্ব ডোমেইন নিলে শুধু তার বাৎসরিক ফি দিতে হবে।')",
  "L('For websites, hosting is free on our setup and you only pay the yearly fee for a custom domain if you want one. For software, social media and events, the price is agreed with you in writing before we start.', 'ওয়েবসাইটের হোস্টিং আমাদের সেটআপে ফ্রি, নিজস্ব ডোমেইন নিলে শুধু তার বাৎসরিক ফি দিতে হবে। সফটওয়্যার, সোশ্যাল মিডিয়া আর ইভেন্টের দাম কাজ শুরুর আগেই লিখিতভাবে ঠিক করা হয়।')"),
 ("const FQ = [\n", "const FQ = [\n      [L('Do you only build websites?', 'আপনারা কি শুধু ওয়েবসাইট বানান?'), L('No. We build websites and online stores, make business software like POS and stock, run social media pages, and manage events with ticketing. Tell us what you need on WhatsApp and we will point you to the right one.', 'না। আমরা ওয়েবসাইট ও অনলাইন স্টোর বানাই, POS আর স্টকের মতো বিজনেস সফটওয়্যার তৈরি করি, সোশ্যাল মিডিয়া পেজ চালাই, আর টিকিটিংসহ ইভেন্ট ম্যানেজ করি। হোয়াটসঅ্যাপে আপনার কী দরকার জানান, আমরা ঠিক কোনটা লাগবে বলে দেব।')],\n\n      [L('What does business software include?', 'বিজনেস সফটওয়্যারে কী কী থাকে?'), L('Usually a POS with barcode scanning, one stock count for your shop and website, alerts for orders and low stock, sales reports and staff logins. We build it around how your business works.', 'সাধারণত বারকোড স্ক্যানসহ POS, দোকান আর ওয়েবসাইটের জন্য একটাই স্টকের হিসাব, অর্ডার আর স্টক কমার নোটিফিকেশন, বিক্রির রিপোর্ট আর স্টাফ লগইন। আপনার ব্যবসা যেভাবে চলে, সেভাবেই বানাই।')],\n      [L('What does social media handling cover?', 'সোশ্যাল মিডিয়া হ্যান্ডলিংয়ে কী কী থাকে?'), L('We plan the content, make posts and reels, answer comments and messages, and send you a short report every month. What is covered and the price are agreed in writing before we start.', 'কনটেন্ট প্ল্যান, পোস্ট আর রিলস বানানো, কমেন্ট ও মেসেজের উত্তর দেওয়া, আর প্রতি মাসে ছোট একটা রিপোর্ট পাঠানো। কী কী থাকবে আর দাম কত, তা কাজ শুরুর আগেই লিখিতভাবে ঠিক করা হয়।')],\n      [L('Can you run our event?', 'আপনারা কি আমাদের ইভেন্ট সামলাতে পারবেন?'), L('Yes. We handle planning, vendors and the schedule, ticketing with QR entry, and a team on the day. We built the ticketing for The No Outsiders.', 'হ্যাঁ। প্ল্যানিং, ভেন্ডর আর সময়সূচি, QR এন্ট্রিসহ টিকিটিং, আর অনুষ্ঠানের দিন আমাদের টিম, সবই সামলাই। The No Outsiders-এর টিকিটিং আমরা বানিয়েছি।')],\n"),
 ("L('The things shop and café owners ask us most. Still unsure? Message us on WhatsApp.', 'দোকান ও ক্যাফে মালিকরা আমাদের যা সবচেয়ে বেশি জিজ্ঞেস করেন। আরও জানতে হোয়াটসঅ্যাপে মেসেজ দিন।')",
  "L('The things business owners and creators ask us most. Still unsure? Message us on WhatsApp.', 'ব্যবসার মালিক আর ক্রিয়েটররা আমাদের যা সবচেয়ে বেশি জিজ্ঞেস করেন। আরও জানতে হোয়াটসঅ্যাপে মেসেজ দিন।')"),

 ("formEyebrow: L('FREE, NO COMMITMENT', 'ফ্রি, কোনো বাধ্যবাধকতা নেই'), ", ""),
]
for name in ('Main.dc.html', 'HomePhone.dc.html'):
    s = open(OUT + name).read(); assert MARK not in s, name
    for a, b in R:
        assert s.count(a) == 1, (name, s.count(a), a[:70])
        s = s.replace(a, b)
    open(OUT + name, 'w').write(s); print(name, len(s))

# nav: translate the FAQ link (Main template literal) and define nFaq in both files' strings
for name in ('Main.dc.html', 'HomePhone.dc.html'):
    s = open(OUT + name).read()
    if name == 'Main.dc.html':
        a = 'color: #C9C9CF">FAQ</a>'
        assert s.count(a) == 1
        s = s.replace(a, 'color: #C9C9CF">{{t.nFaq}}</a>')
    k = "nProcess: L('Process', 'প্রক্রিয়া')"
    assert s.count(k) == 1, name
    s = s.replace(k, k + ", nFaq: L('FAQ', 'প্রশ্নোত্তর')")
    open(OUT + name, 'w').write(s)
