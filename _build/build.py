# Builds index.html from data.json. Run: python3 _build/build.py
# To add a show or release, edit data.json and rerun.
import json, os
from html import escape as e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, "_build", "data.json")))

ARROW = '<span class="arr" aria-hidden="true">&#8599;</span>'

def ext(url, text, cls="tlink"):
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener">{text}{ARROW}</a>'

profiles = [
    ("Resident Advisor", "https://ra.co/dj/ericleonardis"),
    ("SoundCloud", "https://soundcloud.com/eric-leonardis"),
    ("Bandcamp", "https://ericleonardis.bandcamp.com/"),
    ("Beatport", "https://www.beatport.com/artist/eric-leonardis/691720"),
    ("Traxsource", "https://www.traxsource.com/artist/445022/eric-leonardis"),
    ("House Music Fridays", "https://hmfsd.github.io/"),
]

def release_card(r):
    links = "".join(f'<li>{ext(l["url"], e(l["name"]))}</li>' for l in r["links"])
    desc = f'<p class="rel-desc">{e(r["desc"])}</p>' if r["desc"] else ""
    return f'''
        <article class="rel reveal">
          <div class="rel-cover"><img src="images/covers/{e(r["cover"])}.jpg" alt="{e(r["title"])} cover art" loading="lazy"></div>
          <p class="mono rel-meta">{e(r["meta"])}</p>
          <h3 class="rel-title">{e(r["title"])}</h3>
          {desc}
          <ul class="rel-links">{links}</ul>
        </article>'''

def show_row(s):
    title = e(s["title"])
    ra = ext(s["link"], "RA", "tlink small") if s["link"] else ""
    flyer = (f'<a class="row-flyer" href="images/flyers/{e(s["flyer"])}" target="_blank" rel="noopener" aria-label="Flyer">'
             f'<img src="images/flyers/{e(s["flyer"])}" alt="" loading="lazy"></a>') if s["flyer"] else '<span class="row-flyer empty"></span>'
    venue = f'<span class="row-venue">{e(s["venue"])}</span>' if s["venue"] else ""
    return f'''
            <li class="row">
              <span class="mono row-date">{e(s["date"])}</span>
              <span class="row-main"><span class="row-title">{title}</span>{venue}</span>
              <span class="row-ra">{ra}</span>
              {flyer}
            </li>'''

years = []
for s in d["shows"]:
    if not years or years[-1][0] != s["year"]:
        years.append((s["year"], []))
    years[-1][1].append(s)

archive = "".join(f'''
        <div class="year reveal">
          <h3 class="year-num">{y}</h3>
          <ol class="rows">{"".join(show_row(s) for s in rows)}
          </ol>
        </div>''' for y, rows in years)

flyers = [s for s in d["shows"] if s["flyer"]]
strip = "".join(f'''
          <a class="strip-item" href="images/flyers/{e(s["flyer"])}" target="_blank" rel="noopener">
            <img src="images/flyers/{e(s["flyer"])}" alt="Flyer: {e(s["title"])}" loading="lazy">
            <span class="mono">{e(s["date"])}, {e(s["year"])}</span>
          </a>''' for s in flyers)

upcoming = "".join(f'''
        <article class="up reveal" data-date="{e(u["dateISO"])}">
          <a class="up-flyer" href="images/flyers/{e(u["flyer"])}" target="_blank" rel="noopener"><img src="images/flyers/{e(u["flyer"])}" alt="Flyer: {e(u["title"])}"></a>
          <div class="up-info">
            <p class="mono kicker accent">Next up</p>
            <p class="up-date">{e(u["date"])}</p>
            <h3 class="up-title">{e(u["title"])}</h3>
            <p class="mono up-venue">{e(u["venue"])}</p>
            {ext(u["link"], "Details on Resident Advisor", "btn")}
          </div>
        </article>''' for u in d["upcoming"])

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
  <meta name="theme-color" content="#0f0e0c">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@300;400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/site.css">
