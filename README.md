# Portfolio

A static personal portfolio website.

## Local preview

Clone the repository and run the following from its root:

```sh
python -m http.server 8000
```

Open http://localhost:8000 in your browser.

## Project structure

- `index.html`: home page
- `projects.html`: project showcase
- `resume.html`: resume page
- `contact.html`: contact page
- `404.html`: error page
- `css/`: stylesheets
- `js/`: scripts
- `assets/`: static assets

## Before publishing changes

- Check navigation links and browser console errors.
- Preview pages on narrow and wide screens.
- Check keyboard navigation and image alternative text.
- Avoid committing credentials or private contact information.

## Development checks

Run `python -m unittest discover -s tests -v` from the repository root. See [maintenance tools](docs/maintenance-tools.md) and [accessibility audits](docs/accessibility-tools.md) for read-only diagnostics.
