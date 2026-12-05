#!/usr/bin/env python3
"""Write the static pages for burnigray.github.io. Standard library only."""

import html
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://burnigray.github.io"


def e(text):
    return html.escape(text, quote=True)


def jpeg_size(path):
    with open(path, "rb") as handle:
        if handle.read(2) != b"\xff\xd8":
            raise ValueError(path)
        while True:
            marker_prefix = handle.read(1)
            if not marker_prefix:
                break
            if marker_prefix != b"\xff":
                continue
            marker = handle.read(1)
            if marker in (b"\xd8", b"\xd9"):
                continue
            if marker == b"\xda":
                break
            length = int.from_bytes(handle.read(2), "big")
            if marker in (b"\xc0", b"\xc1", b"\xc2"):
                handle.read(1)
                height = int.from_bytes(handle.read(2), "big")
                width = int.from_bytes(handle.read(2), "big")
                return width, height
            handle.read(length - 2)
    raise ValueError(path)


def img(src, alt, eager=False):
    width, height = jpeg_size(ROOT / src.lstrip("/"))
    loading = "eager" if eager else "lazy"
    fetch = ' fetchpriority="high"' if eager else ""
    return (
        f'<img src="{e(src)}" alt="{e(alt)}" width="{width}" height="{height}" '
        f'loading="{loading}" decoding="async"{fetch}>'
    )


def plate(src, alt, caption, eager=False):
    return (
        f'<figure class="plate">{img(src, alt, eager=eager)}'
        f"<figcaption>{caption}</figcaption></figure>"
    )


def video(youtube_id, title, label, short=False):
    kind = "short" if short else "wide"
    watch = (
        f"https://www.youtube.com/shorts/{youtube_id}"
        if short
        else f"https://youtu.be/{youtube_id}"
    )
    return f"""<figure class="video">
  <div class="video-frame {kind}">
    <iframe src="https://www.youtube-nocookie.com/embed/{e(youtube_id)}?rel=0" title="{e(title)}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
  </div>
  <figcaption><a href="{e(watch)}">{e(label)}</a></figcaption>
</figure>"""


def p(text):
    return f"<p>{html.escape(text, quote=False)}</p>"


WORKS = [
    {
        "slug": "mind-the-gap",
        "title": "Mind the Gap",
        "year": "2023",
        "medium_index": "Installation. Multi-channel video (mono, sound, 45 seconds), and a suitcase. 35 × 26 × 44 cm.",
        "image": "/images/mind-the-gap-suitcase.jpg",
        "image_alt": "Open record suitcase in a concrete corner, with a phone and an iPad showing video inside.",
        "description": "Installation with a phone, an iPad, and a record suitcase. Multi-channel video, 45 seconds, 2023.",
    },
    {
        "slug": "water-cycle",
        "title": "Water Cycle",
        "year": "2023",
        "medium_index": "Performance, 5 minutes. Studio Building, RCA Battersea, London.",
        "image": "/images/water-cycle-wringing.jpg",
        "image_alt": "BurniGRay kneeling and wringing water from a cloth into a glass, with a white plate beside her.",
        "description": "Performance, 5 minutes, Studio Building, RCA Battersea, London, 2023.",
    },
    {
        "slug": "a-priori",
        "title": "A priori",
        "year": "2024",
        "medium_index": "Toolkit (teamwork). Map, zine, net bag, hammer, gloves, handbook, postcards, labelled fossils, brush and tickets. Dimensions variable.",
        "image": "/images/a-priori-bag.jpg",
        "image_alt": "A hand holding a string net bag that contains the A priori toolkit.",
        "description": "Toolkit made in Folkestone with Agelos Kotzias, Chang Meng, and Jingning Qi, 2024.",
    },
    {
        "slug": "all-this-has-nothing-to-do-with-her",
        "title": "All This Has Nothing to Do with Her",
        "year": "2024",
        "medium_index": "Installation. Mixed media and video (monochrome, silent, 14 minutes 51 seconds). Dimensions variable.",
        "image": "/images/all-this-installation.jpg",
        "image_alt": "Gallery installation with a line of dated hairballs, a suspended wooden structure, rusted metal, and a video projection.",
        "description": "Installation of mixed media and silent video on time, cultural dislocation, and identity in the Chinese diaspora, 2024.",
    },
    {
        "slug": "waiting",
        "title": "Waiting",
        "year": "2022",
        "medium_index": "Performance, 12 hours, Guangzhou. Multi-channel video (colour, sound, 12 hours), and 31 colour-ink paintings on paper.",
        "image": "/images/waiting-installation.jpg",
        "image_alt": "Gallery installation of Waiting: a long row of small paintings, two benches, and video monitors.",
        "description": "Twelve-hour performance in Guangzhou on 27 October 2022, with video and 31 colour-ink paintings.",
    },
    {
        "slug": "eternal-return",
        "title": "Eternal Return",
        "year": "2022–2023",
        "lead": "Series of works, 2022–2023",
        "medium_index": "Painting, performance, video and installation.",
        "image": "/images/eternal-return-installation.jpg",
        "image_alt": "Installation with a weathered door, a slatted screen, and a video monitor in a gallery.",
        "description": "A series of paintings, a performance, a video, and the installation Three Doors, 2022–2023.",
    },
    {
        "slug": "fictional-time",
        "title": "Fictional Time",
        "year": "2022",
        "medium_index": "Installation. Five custom candles, video (color, sound), metal stand and four metal trays. Dimensions variable.",
        "image": "/images/fictional-time-wide.jpg",
        "image_alt": "Five candle clocks hanging in front of a projection of blue, green, and yellow light.",
        "description": "Installation of five custom candle clocks and a video projection, 2022.",
    },
]


