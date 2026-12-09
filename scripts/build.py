"""Generate the portfolio and experience pages using Python's standard library."""
import json
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def text(value):
    return escape(str(value), quote=True)


def link(item, class_name="text-link"):
    label = text(item["label"])
    url = item.get("url")
    if not url:
        return f'<span class="link-placeholder">{label} <span>— not yet available</span></span>'
    if urlsplit(url).scheme not in ("https", "http", "mailto", ""):
        raise ValueError(f"Unsupported link URL: {url}")
    return f'<a class="{class_name}" href="{text(url)}">{label}</a>'


def links(items):
    return '<div class="link-row">' + "".join(link(item) for item in items) + "</div>"


def organization(job):
    if job.get("organizationUrl"):
        return link({"label": job["organization"], "url": job["organizationUrl"]}, "organization-link")
    return text(job["organization"])


def render_image(item, eager=False):
    if not (ROOT / item["src"]).is_file():
        raise FileNotFoundError(f'Missing image: {item["src"]}')
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{text(item["src"])}" alt="{text(item["alt"])}" '
            f'width="{int(item["width"])}" height="{int(item["height"])}" {loading} decoding="async">')


def build_experience(data, job):
    detail = job["detail"]
    intro_html = text(detail["intro"])
    if detail.get("introLinkText") and job.get("organizationUrl"):
        inline_link = link({"label": detail["introLinkText"], "url": job["organizationUrl"]}, "inline-link")
        intro_html = intro_html.replace(text(detail["introLinkText"]), f"<strong>{inline_link}</strong>", 1)
    sections = "".join(f'<section><h3>{text(section["title"])}</h3><p>{text(section["body"])}</p></section>'
                       for section in detail["sections"])
    figures = ""
    if detail["figures"]:
        cards = []
        for figure in detail["figures"]:
            caption = f'<p>{text(figure["caption"])}</p>' if figure.get("caption") else ""
            cards.append(f'''<figure class="research-figure">
              <a class="figure-image" href="{text(figure["src"])}" aria-label="View full-size figure: {text(figure["title"])}">{render_image(figure)}</a>
              <figcaption><h3>{text(figure["title"])}</h3>{caption}<a class="text-link" href="{text(figure["src"])}">View full-size image<span class="sr-only">: {text(figure["title"])}</span></a></figcaption>
            </figure>''')
        gallery_class = "figure-comparison" if detail.get("figuresLayout") == "comparison" else "figure-gallery"
        note = f'<p class="figure-note" role="note"><strong>Note:</strong> {text(detail["figuresNote"])}</p>' if detail.get("figuresNote") else ""
        figures = f'''<section class="project-figures" aria-labelledby="figures-title"><div class="figure-heading"><h2 id="figures-title">{text(detail["figuresTitle"])}</h2><p>{text(detail["figuresIntro"])}</p>{note}</div><div class="{gallery_class}">{"".join(cards)}</div></section>'''
    publication = ""
    if detail.get("publication"):
        paper = data["paper"]
        publication = f'''<aside class="detail-publication featured-paper" aria-labelledby="publication-title"><p class="eyebrow">Related publication</p><p class="paper-status">{text(paper["status"])}</p><h2 id="publication-title">{text(paper["title"])}</h2><p class="paper-authors">{text(paper["authors"])}</p><p class="contribution">{text(paper["contribution"])}</p>{links(paper["links"])}</aside>'''
    values = {
        "name": text(data["name"]), "cv": text(data["cv"]), "email": text(data["email"]),
        "title": text(detail["title"]), "intro": text(detail["intro"]),
        "intro_html": intro_html,
        "role": text(job["role"]), "type": text(job["type"]),
        "date": text(job["date"]), "location": text(job["location"]),
        "organization": organization(job), "sections": sections, "figures": figures,
        "publication": publication, "links": links(detail["links"]) if detail["links"] else "",
    }
    template = Template((ROOT / "src" / "experience.html").read_text(encoding="utf-8"))
    (ROOT / detail["page"]).write_text(template.substitute(values), encoding="utf-8")


def build():
    data = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
    paper = data["paper"]
    cv = data["cv"]
    if not (ROOT / cv).is_file():
        raise FileNotFoundError(f"Add the CV PDF at {ROOT / cv} before building.")

    projects = []
    for project in data["projects"]:
        recognition = (f'<p class="recognition">{text(project["recognition"])}</p>'
                       if project.get("recognition") else "")
        projects.append(f'''<article class="project-card">
          <div class="project-meta"><p class="eyebrow">{text(project["category"])}</p><span>{text(project["date"])}</span></div>
          <h3>{text(project["title"])}</h3>
          <p class="project-description">{text(project["summary"])}</p>
          {recognition}
          <ul class="tags">{"".join(f"<li>{text(tag)}</li>" for tag in project["tags"])}</ul>
          {links(project["links"])}
        </article>''')

    experience = []
    for job in data["experience"]:
        detail = job["detail"]
        learn_more = (f'<a class="text-link" href="{text(detail["page"])}">Learn more'
                      f'<span class="sr-only"> about {text(job["organization"])}</span></a>')
        job_links = '<div class="link-row">' + learn_more + "".join(link(item) for item in job.get("links", [])) + '</div>'
        experience.append(f'''<article class="experience-item">
          <div class="experience-meta"><span class="eyebrow">{text(job["type"])}</span><p>{text(job["date"])}</p><span>{text(job["location"])}</span></div>
          <div><h3>{text(job["role"])}</h3><p class="organization">{organization(job)}</p><p class="body-copy">{text(job["summary"])}</p>{job_links}</div>
        </article>''')
        build_experience(data, job)

    education = []
    for school in data["education"]:
        education.append(f'''<article class="education-card">
          <div class="project-meta"><span class="eyebrow">{text(school["date"])}</span><span>{text(school["location"])}</span></div>
          <h3>{text(school["degree"])}</h3><p class="organization">{text(school["institution"])}</p>
          <ul class="education-details">{"".join(f"<li>{text(detail)}</li>" for detail in school["details"])}</ul>
        </article>''')

    values = {
        "name": text(data["name"]), "role": text(data["role"]),
        "institution": text(data["institution"]), "intro": text(data["intro"]),
        "email": text(data["email"]), "academic_email": text(data["academicEmail"]),
        "cv": text(cv), "profiles": "".join(link(profile) for profile in data["profiles"]),
        "portrait": render_image(data["portrait"], eager=True),
        "paper_title": text(paper["title"]), "paper_authors": text(paper["authors"]),
        "paper_contribution": text(paper["contribution"]), "paper_status": text(paper["status"]),
        "paper_summary": text(paper["summary"]), "paper_links": links(paper["links"]),
        "projects": "\n".join(projects), "experience": "\n".join(experience),
        "education": "\n".join(education),
    }
    html = Template((ROOT / "src" / "template.html").read_text(encoding="utf-8")).substitute(values)
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("Built index.html and 4 experience pages. Preview: python -m http.server 8000 --bind 127.0.0.1")


if __name__ == "__main__":
    build()
