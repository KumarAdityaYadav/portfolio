# Missing-page recovery checks

The portfolio includes a custom `404.html` page. When deploying, verify that the hosting provider serves it for unknown URLs.

- Open a nonexistent top-level page and confirm the error message appears.
- Repeat with a nested nonexistent URL; relative stylesheet and home links may resolve differently.
- Follow the return link and confirm it reaches the portfolio homepage.
- Confirm the server returns HTTP 404 rather than HTTP 200 for missing pages.
- Repeat on the deployed site, since Python's local static server does not automatically use the custom error page.