def shell(path, title, description, body, current=None):
    canonical = SITE + path
    nav = [
        ("/works/", "Works", "works"),
        ("/cv/", "CV", "cv"),
        ("/#contact", "Contact", None),
    ]
    links = []
    for href, label, key in nav:
        current_attr = ' aria-current="page"' if key and key == current else ""
        links.append(f'<a href="{href}"{current_attr}>{label}</a>')
    home_current = ' aria-current="page"' if current == "home" else ""
    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta name="author" content="BurniGRay">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#f6f3ec">
  <link rel="canonical" href="{e(canonical)}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/css/site.css">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{e(canonical)}">
  <meta property="og:image" content="{SITE}/images/portrait.jpg">
  <meta property="og:locale" content="en_GB">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="wrap">
      <a class="wordmark" href="/"{home_current}>BurniGRay</a>
      <nav class="site-nav" aria-label="Primary">
        {''.join(links)}
      </nav>
    </div>
  </header>
  <main id="content">
    <div class="wrap">
      {body}
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p><a href="mailto:burnigray@gmail.com">burnigray@gmail.com</a></p>
      <p><a href="https://www.instagram.com/burnigray/">Instagram @burnigray</a></p>
      <p>burnigray.com</p>
      <p class="note">An additional homepage. burnigray.com is separate.</p>
    </div>
  </footer>
