import re, os
PH='(max-width: 767px)'; DK='(min-width: 768px)'
SRC='/home/claude/webbo-canvas/project/'
OUT='/home/claude/webbo-site/'
BLOB={'cdec1e2e63cdb892a36d6d44623510f9':'anon-full.jpg','86eb0040a5660c9521ea2d6dcc344da2':'anon-mfull.jpg','f19dd3d010331b01636842fcd573bddb':'tno-full.jpg','639e1a8e058a5da586dd1354ffbc91fe':'tno-mfull.jpg','05ae1f1ea83498f8cf99d9f03b08c58d':'demo-shop-desk.jpg','3ebf2eb1741220d1c4c6e2ed9ae12929':'demo-shop-mob.jpg','c96da20a7351ce7971a387be4d758819':'demo-cafe-desk.jpg','bf254643b719b10f312aafe4fe921ac5':'demo-cafe-mob.jpg'}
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
      '<title>%s</title>\n<meta name="description" content="%s">\n<meta name="theme-color" content="#09090B">\n<link rel="icon" href="%sassets/favicon.svg" type="image/svg+xml">\n'
      '%s\n<style>\n%s\n%s\n</style>\n</head>\n<body>\n<div id="app"></div>\n%s\n<script src="%sassets/dc-lite.js"></script>\n<script>\n%s\ndcMount(document.getElementById("app"), [%s]);\n</script>\n</body>\n</html>\n')%(
      title, desc, prefix, '\n'.join(links), '\n'.join(props), '\n'.join(csss), '\n'.join(tpls), prefix, '\n'.join(jss), ', '.join(views))
    os.makedirs(os.path.dirname(OUT+path), exist_ok=True)
    open(OUT+path,'w').write(html)
    print(path, len(html))

page('index.html','Webbo · Websites for Dhaka businesses','Webbo builds websites for shops, cafés, events and creators in Dhaka. Free first mockup, 10–15 days on average, Bangla and English.',
     [('HomePhone.dc.html',PH,'HomeComp',False),('Main.dc.html',None,'HomeComp',True)],'')
page('osthir/index.html','OSTHIR · Streetwear shop (Webbo concept demo)','A concept shop site by Webbo: product grid, quick view and checkout with bKash, Nagad, card or cash on delivery.',
     [('DemoShopPhone.dc.html',PH,'ShopPhone',False),('DemoShop.dc.html',None,'ShopDesk',False)],'../')
page('moyna/index.html','Moyna Coffee · Café site (Webbo concept demo)','A concept café site by Webbo: menu, order-ahead with payment, table booking, in Bangla and English.',
     [('DemoCafePhone.dc.html',PH,'CafePhone',False),('DemoCafe.dc.html',None,'CafeDesk',False)],'../')
