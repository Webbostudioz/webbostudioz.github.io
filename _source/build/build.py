import re, os
PH='(max-width: 767px)'; DK='(min-width: 768px)'
SRC='/home/claude/webbo-canvas/project/'
OUT='/home/claude/webbo-site/'
BLOB={'cdec1e2e63cdb892a36d6d44623510f9':'anon-full.jpg','86eb0040a5660c9521ea2d6dcc344da2':'anon-mfull.jpg','f19dd3d010331b01636842fcd573bddb':'tno-full.jpg','639e1a8e058a5da586dd1354ffbc91fe':'tno-mfull.jpg','05ae1f1ea83498f8cf99d9f03b08c58d':'demo-shop-desk.jpg','3ebf2eb1741220d1c4c6e2ed9ae12929':'demo-shop-mob.jpg','c96da20a7351ce7971a387be4d758819':'demo-cafe-desk.jpg','bf254643b719b10f312aafe4fe921ac5':'demo-cafe-mob.jpg','fa3925a2595738e27ac536018d6dd8bc':'osthir-desk.jpg','d0a107f4ffcc403f0dbcdec7f69d4947':'osthir-mob.jpg','f2324d4f890b744d8c10facab54aa06b':'kaash-desk.jpg','3f376d709391fa95a6cd4b04b15f91b5':'kaash-mob.jpg','1f4bf8d4d5b5906ff1874154d27d4513':'tno-tix-full.jpg','1d42e4f18814eea136f5252c93d65936':'tno-tix-mfull.jpg','85c3e979412b89184e4ba9a3b971f28d':'nasta-desk.jpg','5f5747450c71a234f23e564e700709cc':'nasta-mob.jpg','565f066e2bb5034791cb608ee63d477d':'nasta-desk.webp','9647ccfa05801a468208f5f1361c4b5d':'nasta-mob.webp','ec0458bad25bbb71ef28d88f7793e03e':'osthir-desk.webp','2b477d6f6d7c0075da3aaea40a5305e5':'osthir-mob.webp','2653f3d991265a8709e4e68c0b86bdd7':'osthir-desk.mp4','ea60b3f85399011d298a2271194f965c':'osthir-mob.mp4','f06a4d4b9a87be4c947ede9c35ad4f90':'nasta-desk.mp4','feecc607f6522684dd29ca5d1c9e3e0e':'nasta-mob.mp4','bc19064a11aa780fd690f0557a648a2e':'osthir-desk-poster.jpg','32ba157c4f24748b0e61cfe2a29c0daa':'osthir-mob-poster.jpg','466cbb55727203089a3d6ef6564a2318':'nasta-desk-poster.jpg','80182fa54b39123c154cdf3c1d3b3478':'nasta-mob-poster.jpg'}
def load(name, prefix):
    s=open(SRC+name).read()
    for k,v in BLOB.items(): s=s.replace('/_blob/'+k, prefix+'assets/img/'+v)
    assert '/_blob/' not in s, name
    helmet=s[s.index('<helmet>')+8:s.index('</helmet>')]
    links=re.findall(r'<link[^>]*>',helmet)
    css=re.search(r'<style>(.*?)</style>',helmet,re.S).group(1)
    tpl=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    tpl=re.sub(r'<sc-for list="([^"]*)" as="([^"]*)"[^>]*>',r'<template data-sc="for" data-list="\1" data-as="\2">',tpl)
    tpl=re.sub(r'<sc-if value="([^"]*)"[^>]*>',r'<template data-sc="if" data-value="\1">',tpl)
    tpl=tpl.replace('</sc-for>','</template>').replace('</sc-if>','</template>')
    assert 'sc-for' not in tpl and 'sc-if' not in tpl, name
    js=s[s.index('class Component'):s.rindex('</script>')]
    return links, css, tpl, js
def split_props(css):
    props=re.findall(r'@property[^{]*\{[^}]*\}',css)
    for p in props: css=css.replace(p,'')
    return props, css