</body>
</html>
"""
    destination = ROOT / "index.html" if path == "/" else ROOT / path.strip("/") / "index.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(document, encoding="utf-8")
    return destination


def work_links():
    items = []
    for work in WORKS:
        items.append(
            f'<li><a href="/works/{work["slug"]}/"><span class="t">{e(work["title"])}</span>'
            f'<span class="y">{e(work["year"])}</span></a></li>'
        )
    return '<ul class="work-links">' + "".join(items) + "</ul>"


def home():
    statement = f"""
      <h1 class="home-title">BurniGRay</h1>
      <p class="aka">Jingru Ao (Ao Jingru)</p>
      <p class="role">PhD researcher in Fine Art<br>Glasgow School of Art</p>
      <div class="split">
        <div class="prose">
          {p("BurniGRay (Jingru Ao) is a practice-based PhD researcher in Fine Art at the Glasgow School of Art, in her first year. The doctorate started in 2026. She holds an MFA in Arts and Humanities from the Royal College of Art (2024). As a multimedia artist, BurniGRay’s practice primarily encompasses moving image, installation, painting, and performance. Her work is deeply rooted in temporality and the plurality of temporal experiences, with her creative process typically revolving around the exploration and interrogation of commonly accepted concepts of space, time, memory, and philosophy. She explores the often overlooked relationships between self and others in collective life, revealing the complex meanings of contemporary existence.")}
          {p("BurniGRay’s work has been exhibited at M P Birla Millennium Gallery, Safehouse 2 and Ugly Duck in London, and York Art Gallery in York, and was longlisted for the Aesthetica Art Prize 2025 by Aesthetica Magazine.")}
        </div>
        <figure class="portrait">
          {img("/images/portrait.jpg", "Portrait of BurniGRay (Jingru Ao).", eager=True)}
        </figure>
      </div>
      <section class="block" aria-labelledby="research-heading">
        <h2 id="research-heading">Research</h2>
        <p class="research-title">Creating Non-linear Temporal Experiences in Moving Image Installations through Hesitant Intervals and Episodic Memory</p>
        <div class="prose">
          {p("This research develops a creative methodology using moving image installation to manipulate viewers’ hesitant intervals through temporal layering and visual rhythm, activating episodic memory to generate non-linear subjective temporal experiences.")}
        </div>
        <ol class="questions">
          <li>{e("How does the activation of episodic memory through hesitant intervals influence viewers’ temporal experience in moving image installations?")}</li>
          <li>{e("What artistic strategies of temporal layering and visual rhythm can create hesitant intervals that trigger episodic memory activation?")}</li>
        </ol>
      </section>
      <section class="block" aria-labelledby="works-heading">
        <h2 id="works-heading">Works</h2>
        {work_links()}
      </section>
      <section class="block" id="contact" aria-labelledby="contact-heading">
        <h2 id="contact-heading">Contact</h2>
        <ul class="contact">
          <li><a href="mailto:burnigray@gmail.com">burnigray@gmail.com</a></li>
          <li><a href="https://www.instagram.com/burnigray/">Instagram @burnigray</a></li>
          <li>burnigray.com</li>
        </ul>
        <p class="note">burnigray.com is the website named in the printed portfolio. This page is an additional homepage.</p>
      </section>
      <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "BurniGRay",
        "alternateName": ["Jingru Ao", "Ao Jingru"],
        "email": "burnigray@gmail.com",
        "url": "{SITE}/",
        "jobTitle": "PhD researcher in Fine Art",
        "affiliation": {{
          "@type": "CollegeOrUniversity",
          "name": "Glasgow School of Art"
        }},
        "alumniOf": [
          {{"@type": "CollegeOrUniversity", "name": "Royal College of Art"}},
          {{"@type": "CollegeOrUniversity", "name": "Guangdong University of Technology"}}
        ],
        "sameAs": ["https://www.instagram.com/burnigray/"]
      }}
      </script>
    """
    shell(
        "/",
        "BurniGRay — Jingru Ao",
        "BurniGRay (Jingru Ao) is a PhD researcher in Fine Art at the Glasgow School of Art. Moving image, installation, painting, and performance on time, memory, and space.",
        statement,
        current="home",
    )


def works_index():
    rows = []
    for index, work in enumerate(WORKS):
        rows.append(
            f'<a class="index-link" href="/works/{work["slug"]}/">'
            f'{img(work["image"], "", eager=(index == 0))}'
            f'<span><h2>{e(work["title"])}</h2>'
            f'<p class="index-year">{e(work["year"])}</p>'
            f'<p class="index-medium">{e(work["medium_index"])}</p></span></a>'
        )
    body = f"""
      <p class="kicker">Portfolio</p>
      <h1>Works</h1>
      <div class="catalogue">{''.join(rows)}</div>
    """
    shell(
        "/works/",
        "Works — BurniGRay",
        "Works by BurniGRay: Mind the Gap, Water Cycle, A priori, All This Has Nothing to Do with Her, Waiting, Eternal Return, and Fictional Time.",
        body,
        current="works",
    )


def facts(pairs):
    rows = []
    for term, detail in pairs:
        rows.append(f"<div><dt>{e(term)}</dt><dd>{detail}</dd></div>")
    return f'<dl class="facts">{"".join(rows)}</dl>'


def pager(index):
    parts = []
    if index > 0:
        previous = WORKS[index - 1]
        parts.append(
            f'<a href="/works/{previous["slug"]}/"><span>Previous</span><strong>{e(previous["title"])}</strong></a>'
        )
    if index < len(WORKS) - 1:
        nxt = WORKS[index + 1]
        parts.append(
            f'<a class="next" href="/works/{nxt["slug"]}/"><span>Next</span><strong>{e(nxt["title"])}</strong></a>'
        )
    return f'<nav class="series" aria-label="Other works">{"".join(parts)}</nav>'


def work_pages():
    pages = {
        "mind-the-gap": f"""
          {facts([
              ("Medium", e("Installation")),
              ("Details", e("Multi-channel video (mono, sound, 45 seconds), and a suitcase")),
              ("Dimensions", e("35 × 26 × 44 cm")),
          ])}
          {plate("/images/mind-the-gap-suitcase.jpg", "Open record suitcase in a concrete corner, holding a phone and an iPad that show video.", "Mind the Gap, 2023. 35 × 26 × 44 cm.", eager=True)}
          <div class="prose">
            {p("This work consists of three parts: a mobile phone, an iPad, and an old record suitcase. The mobile phone plays a video I shot at the corner of a glass wall of a building in Battersea, interspersed with intermittent traffic noise. The iPad displays a real-time interactive program from Touch Designer projected from a PC. I used the mobile phone's camera to capture real-time footage and created a partitioned delay effect. The suitcase is a cheap find from a vintage market, old-fashioned but in excellent condition.")}
            {p("Urban architecture fragments human activities into discontinuous dynamic behaviors, creating a naturally occurring phenomenon of temporal and spatial discontinuities, easily replicated by technology. The present and past external spaces' human activities are repeatedly mapped within internal spaces, differing in time and space yet feeling familiar. The combination of outdated footage with real-time shooting, emerging technology with old containers, and the capture from inside to outside with the glimpse from outside to inside, all seem to signify something. Silent emotions are born from the delay of all things.")}
          </div>
          {plate("/images/mind-the-gap-screens.jpg", "Close view inside the suitcase: a phone showing a glass-walled street corner, and an iPad showing a delayed image of the same space.", "The phone plays footage of a glass-walled corner in Battersea. The iPad shows a partitioned delay made from the phone camera.")}
          {plate("/images/mind-the-gap-with-figure.jpg", "The open suitcase in a concrete corner, with a person in a dark sleeve and denim standing beside it.", "The suitcase in a corner.")}
          <h2>Exhibited</h2>
          <ul class="cv-list">
            <li><span class="when">Mar. 2024</span><span><em>Welcome to the UK</em><span class="where">Ugly Duck, London, UK. March 15–17, 2024.</span></span></li>
            <li><span class="when">Jul. 2024</span><span><em>Completion in Motion: the Showcase</em><span class="where">Safehouse 2, London, UK. July 20–21, 2024.</span></span></li>
          </ul>
          {plate("/images/mind-the-gap-ugly-duck.jpg", "The record suitcase against a peeling brick wall in an exhibition space, with cables on the floor.", "Installation view, Welcome to the UK, Ugly Duck, London, March 15–17, 2024.")}
          {plate("/images/mind-the-gap-safehouse.jpg", "The open suitcase on a worn floor in a room with peeling plaster, its screens lit.", "Installation view, Completion in Motion: the Showcase, Safehouse 2, London, July 20–21, 2024.")}
          {plate("/images/mind-the-gap-safehouse-room.jpg", "The suitcase in a room with damaged walls, a red fire extinguisher, and a doorway onto stairs.", "Safehouse 2, London, July 2024.")}
          <h2>Documentation</h2>
          {video("fugWJR1G4dQ", "Mind the Gap, installation view", "Installation view on YouTube")}
          {video("T436RLAbMc4", "Mind the Gap, detail view", "Detail view on YouTube")}
        """,
        "water-cycle": f"""
          {facts([
              ("Medium", e("Performance")),
              ("Duration", e("5 minutes")),
              ("Place", e("Studio Building, RCA Battersea, London")),
          ])}
          {plate("/images/water-cycle-wringing.jpg", "BurniGRay kneeling on a concrete floor, wringing water from a cloth into a cut-glass tumbler, with a white plate beside her.", "Water Cycle, 2023. Studio Building, RCA Battersea, London.", eager=True)}
          <div class="prose">
            {p("I knelt on the ground, wrung the water from a soaked cloth into the glass in front of me, picked up the glass, held the water in my mouth, and attempted to speak. Then I spat the water back into the glass, absorbed it again with the cloth, and wrung the water back into the glass. I repeated this process for five minutes until the water in the glass was completely depleted.")}
          </div>
          <figure class="plate">
            <div class="seq">
              {img("/images/water-cycle-kneel.jpg", "BurniGRay kneeling in a white studio beside a plate on the floor.")}
              {img("/images/water-cycle-mouth.jpg", "BurniGRay kneeling and holding a glass to her mouth.")}
              {img("/images/water-cycle-wring.jpg", "BurniGRay kneeling and wringing a cloth above a glass.")}
            </div>
            <figcaption>Stills from the performance, Studio Building, RCA Battersea, London, 2023.</figcaption>
          </figure>
          <h2>Documentation</h2>
          {video("g_uw8CMq4f0", "Water Cycle, documentation video", "Documentation video on YouTube")}
        """,
        "a-priori": f"""
          {facts([
              ("Medium", e("Toolkit (teamwork)")),
              ("Details", e("Map, zine, net bag, hammer, gloves, handbook, postcards, labelled fossils, brush and tickets")),
              ("Dimensions", e("Dimensions variable")),
          ])}
          {plate("/images/a-priori-bag.jpg", "A hand and forearm holding a string net bag packed with a rolled paper, a hammer, and other tools, against a white wall.", "A priori, 2024. Net bag with the toolkit.", eager=True)}
          <div class="prose">
            {p("The project is located in the Folkestone area within the Kent National Geological Park and centres around the rich fossil resources as its core theme. It merges the process of ancient fossil formation with modern digital art, allowing audiences to engage in a conversation with fossils across millions of years. The purpose of the project, as the name A priori suggests, is to view the present as a form of a priori history of the future, where digital fossils compress and seal billions of years of time into the present, making every participant part of this temporal journey to experience and contemplate the multidimensionality of time.")}
            {p("Team members: Agelos Kotzias, BurniGRay, Chang Meng, Jingning Qi")}
            {p("Support by Kent Downs")}
          </div>
          {plate("/images/a-priori-toolkit.jpg", "The toolkit laid flat: a folded illustrated map, a hammer, a brush, black gloves, postcards, labelled fossils, a zine, a handbook, tickets, and a net bag.", "Map, zine, net bag, hammer, gloves, handbook, postcards, labelled fossils, brush and tickets.")}
        """,
        "all-this-has-nothing-to-do-with-her": f"""
          {facts([
              ("Medium", e("Installation")),
              ("Details", e("Mixed media and video (monochrome, silent, 14 minutes 51 seconds)")),
              ("Dimensions", e("Dimensions variable")),
          ])}
          {plate("/images/all-this-installation.jpg", "A gallery corner with a vertical string of dark hairballs, a suspended wooden structure, a curved rusted metal piece, and a projector on the floor.", "All This Has Nothing to Do with Her, 2024.", eager=True)}
          <div class="prose">
            <p><em>All This Has Nothing to Do with Her</em> {e("is a series of sculptures that examines the themes of time, cultural dislocation, and identity within the context of the Chinese Diaspora. The work features a series of hairballs collected over a year, each marked with a date, symbolizing personal records of time and memory. A rotating Western spiral staircase, a structure unique to Western architecture and absent in Chinese culture, represents cultural displacement and the feeling of being out of place. Rusted metal objects, which evoke decay and the passage of time, contrast with the other elements, inviting contemplation on the effects of time and cultural displacement. A video projection of hairball formation adds a dynamic element, emphasizing the cyclical nature of existence and the eternal recurrence of life’s moments. The installation symbolizes cyclical time and stagnation, creating a dialogue about memory, belonging, and the passage of time. By juxtaposing physical and virtual realities, the piece invites viewers to reflect on the complexities of memory, identity, and belonging in an ever-changing world, encouraging a deeper understanding of the diasporic experience and the philosophical exploration of eternity and reincarnation.")}</p>
          </div>
          {plate("/images/all-this-hairballs.jpg", "Close view of dark hairballs tied along a white string, each with a small dated paper tag.", "Hairballs collected over a year, each marked with a date.")}
          {plate("/images/all-this-spool.jpg", "A wooden spool and string in the corner of a room, reflected in a mirror on the floor, with hairballs trailing away.", "Detail with a wooden spool, string, dated hairballs, and a mirror.")}
          {plate("/images/all-this-rust.jpg", "A rusted metal scoop holding clumps of hair and a small round form, with a curved rusted band extending out of frame.", "Rusted metal.")}
          <h2>Exhibited</h2>
          <ul class="cv-list">
            <li><span class="when">Jun. 2024</span><span><em>RCA2024: School of Arts &amp; Humanities Postgraduate Exhibition</em><span class="where">RCA Battersea, London, UK. June 19–23, 2024.</span></span></li>
            <li><span class="when">Jul. 2024</span><span><em>26462 Suns</em><span class="where">M P Birla Millennium Gallery, London, UK. July 26–28, 2024.</span></span></li>
          </ul>
          {plate("/images/all-this-gallery.jpg", "Installation in a white gallery: a hanging wooden structure, a string of hairballs, a metal ring, a plinth, and a mirror on a wooden floor.", "Installation view, 26462 Suns, M P Birla Millennium Gallery, London, July 26–28, 2024.")}
          {plate("/images/all-this-mirror.jpg", "A wooden spool standing on a mirror, with hairballs hanging in front of it and strong window light.", "Installation view with the spool, mirror, and hairballs. M P Birla Millennium Gallery, London, July 2024.")}
          <h2>Documentation</h2>
          {video("hYgIZ08Gqjg", "All This Has Nothing to Do with Her, installation view", "Installation view on YouTube", short=True)}
          {video("kiCpdQTqKbY", "All This Has Nothing to Do with Her, video piece of the installation", "Video piece of the installation on YouTube")}
        """,
        "waiting": f"""
          {facts([
              ("Medium", e("Performance, 12 hours, Guangzhou, China")),
              ("Details", e("Multi-channel video (colour, sound, 12 hours), and 31 colour-ink paintings on paper")),
              ("Dimensions", e("Dimensions variable")),
          ])}
          {plate("/images/waiting-installation.jpg", "A wide gallery with a long row of small framed drawings, two benches, and two video monitors.", "Installation view of the paintings and multi-channel video.", eager=True)}
          <div class="prose">
            {p("At 7:21 on October 27th, I took the first bus at Guangzhou Railway Station to start my performance art. It ended at Huangcun Station at 19:13. The act lasted nearly 12 hours. I took 11 buses, crossed six districts for a total of 155 km, recorded videos of 91.3 G, and drew 31 sketches of passengers.")}
            {p("This project was inspired by “isolated solitude”. The drama Waiting for Godot enabled me to immerse in creative thinking. Human beings are always in the imaginary hope, unaware of the reality that “waiting for hope will be in vain”. I chose performance art to create a purposeless and hopeless waiting, during which I tried to emphasize the process of waiting as much as possible and eliminate the purpose of waiting.")}
            {p("I depart from Guangzhou Railway Station and start to draw the first passenger after boarding the first bus (the color I use is the same as that of the passenger's dress). I stop sketching when the passenger gets off the bus and start to draw the first passenger getting on the bus at this station on the next page and repeat the behavior. Arriving at the terminal, I get off the bus and get on a bus about to leave. The performance ends when the last bus pulls up. I will take no food or water and not go to the toilet to suppress the motion sickness reaction.")}
          </div>
          {plate("/images/waiting-stills.jpg", "A grid of video stills from inside Guangzhou buses, including passengers and colour-ink sketches drawn during the ride.", "Stills from the 12-hour recording, 27 October 2022, from Guangzhou Railway Station to Huangcun Station.")}
          {plate("/images/waiting-monitors.jpg", "Closer view of the installation: paintings along the wall, a monitor showing the bus interior, and a second screen with a map.", "The paintings with the two video channels.")}
          <figure class="plate">
            <div class="seq">
              {img("/images/waiting-paintings-1.jpg", "A row of small colour-ink drawings of figures, mounted on a textured white wall.")}
              {img("/images/waiting-paintings-2.jpg", "Further colour-ink drawings in blue, pink, and red, hung in a row.")}
              {img("/images/waiting-paintings-3.jpg", "A row of paler colour-ink drawings on the same wall.")}
            </div>
            <figcaption>Colour-ink paintings on paper. Each sketch uses the colour of the passenger’s clothes, from boarding to alighting.</figcaption>
          </figure>
          <h2>Documentation</h2>
          {video("5uPxaMgWPlo", "Waiting, installation view", "Installation view on YouTube")}
        """,
        "eternal-return": f"""
          {facts([
              ("Medium", e("Painting, performance, video and installation")),
          ])}
          {plate("/images/eternal-return-installation.jpg", "A gallery installation: a video screen, a white slatted frame, and a weathered wooden door braced upright.", "Installation view from the series.", eager=True)}
          <div class="prose">
            {p("This project was inspired by the symbol of the “door”. I chose one of the connotations of “door”, the beginning and key of things, to create this work. I took several daily shots, which symbolize every instant in the eternal cycle. I selected five shots and reconstructed them using oil painting techniques to display a slow playback of the flash. It is a paradox that I devote real time to reminiscing virtual moments.")}
            {p("I recorded several shots of \"doors\" by animation and photography and edited them into a short film. In the end, I suspended the five canvases in a row and shot them through with a bow and arrow, echoing the video's ending.")}
            {p("In addition, I made an interactive installation. The three doors represent past, present and future respectively. When the audience enters the installation and is in the present position, past and future are closely linked because of the penetration of present. Past draws on future and future reshapes past. When the audience leaves, the absence of present makes past and future become isolated and meaningless existences.")}
          </div>
          <section class="component">
            <p class="kicker">Oil on canvas, 2022</p>
            <h2>Blowing Bubbles / Rope Skipping / Swirling / Wearing a Ring / Blinking</h2>
            {facts([("Dimensions", e("50 × 40 × 3 cm"))])}
            <figure class="plate">
              <div class="paintings">
                {img("/images/eternal-painting-1.jpg", "Leftmost of five oil paintings, blue and violet swirls, 50 by 40 centimetres, 2022.")}
                {img("/images/eternal-painting-2.jpg", "Second of five oil paintings, vertical blue and white strokes, 2022.")}
                {img("/images/eternal-painting-3.jpg", "Third of five oil paintings, a blue spiral, 2022.")}
                {img("/images/eternal-painting-4.jpg", "Fourth of five oil paintings, dark blue folds of paint, 2022.")}
                {img("/images/eternal-painting-5.jpg", "Fifth of five oil paintings, pale blue and violet forms, 2022.")}
              </div>
              <figcaption>Blowing Bubbles / Rope Skipping / Swirling / Wearing a Ring / Blinking. Oil on canvas, each 50 × 40 × 3 cm, 2022.</figcaption>
            </figure>
          </section>
          <section class="component">
            <p class="kicker">Performance, 2022</p>
            <h2>Archery</h2>
            {facts([
                ("Duration", e("30 seconds")),
                ("Place", e("Guangzhou, China")),
            ])}
            {plate("/images/eternal-archery.jpg", "BurniGRay drawing a bow toward five suspended canvases, with black weights on the white floor.", "Archery, Guangzhou, 2022. The five canvases suspended in a row.")}
            {plate("/images/eternal-archery-detail.jpg", "Details of the performance: the bow aimed at the canvases, and an arrow passed through one canvas.", "The canvases shot through with a bow and arrow.")}
            {video("qQp14s7Rt2w", "Archery, documentation video", "Documentation video on YouTube")}
          </section>
          <section class="component">
            <p class="kicker">Video, 2022</p>
            <h2>Eternal Return</h2>
            {facts([("Details", e("Video (mono and color, sound, 54 seconds)"))])}
            {video("vWbs8zsuiHY", "Eternal Return, animation", "Animation on YouTube")}
          </section>
          <section class="component">
            <p class="kicker">Installation, 2023</p>
            <h2>Three Doors</h2>
            {facts([
                ("Details", e("Mixed media with video (monochrome, sound)")),
                ("Dimensions", e("Dimensions variable")),
            ])}
            {plate("/images/eternal-three-doors.jpg", "Three freestanding door structures: a screen on a black base, a white slatted frame, and an open wooden frame.", "Three Doors, 2023. The doors represent past, present and future.")}
            {plate("/images/eternal-three-doors-stills.jpg", "A strip of black-and-white stills showing people moving among the three door structures.", "Stills from the interactive documentation.")}
            {video("2NVlH_HoH-o", "Three Doors, interactive documentation video", "Interactive documentation video on YouTube")}
          </section>
        """,
        "fictional-time": f"""
          {facts([
              ("Medium", e("Installation")),
              ("Details", e("Five custom candles, video (color, sound), metal stand and four metal trays")),
              ("Dimensions", e("Dimensions variable")),
          ])}
          {plate("/images/fictional-time.jpg", "Candle clocks with Roman numerals hanging in a dark room, flames lit, in front of a blue and yellow projection.", "Fictional Time, 2022.", eager=True)}
          <blockquote>
            <p>{e("With the invention of the clock, Eternity ceased to serve as the measure and focus of human events.")}</p>
            <footer>— <cite>Amusing Ourselves to Death</cite> by Neil Postman</footer>
          </blockquote>
          <div class="prose">
            {p("The quote above provoked my thinking about the relation between time and reason for being. Time is a fictional concept, but ironically, people are trapped by such a fictitious concept, and the reality of life is suppressed. However, everyone can have their own choices, opening to more possibilities if not constrained by the social time clock, and each life will find a unique meaning.")}
            {p("I hope my project will make people aware that the meaning of time is separate from the meaning of life. Time is only an abstract notion, but the experience of life is real.")}
            {p("The installation consists of two parts. The first part is a clock made of candles being lit, and the irregularly shaped piles of wax that drip down symbolizes the infinite possibilities of life when people are free from time. In the second part, I will read an excerpt of The Three-Body Problem, a sci-fi novel by Chinese author Cixin Liu, along with the sound of a clock ticking. The two sounds are synthesized and electronically visualized as the projection background of the candle installation.")}
          </div>
          {plate("/images/fictional-time-wide.jpg", "Five candle clocks suspended across a dark wall, some burning, in front of a projection of blue, green, and yellow forms.", "Installation view. Five custom candles, video, metal stand and four metal trays.")}
          <h2>Documentation</h2>
          {video("d1FCQ8_MpV0", "Fictional Time, installation view", "Installation view on YouTube")}
        """,
    }
    for index, work in enumerate(WORKS):
        body = f"""
          <p class="kicker"><a href="/works/">Works</a></p>
          <h1>{e(work["title"])}</h1>
          <p class="year-line">{e(work.get("lead", work["year"]))}</p>
          {pages[work["slug"]]}
          {pager(index)}
        """
        shell(
            f'/works/{work["slug"]}/',
            f'{work["title"]} — BurniGRay',
            work["description"],
            body,
            current="works",
        )


def cv():
    exhibitions = [
        ("Aug. 2026", "Nearby Art Prescription", "Alittle, Chengdu, China"),
        ("May 2026", "Dialogues Between", "Shang Gallery, Hangzhou, China"),
        ("Sept. 2025", "The Aesthetica Art Prize 2025", "York Art Gallery, York, UK"),
        ("Jul. 2024", "26462 Suns", "M P Birla Millennium Gallery, London, UK"),
        ("Jul. 2024", "Completion in Motion: the Showcase", "Safehouse 2, London, UK"),
        ("Jun. 2024", "RCA2024: School of Arts & Humanities Postgraduate Exhibition", "RCA Battersea, London, UK"),
        ("Mar. 2024", "Welcome to the UK", "Ugly Duck, London, UK"),
        ("May 2023", "Guangdong University of Technology School of Art and Design 2023 BA Degree Show", "GDUT Dongfeng Road, Guangzhou, China"),
    ]
    awards = [
        ("2025", [
            "Longlisted for the Aesthetica Art Prize 2025",
        ]),
        ("2024", [
            "Selected for the Graduate360° 2024 Annual Graduation Design Award and featured in the “Graduate360° 2024 Annual Graduation Design Yearbook.”",
            "Two Excellence Awards at the 24th Platinum Originality International University Students Graphic Design Competition",
            "Artwork <em>Word Bondage</em> was selected for 2024 The Musée du Louvre Contemporary Art Exhibition - Rotor",
        ]),
        ("2022", [
            "Shortlisted for Hiii Illustration 2023 Competition",
            "Merit Award at the Golden Block International Design Award",
            "Merit Award at the [Art on Climate] International Illustration Competition",
            "Gold and Silver Award (Category: Visual Communication), Silver Award (Category: Industrial Product) at the Star of the Silk Road International Art Competition",
            "Award of Excellence (Category: Artworks) at the 2022 Interactive Art Awards",
            "1st Prize at the 10th National College Digital Art &amp; Design Awards",
        ]),
        ("2021", [
            "Shortlisted for Hiii Illustration 2021 Competition",
            "3rd Prize at the 7th Emerging Designer Competition · Huacan Award",
            "1st Prize at the 15th China Creative Challenges Contest",
            "2nd Prize at the 9th National College Digital Art &amp; Design Awards",
        ]),
    ]
    exhibition_html = []
    for when, title, where in exhibitions:
        exhibition_html.append(
            f'<li><span class="when">{e(when)}</span><span><em>{e(title)}</em>'
            f'<span class="where">{e(where)}</span></span></li>'
        )
    award_html = []
    for year, items in awards:
        lis = "".join(f"<li>{item if '<em>' in item or '&amp;' in item else e(item)}</li>" for item in items)
        award_html.append(f'<section class="award-group"><h3>{e(year)}</h3><ul class="award-list">{lis}</ul></section>')
    body = f"""
      <h1>CV</h1>
      <p class="cv-lead">BurniGRay (Jingru Ao / Ao Jingru). Practice-based PhD researcher in Fine Art at the Glasgow School of Art, first year. The doctorate started in 2026.</p>
      <section class="block" aria-labelledby="education-heading">
        <h2 id="education-heading">Education</h2>
        <ul class="cv-list">
          <li><span class="when">2026–</span><span>PhD Fine Art<span class="where">Glasgow School of Art, Glasgow, UK. In progress, first year. 2026 is the year the doctorate started.</span></span></li>
          <li><span class="when">2023–2024</span><span>MFA Arts and Humanities<span class="where">Royal College of Art, London, UK</span></span></li>
          <li><span class="when">2019–2023</span><span>BFA Digital Media Art<span class="where">Guangdong University of Technology, Guangzhou, China</span></span></li>
        </ul>
      </section>
      <section class="block" aria-labelledby="exhibitions-heading">
        <h2 id="exhibitions-heading">Group exhibitions</h2>
        <ul class="cv-list">{''.join(exhibition_html)}</ul>
      </section>
      <section class="block" aria-labelledby="awards-heading">
        <h2 id="awards-heading">Selected awards</h2>
        {''.join(award_html)}
      </section>
      <section class="block" aria-labelledby="cv-contact-heading">
        <h2 id="cv-contact-heading">Contact</h2>
        <ul class="contact">
          <li><a href="mailto:burnigray@gmail.com">burnigray@gmail.com</a></li>
          <li><a href="https://www.instagram.com/burnigray/">Instagram @burnigray</a></li>
          <li>burnigray.com</li>
        </ul>
      </section>
    """
    shell(
        "/cv/",
        "CV — BurniGRay",
        "Education, group exhibitions, and selected awards. BurniGRay (Jingru Ao), PhD researcher in Fine Art at the Glasgow School of Art.",
        body,
        current="cv",
    )


def not_found():
    body = f"""
      <h1>Page not found</h1>
      <div class="prose block">
        {p("This address is not on the site.")}
        <p><a href="/">About</a> · <a href="/works/">Works</a> · <a href="/cv/">CV</a></p>
      </div>
    """
    # shell() writes index.html inside the path. 404.html must sit at the root.
    text = shell("/404-tmp/", "Page not found — BurniGRay", "This address is not on the site.", body)
    page = text.read_text(encoding="utf-8").replace(f"{SITE}/404-tmp/", f"{SITE}/404.html")
    (ROOT / "404.html").write_text(page, encoding="utf-8")
    text.unlink()
    text.parent.rmdir()


def sitemap():
    paths = ["/"] + [f"/works/{work['slug']}/" for work in WORKS] + ["/works/", "/cv/"]
    urls = "\n".join(
        f"  <url><loc>{SITE}{path}</loc></url>" for path in paths
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://burnigray.github.io/sitemap.xml\n",
        encoding="utf-8",
    )


def check():
    html_files = [ROOT / "index.html", ROOT / "404.html", ROOT / "works" / "index.html", ROOT / "cv" / "index.html"]
    html_files += [ROOT / "works" / work["slug"] / "index.html" for work in WORKS]
    missing = []
    for path in html_files:
        text = path.read_text(encoding="utf-8")
        if "2026 - Expected" in text or "Expected" in text:
            missing.append(f"unexpected Expected in {path}")
        if 'lang="en"' not in text:
            missing.append(f"missing lang {path}")
        for token in ('src="', 'href="'):
            start = 0
            while True:
                found = text.find(token, start)
                if found < 0:
                    break
                end = text.find('"', found + len(token))
                url = text[found + len(token):end]
                start = end + 1
                if not url.startswith("/") or url.startswith("//"):
                    continue
                if url.startswith("/#"):
                    continue
                relative = url.split("#", 1)[0]
                target = ROOT / relative.lstrip("/")
                if relative.endswith("/"):
                    target = target / "index.html"
                if not target.exists():
                    missing.append(f"{path.name} -> {url}")
    if missing:
        raise SystemExit("\n".join(missing))
    print(f"checked {len(html_files)} pages")


def main():
    home()
    works_index()
    work_pages()
    cv()
    not_found()
    sitemap()
    check()


if __name__ == "__main__":
    main()
