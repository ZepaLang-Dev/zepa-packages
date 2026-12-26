# markdown

Markdown builders, extraction, and a safe HTML renderer.
Official package, version 0.1.0, MIT, no permissions: text in,
text out — callers read/write files themselves, so no filesystem
grant is needed.

Builder inputs are **plain text** and are escaped, so user content
cannot inject markup. `markdown_to_html` escapes raw HTML in the
source and only links `http`/`https`/`mailto`/relative URLs;
`javascript:`, `data:` and other schemes render as plain text.

```zepa
import "markdown"

let doc = markdown_document([
    markdown_heading(1, "Release notes"),
    markdown_list(["fast", "safe *by default*"]),
    markdown_link("Zepa", "https://example.com"),
])
say doc
say markdown_to_html(doc)
say markdown_headings(doc)[0]["text"]
```

Exports (`markdown_` prefix):

- Escape: `markdown_escape`, `markdown_escape_html`
- Build: `markdown_heading` (1–6), `markdown_link`,
  `markdown_image` (unsafe URL schemes raise), `markdown_bold`,
  `markdown_italic`, `markdown_code`, `markdown_code_block`
  (fence grows past backticks in the code), `markdown_list`,
  `markdown_ordered_list`, `markdown_checklist`
  (`{"text": ..., "done": true}` items), `markdown_quote`,
  `markdown_hr`, `markdown_table`, `markdown_document`
- Read: `markdown_headings` (ATX, fenced code skipped),
  `markdown_links` (links + images, code skipped)
- Render: `markdown_to_html` — documented subset only: ATX
  headings, paragraphs, lists (incl. checklists), blockquotes,
  fenced code, rules; inline code/bold/italic/strikethrough/
  links/images. Tables, setext headings, reference links and
  nested lists are not rendered in v1.
