# ResumeWebsite

Jackson North's portfolio site: Home, Projects, Website redesigns, About & résumé, Contact.
Plain HTML and CSS, put together by a small Python script so the nav, footer and
unfinished details live in one place.

## Build and view

```sh
pip install -r requirements.txt
python build.py        # needs Python 3.11 or newer
python -m http.server -d dist
```

Then open http://localhost:8000. `dist/` is the finished site and works on any static host.

## Fill in the gaps

Prices, contact details, links, images and a few lines of text are set in `site.toml`.
`python build.py` lists every blank one. A blank email, résumé or Botryzen quote is left off the
site; anything else blank shows as a marked `[placeholder]`.
Run `python build.py --strict` before going live: it fails while anything is missing.

Page wording is in `templates/`, styles are in `static/style.css`.

## Deploy on AWS Amplify

`amplify.yml` holds the build settings, so connecting this repository in Amplify Hosting is
enough: it runs `build.py` and publishes `dist/`. The site is fully static and needs no backend.

This repository is public, so keep private details out of it. Everything in `site.toml` is
meant to be shown on the site.

## Contact form

Set `form.endpoint` in `site.toml` to the address of a form service that accepts a
cross-site form POST and answers with JSON. The thank-you message shows only when that
service confirms the message. While the setting is blank, the form says nothing was sent.
