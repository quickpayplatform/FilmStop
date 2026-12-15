"""Render Film Stop's focused service pages."""
import json
import runpy
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
helpers = runpy.run_path(str(ROOT / "scripts/build-blog.py"))
page, cta = helpers["page"], helpers["cta"]
ORIGIN = "https://filmstopcreate.com"

SERVICES = [
    {
        "path": "/corporate-video-production-baltimore/",
        "title": "Corporate Video Production in Baltimore",
        "description": "Plan a corporate video with Film Stop in Baltimore and Washington, DC. Explore interviews, brand films, production planning and deliverables.",
        "image": "/assets/blog/corporate-video-production-process-interview.jpg",
        "alt": "Corporate interview production setup",
        "intro": "A corporate film should make it easy for your audience to understand your business. We help shape interviews, workplace footage and a clear message into a film built for your audience.",
        "sections": [
            ("Start with the audience", "Tell us who needs to see the film, where they will watch it and what they should do next. A recruiting film needs a different approach from a customer story or a product launch."),
            ("Plan the shoot", "We map the message, interview questions, locations and shot list before filming. Confirm who can approve the script, when staff are available and whether your location has access or filming restrictions."),
            ("Make room for the edit", "Agree on the main runtime, review rounds, captions and any shorter versions before production. We can discuss a review schedule that accounts for stakeholder feedback and your launch date."),
            ("What affects the cost?", "Locations, shoot days, crew size, travel, animation and the number of final versions all affect the estimate. Share your intended uses and deadline so we can scope the work together."),
        ],
        "related": [("Corporate video production, from brief to final cut", "/blog/corporate-video-production-process/"), ("Corporate video deliverables", "/blog/corporate-video-deliverables/"), ("View our portfolio", "/portfolio")],
    },
    {
        "path": "/baltimore-event-videography/",
        "title": "Baltimore Event Videography",
        "description": "Plan conference, corporate and special event video coverage with Film Stop in Baltimore and DC. Explore coverage, interviews and highlight edits.",
        "image": "/assets/thumbnails/business/ausa.jpg",
        "alt": "Convention center setting from a Film Stop event project",
        "intro": "Capture the moments people will want to revisit. Film Stop plans event video coverage around your schedule, audience and the way you intend to use the footage.",
        "sections": [
            ("Choose the coverage you need", "A conference recap may need keynote moments, audience reactions and short attendee interviews. If you need full session recordings, flag that early so the coverage and audio plan can account for them."),
            ("Share the run of show", "Send the agenda, venue details, speaker list and key contacts. We can identify simultaneous sessions, access needs and moments that require a dedicated camera."),
            ("Get clean sound", "For speeches and interviews, confirm microphone access and coordinate with the venue's audio team. A separate quiet interview spot can help when the event floor is busy."),
            ("Plan the handoff", "Decide whether you need a highlight film, full talks, social clips or a combination. Agree on review contacts, delivery formats and deadlines before the event."),
        ],
        "related": [("How to hire an event videographer", "/blog/hire-event-videographer/"), ("Event videographer deliverables", "/blog/event-videographer-deliverables/"), ("View our portfolio", "/portfolio")],
    },
]

for service in SERVICES:
    path = service["path"]
    title = service["title"]
    description = service["description"]
    schema = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": title, "description": description, "url": ORIGIN + path,
        "provider": {"@type": "Organization", "name": "Film Stop", "url": ORIGIN + "/"},
        "areaServed": [{"@type": "City", "name": "Baltimore"}, {"@type": "City", "name": "Washington, DC"}],
    }).replace("</", "<\\/")
    sections = "\n".join(f"<h2>{escape(heading)}</h2><p>{escape(body)}</p>" for heading, body in service["sections"])
    links = " · ".join(f'<a href="{url}">{escape(label)}</a>' for label, url in service["related"])
    body = f"""<header class="blog-intro"><p class="blog-kicker">Film Stop Services</p>
<h1>{escape(title)}</h1><p>{escape(service["intro"])}</p>
<div class="blog-actions"><a class="blog-button" href="/form">Discuss your project</a><a class="blog-link" href="/portfolio">View portfolio →</a></div></header>
<img class="blog-cover" src="{service["image"]}" alt="{escape(service["alt"])}">
<section class="blog-reading">{sections}<h2>Related resources</h2><p>{links}</p></section>
{cta("Plan your shoot", "Share your goals, location and timeline so we can discuss the right coverage.")}"""
    output = ROOT / path.strip("/")
    output.mkdir(exist_ok=True)
    (output / "index.html").write_text(page(title, description, path, body, service["image"], service["alt"], f'<script type="application/ld+json">{schema}</script>'), encoding="utf-8")
