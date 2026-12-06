# Builds index.html from data.json. Run: python3 _build/build.py
# To add a show or release, edit data.json and rerun.
import json, os
from html import escape as e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "_build")
d = json.load(open(os.path.join(B, "data.json")))

def icon_path(name):
    return open(os.path.join(B, "icons", name + ".txt")).read().strip()

def svg(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{icon_path(name)}"/></svg>'

ICON = {
    "SoundCloud": "soundcloud", "Bandcamp": "bandcamp", "Beatport": "beatport",
    "Traxsource": "traxsource", "Instagram": "instagram", "Apple Music": "applemusic",
}

def glyph(name):
    if name == "Resident Advisor":
        return '<span class="ra" aria-hidden="true">RA</span>'
    return svg(ICON[name])

def icon_btn(name, url, cls="ico"):
    return (f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener" '
            f'aria-label="{e(name)}" title="{e(name)}">{glyph(name)}</a>')

profiles = [
    ("Resident Advisor", "https://ra.co/dj/ericleonardis"),
    ("Instagram", "https://instagram.com/ericleonardis"),
    ("SoundCloud", "https://soundcloud.com/eric-leonardis"),
    ("Bandcamp", "https://ericleonardis.bandcamp.com/"),
    ("Beatport", "https://www.beatport.com/artist/eric-leonardis/691720"),
    ("Traxsource", "https://www.traxsource.com/artist/445022/eric-leonardis"),
]
HMF = "https://hmfsd.github.io/"

def icon_row(cls=""):
    return (f'<div class="icons {cls}">' + "".join(icon_btn(n, u) for n, u in profiles) +
            f'<a class="hmf-pill" href="{HMF}" target="_blank" rel="noopener" title="House Music Fridays">'
            f'<img src="images/brand/hmf-logo.png" alt="House Music Fridays"></a></div>')

def release_card(r):
    links = "".join(icon_btn(l["name"], l["url"], "ico sm") for l in r["links"])
    main = next((l for l in r["links"] if l["name"] == "Bandcamp"), r["links"][0])
    parts = [p.strip() for p in r["meta"].split("·")]
    label, date = parts[0], parts[-1]
    cat = " · ".join(parts[1:-1])
    desc = f'<p class="rel-desc">{e(r["desc"])}</p>' if r["desc"] else ""
    return f'''
        <article class="rel">
          <a class="rel-cover" href="{e(main["url"])}" target="_blank" rel="noopener" title="{e(r["title"])} on {e(main["name"])}"><img src="images/covers/{e(r["cover"])}.jpg" alt="{e(r["title"])} cover art" loading="lazy"></a>
          <h3 class="rel-title">{e(r["title"])}</h3>
          <p class="rel-label">{e(label)}</p>
          <p class="meta">{e(" · ".join(x for x in [cat, date] if x))}</p>
          {desc}
          <div class="rel-links">{links}</div>
        </article>'''

def show_row(s):
    ra = (f'<a class="ra-link" href="{e(s["link"])}" target="_blank" rel="noopener">RA&nbsp;&#8599;</a>'
          if s["link"] else "")
    flyer = (f'<a class="row-flyer" href="images/flyers/{e(s["flyer"])}" target="_blank" rel="noopener" aria-label="Flyer">'
             f'<img src="images/flyers/{e(s["flyer"])}" alt="" loading="lazy"></a>') if s["flyer"] else '<span class="row-flyer"></span>'
    venue = f'<span class="row-venue">{e(s["venue"])}</span>' if s["venue"] else ""
    return f'''
            <li class="row">
              <span class="meta row-date">{e(s["date"])}</span>
              <span class="row-main"><span class="row-title">{e(s["title"])}</span>{venue}</span>
              <span class="row-ra">{ra}</span>
              {flyer}
            </li>'''

years = []
for s in d["shows"]:
    if not years or years[-1][0] != s["year"]:
        years.append((s["year"], []))
    years[-1][1].append(s)
archive = "".join(f'''
          <div class="year">
            <h3 class="year-num">{y}</h3>
            <ol class="rows">{"".join(show_row(s) for s in rows)}
            </ol>
          </div>''' for y, rows in years)

flyers = [s for s in d["shows"] if s["flyer"]]
strip = "".join(f'''
          <a class="strip-item" href="images/flyers/{e(s["flyer"])}" target="_blank" rel="noopener">
            <img src="images/flyers/{e(s["flyer"])}" alt="Flyer: {e(s["title"])}" loading="lazy">
            <span class="meta">{e(s["date"])}, {e(s["year"])}</span>
          </a>''' for s in flyers)

def fb(u):
    return (f'<a class="btn" href="{e(u["facebook"])}" target="_blank" rel="noopener">Facebook event &#8599;</a>'
            if u.get("facebook") else "")

upcoming = "".join(f'''
      <article class="card yellow up" data-date="{e(u["dateISO"])}">
        <a class="up-flyer" href="images/flyers/{e(u["flyer"])}" target="_blank" rel="noopener"><img src="images/flyers/{e(u["flyer"])}" alt="Flyer: {e(u["title"])}"></a>
        <div>
          <p class="meta">Next show · {e(u["date"])}</p>
          <h3 class="up-title">{e(u["title"])}</h3>
          <p class="up-venue">{e(u["venue"])}</p>
          <div class="btns"><a class="btn" href="{e(u["link"])}" target="_blank" rel="noopener">Details on RA &#8599;</a>{fb(u)}</div>
        </div>
      </article>''' for u in d["upcoming"])

latest = d["releases"][0]
latest_url = latest["links"][0]["url"]
latest_date = latest["meta"].split("·")[-1].strip()

ticker_words = ["Acid", "Deep House", "Disco", "House Music Fridays", "San Diego"]
ticker = "".join(f'<span>{w}</span><i>&#10022;</i>' for w in ticker_words) * 3

DESC = "DJ and producer based in San Diego, blending deep, soulful house with acid. Resident at House Music Fridays, Air Conditioned Lounge."

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Eric Leonardis | DJ and Producer</title>
  <meta name="description" content="{DESC}">
  <meta property="og:title" content="Eric Leonardis | DJ and Producer">
  <meta property="og:description" content="{DESC}">
  <meta property="og:image" content="https://ericleonardis.github.io/music/images/eric-dj.jpg">
  <meta property="og:url" content="https://ericleonardis.github.io/music/">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#fefdf7">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/site.css">
</head>
<body>

  <header class="top">
    <nav class="top-l"><a href="#releases">Releases</a><a href="#mixes">Mixes</a><a href="#shows">Shows</a></nav>
    <a class="top-logo" href="#home"><img src="images/brand/logo.png" alt="Dr. Eric Leonardis"></a>
    <nav class="top-r"><a href="#residency">Residency</a><a href="#contact">Contact</a><a href="https://ericleonardis.github.io/">Science</a></nav>
  </header>

  <main id="home">

    <section class="hero">
      <div class="card lavender hero-card">
        <img class="hero-logo" src="images/brand/logo.png" alt="Dr. Eric Leonardis">
        <p class="hero-line">Deep, soulful house with mind bending acid energy. Resident DJ at House Music Fridays, San Diego.</p>
        <a class="new-pill" href="{e(latest_url)}" target="_blank" rel="noopener">
          <img src="images/covers/{e(latest["cover"])}.jpg" alt="">
          <span><span class="meta">New · {e(latest_date)}</span><b>{e(latest["title"])}</b></span>
          <span class="pill-arr">&#8599;</span>
        </a>
        {icon_row()}
      </div>
      <figure class="card hero-photo">
        <img src="images/eric-dj.jpg" alt="Eric Leonardis behind the decks on a rooftop in San Diego">
      </figure>
    </section>

    <div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}{ticker}</div></div>

    <section class="about">
      <div class="card pink about-card">
        <p>DJ and producer based in San Diego, blending deep, soulful house with mind bending acid energy. He is a resident DJ at House Music Fridays at the Air Conditioned Lounge and has supported artists including Colette, Mark E Quark, Miles Maeda, and Aaron Paar.</p>
        <p class="about-sub">His releases are out on House Salad Music, Piston Recordings, Cool Contest Records, Calls and Puts Records, and reflectionsFM. He has played AC Lounge, OfficeBarSD, Songbird Speakeasy, Catch One / Union Nightclub, Heartbeat, The Brass Rail, and warehouse parties across SoCal.</p>
      </div>
      <blockquote class="card yellow quote">
        <p>&ldquo;Eric Leonardis is like a Bond villain in the house music scene.&rdquo;</p>
        <cite>Bobby Lava</cite>
      </blockquote>
    </section>

    <section class="sec" id="residency">
      <div class="sec-head"><h2>DJ Residency</h2><span class="meta big">Every Friday · San Diego</span></div>
      <div class="res">
        <figure class="card res-photo"><img src="images/eric-hmf.jpg" alt="Eric Leonardis at House Music Fridays" loading="lazy"></figure>
        <div class="card cream res-info">
          <div class="res-logos"><img src="images/brand/hmf-logo.png" alt="House Music Fridays" class="hmf"><img src="images/brand/ac-lounge-logo.png" alt="The Air Conditioned Lounge" class="acl"></div>
          <p class="meta">Resident DJ · Air Conditioned Lounge, San Diego</p>
          <p>Eric is a resident at House Music Fridays, San Diego&#39;s weekly home for house music since 2015, hosted by founder Matthew Brian at Air Conditioned Lounge on 30th Street in North Park. The night has brought guests like Stacy Kidd, DJ Heather, Jesse Saunders, Gene Hunt, and Colette.</p>
          <a class="btn" href="{HMF}" target="_blank" rel="noopener">HMF website &#8599;</a>
        </div>
      </div>
    </section>

    <section class="sec" id="releases">
      <div class="sec-head"><h2>Releases</h2><span class="meta">{len(d["releases"])} releases</span></div>
      <div class="crate">{"".join(release_card(r) for r in d["releases"])}
      </div>
    </section>

    <section class="sec" id="mixes">
      <div class="sec-head"><h2>Mixes</h2><a class="meta" href="https://soundcloud.com/eric-leonardis/sets/mixes" target="_blank" rel="noopener">All on SoundCloud &#8599;</a></div>
      <div class="card lavender mix">
        <iframe title="Eric Leonardis mixes on SoundCloud" height="460" scrolling="no" frameborder="no" allow="autoplay" loading="lazy"
          src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/eric-leonardis/sets/mixes&color=%23c294df&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&visual=false"></iframe>
      </div>
    </section>

    <section class="sec" id="shows">
      <div class="sec-head"><h2>Shows</h2><a class="meta" href="https://ra.co/dj/ericleonardis/past-events" target="_blank" rel="noopener">All on RA &#8599;</a></div>
      <div id="upcoming">{upcoming}
      </div>
      <div class="strip">{strip}
      </div>
    </section>


    <section class="sec" id="contact">
      <div class="card pink contact">
        <h2>Get in touch</h2>
        <p>Booking and inquiries, San Diego and Los Angeles.</p>
        <a class="mail" href="mailto:leonardiseric@gmail.com">leonardiseric@gmail.com</a>
        {icon_row("center")}
      </div>
    </section>

    <section class="sec" id="past-shows">
      <div class="sec-head"><h2>Past shows</h2><a class="meta" href="https://ra.co/dj/ericleonardis/past-events" target="_blank" rel="noopener">All on RA &#8599;</a></div>
      <div class="card cream archive">{archive}
      </div>
    </section>

  </main>

  <footer class="foot">
    <span>Eric Leonardis · San Diego</span>
    <a href="https://ericleonardis.github.io/">Science site &#8599;</a>
  </footer>

  <script>
    // Hide upcoming shows after their date; hide the block if none are left.
    (function () {{
      var today = new Date(); today.setHours(0, 0, 0, 0); var left = 0;
      document.querySelectorAll('.up').forEach(function (el) {{
        if (new Date(el.dataset.date + 'T23:59:59') < today) el.remove(); else left++;
      }});
      if (!left) document.getElementById('upcoming').remove();
    }})();
  </script>
</body>
</html>
'''
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("wrote index.html:", len(d["releases"]), "releases,", len(d["shows"]), "past shows,", len(flyers), "flyers")
