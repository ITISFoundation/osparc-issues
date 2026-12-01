# Release notes

Release notes per product, one file per version: `osparc/`, `s4l/`, `tip/`.
`s4l/web/` follows Sim4Life Web's own versions.

They are read by the users of the product, so a finished file:

- states what the platform does now, in language a user acts on
- names no developer and no internal component
- links a pull request only where a point is a one-line fix — a sentence that
  explains itself carries no link, because users read these and do not click through
- keeps the complete list of merged pull requests collapsed at the bottom, so
  simplifying the highlights hides nothing

## Starting a draft

```bash
make release-drafts version=X.Y.X
```

The draft holds the raw list of merged pull requests; rewriting it into the form above
is the work.