</head>
<body>
  <div class="grain" aria-hidden="true"></div>

  <header class="nav">
    <a class="nav-mark" href="#top">Eric Leonardis</a>
    <nav>
      <a href="#residency">Residency</a>
      <a href="#releases">Releases</a>
      <a href="#mixes">Mixes</a>
      <a href="#shows">Shows</a>
      <a href="https://ericleonardis.github.io/">Science</a>
    </nav>
  </header>

  <main id="top">

    <section class="hero">
      <div class="hero-text">
        <p class="mono kicker">DJ &nbsp;/&nbsp; Producer &nbsp;/&nbsp; San Diego</p>
        <h1 class="hero-name">Eric<br><em>Leonardis</em></h1>
        <p class="hero-line">Deep, soulful house with mind bending acid energy.</p>
      </div>
      <figure class="hero-photo">
        <img src="images/eric-dj.jpg" alt="Eric Leonardis behind the decks on a rooftop in San Diego">
      </figure>
    </section>

    <ul class="profiles mono">
      {"".join(f"<li>{ext(u, e(n))}</li>" for n, u in profiles)}
    </ul>

    <section class="block about">
      <p class="mono label"><span>01</span>About</p>
      <p class="statement reveal">DJ and producer based in San Diego, blending deep, soulful house with mind bending acid energy. He is a resident DJ at House Music Fridays at the Air Conditioned Lounge and has supported artists including Mark E Quark, Miles Maeda, Mimi Raza, Duke Shin, Aaron Paar, and DJ Ala.</p>
      <p class="sub reveal">His releases are out on House Salad Music, Piston Recordings, Cool Contest Records, Calls and Puts Records, and reflectionsFM. He has played AC Lounge, OfficeBarSD, Songbird Speakeasy, Catch One / Union Nightclub, Heartbeat, The Brass Rail, and warehouse parties across SoCal.</p>
    </section>

    <section class="block residency" id="residency">
      <p class="mono label"><span>02</span>Residency</p>
      <div class="res reveal">
        <figure class="res-photo"><img src="images/eric-hmf.jpg" alt="Eric Leonardis at House Music Fridays" loading="lazy"></figure>
        <div class="res-info">
          <p class="mono kicker accent">Every Friday &nbsp;/&nbsp; North Park, San Diego</p>
          <h2 class="display">House Music Fridays</h2>
          <p class="mono res-venue">Resident DJ &nbsp;/&nbsp; Air Conditioned Lounge</p>
          <p>Eric is a resident at House Music Fridays, San Diego&#39;s weekly home for house music since 2015, hosted by founder Matthew Brian at Air Conditioned Lounge on 30th Street in North Park. The night has brought guests like Stacy Kidd, DJ Heather, Jesse Saunders, Gene Hunt, and Colette.</p>
          {ext("https://hmfsd.github.io/", "House Music Fridays website", "btn")}
        </div>
      </div>
    </section>

    <section class="block" id="releases">
      <p class="mono label"><span>03</span>Releases</p>
      <div class="rel-grid">{"".join(release_card(r) for r in d["releases"])}
      </div>
    </section>

    <section class="block" id="mixes">
      <p class="mono label"><span>04</span>Mixes</p>
      <div class="mix reveal">
        <iframe title="Eric Leonardis mixes on SoundCloud" height="420" scrolling="no" frameborder="no" allow="autoplay" loading="lazy"
          src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/eric-leonardis/sets/mixes&color=%23d39a5b&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&visual=true"></iframe>
      </div>
    </section>

    <section class="block" id="shows">
      <p class="mono label"><span>05</span>Shows</p>
      <div id="upcoming">{upcoming}
      </div>
      <div class="strip-wrap reveal">
        <p class="mono kicker">Flyers</p>
        <div class="strip">{strip}
        </div>
      </div>
      <div class="archive">{archive}
      </div>
      <p class="mono note">More event pages on {ext("https://ra.co/dj/ericleonardis/past-events", "Resident Advisor")}</p>
    </section>

  </main>

  <footer class="foot">
    <p class="mono label"><span>06</span>Contact</p>
    <a class="foot-mail" href="mailto:leonardiseric@gmail.com">leonardiseric@gmail.com</a>
    <div class="foot-row mono">
      <span>Eric Leonardis, San Diego</span>
      {ext("https://ericleonardis.github.io/", "Science")}
    </div>
  </footer>

  <script>
    // Hide upcoming shows after their date; hide the block if none are left.
    (function () {{
      var today = new Date(); today.setHours(0, 0, 0, 0);
      var left = 0;
      document.querySelectorAll('.up').forEach(function (el) {{
        if (new Date(el.dataset.date + 'T23:59:59') < today) el.remove(); else left++;
      }});
      if (!left) document.getElementById('upcoming').remove();
    }})();
    // Fade sections in as they scroll into view.
    (function () {{
      var els = document.querySelectorAll('.reveal');
      if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {{
        els.forEach(function (el) {{ el.classList.add('in'); }}); return;
      }}
      var io = new IntersectionObserver(function (entries) {{
        entries.forEach(function (en) {{ if (en.isIntersecting) {{ en.target.classList.add('in'); io.unobserve(en.target); }} }});
      }}, {{ rootMargin: '0px 0px -8% 0px' }});
      els.forEach(function (el) {{ io.observe(el); }});
    }})();
    // Nav gets a backdrop once you scroll.
    (function () {{
      var nav = document.querySelector('.nav');
      var f = function () {{ nav.classList.toggle('scrolled', scrollY > 40); }};
      f(); addEventListener('scroll', f, {{ passive: true }});
    }})();
  </script>
</body>
</html>
'''
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("wrote index.html:", len(d["releases"]), "releases,", len(d["shows"]), "past shows,", len(flyers), "flyers")