SITE='https://webbostudioz.github.io/'
OGT='Webbo — Web Design &amp; Development Studio'
OGD='Fast, modern websites, designed and built to help businesses grow online.'
OG=('<link rel="canonical" href="'+SITE+'">\n<link rel="apple-touch-icon" href="'+SITE+'assets/apple-touch-icon.png">\n'
    '<meta property="og:type" content="website">\n<meta property="og:site_name" content="Webbo">\n<meta property="og:url" content="'+SITE+'">\n'
    '<meta property="og:title" content="'+OGT+'">\n<meta property="og:description" content="'+OGD+'">\n'
    '<meta property="og:image" content="'+SITE+'assets/og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
    '<meta property="og:image:alt" content="Webbo — Web design &amp; development studio">\n<meta property="og:locale" content="en_US">\n'
    '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="'+OGT+'">\n<meta name="twitter:description" content="'+OGD+'">\n'
    '<meta name="twitter:image" content="'+SITE+'assets/og.png">\n').replace('%','%%')
def page(path, title, desc, variants, prefix):
    links=[]; props=[]; csss=[]; tpls=[]; jss=[]; views=[]
    for i,(name,media,cls,share) in enumerate(variants):
        l,c,t,j=load(name,prefix)
        for x in l:
            if x not in links: links.append(x)
        pr,c=split_props(c)
        for x in pr:
            if x not in props: props.append(x)
        cm=media or (DK if len(variants)>1 and not variants[1][3] else None)
        if cm: csss.append('@media %s{\n%s\n}'%(cm,c))
        else: csss.append(c)
        tid='tpl%d'%i
        tpls.append('<template id="%s">%s</template>'%(tid,t))
        if not share:
            jss.append(j.replace('class Component extends DCLogic','class %s extends DCLogic'%cls,1))
        views.append('{ media: %s, tpl: %r, cls: %s }'%(repr(media) if media else 'null', tid, cls))
    html=('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
      '<title>%s</title>\n<meta name="description" content="%s">\n<meta name="theme-color" content="#09090B">\n<link rel="icon" href="%sassets/favicon.svg" type="image/svg+xml">\n'+OG+
      '%s\n<style>\n%s\n%s\n</style>\n</head>\n<body>\n<div id="app"></div>\n%s\n<script src="%sassets/dc-lite.js"></script>\n<script>\n%s\ndcMount(document.getElementById("app"), [%s]);\n</script>\n</body>\n</html>\n')%(
      title, desc, prefix, '\n'.join(links), '\n'.join(props), '\n'.join(csss), '\n'.join(tpls), prefix, '\n'.join(jss), ', '.join(views))
    os.makedirs(os.path.dirname(OUT+path), exist_ok=True)
    open(OUT+path,'w').write(html)
    print(path, len(html))

page('index.html','Webbo — Web Design &amp; Development Studio','Webbo is a web design and development studio. We design and build fast, modern websites that help businesses grow online.',
     [('HomePhone.dc.html',PH,'HomeComp',False),('Main.dc.html',None,'HomeComp',True)],'')
# the two demo sites are plain hand-built pages (React Bits style), kept in _source/demos
import shutil
DEMOS='/home/claude/demos/'
for d in ['osthir','nasta']:
    shutil.rmtree(OUT+d, ignore_errors=True); shutil.copytree(DEMOS+d, OUT+d); print(d+'/index.html', os.path.getsize(OUT+d+'/index.html'))
for f in ['favicon.svg','og.png','apple-touch-icon.png']:
    shutil.copy(DEMOS+f, OUT+'assets/'+f)
for f in ['osthir-desk.mp4','osthir-mob.mp4','nasta-desk.mp4','nasta-mob.mp4','osthir-desk-poster.jpg','osthir-mob-poster.jpg','nasta-desk-poster.jpg','nasta-mob-poster.jpg','tno-tix-full.jpg','tno-tix-mfull.jpg']:
    shutil.copy(DEMOS+f, OUT+'assets/img/'+f)
# older demo addresses send people to the current cafe demo
for old in ['moyna','kaash']:
    shutil.rmtree(OUT+old, ignore_errors=True); os.makedirs(OUT+old)
    open(OUT+old+'/index.html','w').write('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Moved · Webbo</title><meta http-equiv="refresh" content="0; url=../nasta/"><link rel="canonical" href="https://webbostudioz.github.io/nasta/"></head><body style="background:#C8577A;color:#fff;font-family:sans-serif"><p>This demo moved to <a style="color:#fff" href="../nasta/">Nasta Bowls</a>.</p></body></html>\n')
