# Manual test plan

- Verify navigation and project links.
- Switch themes and reload.
- Test at mobile and desktop widths.
- Check keyboard focus and reduced motion.

Browser tests have not yet been executed.


## Automated integrity tests

Run `python -m unittest discover -s tests -v` from the repository root. The site checks workflow runs this command on pushes and pull requests. Review its result before merging. These checks do not replace browser testing.
