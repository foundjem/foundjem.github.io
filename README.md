# TrustainAI (TS-AI) – Research Portfolio

**Trustworthy and Sustainable AI for Software Ecosystems**

Hugo-based academic site for the TrustainAI research agenda.

## Mission

Measuring and advancing **trustworthiness** and **sustainability** in AI-driven software ecosystems:

- Trustworthiness — robustness, safety, transparency, fairness, accountability  
- Sustainability — energy/carbon efficiency and long-term maintainability  
- Software ecosystems — assurance of AI components as they evolve inside interdependent systems  

## Run locally

```bash
# Requires Hugo (extended recommended)
hugo server -D
# → http://localhost:1313/
```

## Build

```bash
hugo --minify
# Output in public/
```

## Customize

| File | Purpose |
|------|---------|
| `hugo.toml` | Site title, author, menu, contact links |
| `data/projects.yml` | Research projects |
| `data/publications.yml` | Papers + BibTeX / code / video links |
| `data/timeline.yml` | Research timeline |
| `data/talks.yml` | Talks & seminars |
| `content/*.md` | About, Teaching, Contact pages |
| `static/img/logo.png` | TrustainAI logo |
| `static/bib/` | BibTeX files |

## Pages

- **Home** – Mission, research pillars, call to collaborate  
- **About** – Lab identity and themes  
- **Research** – Projects + timeline  
- **Publications** – Papers with resource buttons  
- **Talks** – Presentations  
- **Teaching** – Courses & mentoring  
- **Contact** – Collaboration channels  

## Deploy (GitHub Pages)

1. Set `baseURL` in `hugo.toml` to your Pages URL  
2. Build with `hugo --minify`  
3. Publish the `public/` folder (or use a GitHub Action such as `peaceiris/actions-hugo`)  
