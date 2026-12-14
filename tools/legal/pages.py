"""Generate the legal pages of zenoir.fatestudio.id: one URL per language.

Each body file holds <div lang="id">…</div> and <div lang="en">…</div>. The Indonesian part is written to
docs/<id_slug>/index.html, the English part to docs/<en_slug>/index.html. The ID/EN switch links the two
URLs. The Indonesian URL forwards to the English one when the visitor chose English before (zenoir-lang),
asked for ?lang=en (old links), or has a non-Indonesian browser and no saved choice.

usage (dari akar repo): python3 tools/legal/pages.py tools/legal docs
"""
import re
import sys

PAGES = [
    # (body file, id slug, en slug, id title, en title, id desc, en desc)
    ('privasi.html', 'privasi', 'privacy',
     'Kebijakan Privasi · Zenoir Guard', 'Privacy Policy · Zenoir Guard',
     'Kebijakan privasi Zenoir Guard: data yang dikumpulkan, izin di HP, penyedia layanan, dan cara menghapus akun.',
     'Zenoir Guard privacy policy: data collected, phone permissions, service providers, and how to delete your account.'),
    ('hapus-akun.html', 'hapus-akun', 'delete-account',
     'Hapus akun · Zenoir Guard', 'Delete account · Zenoir Guard',
     'Cara menghapus akun Zenoir Guard dari aplikasi atau lewat email, serta data yang dihapus dan disimpan.',
     'How to delete your Zenoir Guard account in the app or by email, and what data is deleted or kept.'),
    ('ketentuan.html', 'ketentuan', 'terms',
     'Ketentuan Layanan · Zenoir Guard', 'Terms of Service · Zenoir Guard',
     'Ketentuan layanan Zenoir Guard: akun, langganan Premium dan Family, pembatalan, dan batasan tanggung jawab.',
     'Zenoir Guard terms of service: account, Premium and Family subscriptions, cancellation, and limitations.'),
]
SLUG_EN = {p[1]: p[2] for p in PAGES}
SITE = 'https://zenoir.fatestudio.id'

FOOTER = {
    'id': [('privasi', 'Kebijakan privasi'), ('hapus-akun', 'Hapus akun'), ('ketentuan', 'Ketentuan layanan')],
    'en': [('privacy', 'Privacy policy'), ('delete-account', 'Delete account'), ('terms', 'Terms of service')],
}

CSS = '''  :root { --bg: #ffffff; --surface: #fafafa; --text: #000000; --muted: #737373; --line: #dbdbdb; --accent: #000000; --accent-text: #ffffff; }
  @media (prefers-color-scheme: dark) { :root { --bg: #000000; --surface: #101010; --text: #f3f5f7; --muted: #8a8a8a; --line: #262626; --accent: #ffffff; --accent-text: #000000; } }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--text); line-height: 1.65;
    font-family: system-ui, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
  a { color: var(--accent); }
  .wrap { max-width: 46rem; margin: 0 auto; padding: 0 1.25rem; }
  header { border-bottom: 1px solid var(--line); background: var(--surface); }
  header .wrap { display: flex; align-items: center; justify-content: space-between; height: 3.5rem; gap: 1rem; }
  .brand { display: flex; align-items: center; gap: .6rem; font-weight: 700; color: var(--text); text-decoration: none; }
  .lang { display: flex; }
  .lang a { font-size: .85rem; color: var(--muted); text-decoration: none; border: 1px solid var(--line); padding: .15rem .6rem; }
  .lang a:first-child { border-radius: 99px 0 0 99px; }
  .lang a:last-child { border-radius: 0 99px 99px 0; border-left: 0; }
  .lang a[aria-current="true"] { background: var(--accent); color: var(--accent-text); border-color: var(--accent); }
  main { padding-block: 2.5rem 3rem; }
  h1 { font-size: clamp(1.7rem, 4vw, 2.2rem); line-height: 1.2; margin: 0 0 .5rem; letter-spacing: -.01em; }
  h2 { font-size: 1.15rem; margin: 2rem 0 .5rem; }
  .meta { color: var(--muted); margin: 0 0 1.5rem; }
  li { margin-bottom: .35rem; }
  footer { border-top: 1px solid var(--line); color: var(--muted); font-size: .9rem; padding-block: 1.5rem; }'''

# Indonesian URL: forward to English when asked (?lang=en), when English was chosen before, or when the
# browser is not Indonesian and nothing was chosen. ?lang=id or the ID switch keeps Indonesian.
FORWARD = '''<script>
  (function () {
    var q = /[?&]lang=(id|en)\\b/.exec(location.search), saved = null;
    try { saved = localStorage.getItem('zenoir-lang'); } catch (e) {}
    var want = q ? q[1] : (saved || ((navigator.language || 'id').toLowerCase().indexOf('id') === 0 ? 'id' : 'en'));
    if (want === 'en') location.replace('../{en}/' + location.hash);
  })();
</script>
'''
REMEMBER = '''<script>
  document.querySelectorAll('[data-set-lang]').forEach(function (a) {
    a.addEventListener('click', function () { try { localStorage.setItem('zenoir-lang', a.dataset.setLang); } catch (e) {} });
  });
</script>
'''


def part(body, lang):
    m = re.search(r'<div lang="%s">\n(.*?)\n  </div>' % lang, body, re.S)
    if not m:
        sys.exit('bagian %s tidak ditemukan' % lang)
    return m.group(1)


def page(lang, title, desc, content, id_slug, en_slug):
    self_slug = id_slug if lang == 'id' else en_slug
    links = ' · '.join('<a href="../%s/">%s</a>' % (s, t) for s, t in FOOTER[lang])
    switch = (
        '<a href="../%s/?lang=id" data-set-lang="id" hreflang="id" aria-current="%s">ID</a>'
        '<a href="../%s/" data-set-lang="en" hreflang="en" aria-current="%s">EN</a>'
    ) % (id_slug, str(lang == 'id').lower(), en_slug, str(lang == 'en').lower())
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{SITE}/{self_slug}/">
<link rel="alternate" hreflang="id" href="{SITE}/{id_slug}/">
<link rel="alternate" hreflang="en" href="{SITE}/{en_slug}/">
<link rel="icon" href="../icon.svg" type="image/svg+xml">
{FORWARD.replace('{en}', en_slug) if lang == 'id' else ''}<style>
{CSS}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <a class="brand" href="../"><img src="../icon.svg" alt="" width="28" height="28"> Zenoir Guard</a>
    <nav class="lang" aria-label="Bahasa / Language">{switch}</nav>
  </div>
</header>
<main class="wrap">
{content}
</main>
<footer>
  <div class="wrap">Zenoir Guard by Fate Studio · {links}</div>
</footer>
{REMEMBER}</body>
</html>
'''


def main():
    body_dir, docs = sys.argv[1:3]
    for body_file, id_slug, en_slug, id_title, en_title, id_desc, en_desc in PAGES:
        body = open(f'{body_dir}/{body_file}').read()
        en = part(body, 'en')
        # Links inside English content go to English URLs.
        for s_id, s_en in SLUG_EN.items():
            en = re.sub(r'href="\.\./%s/(\?lang=en)?"' % s_id, f'href="../{s_en}/"', en)
        for lang, title, desc, content, slug in (
            ('id', id_title, id_desc, part(body, 'id'), id_slug),
            ('en', en_title, en_desc, en, en_slug),
        ):
            with open(f'{docs}/{slug}/index.html', 'w') as f:
                f.write(page(lang, title, desc, content, id_slug, en_slug))


main()
