# markdown

Markdown builder, extraction နှင့် safe HTML renderer။
Official package, version 0.1.0, MIT, permission မလိုပါ:
စာသားဝင်၊ စာသားထွက် — file ကို caller ကိုယ်တိုင် ဖတ်/ရေးရသဖြင့်
filesystem grant မလိုပါ။

Builder input များသည် **plain text** ဖြစ်ပြီး escape လုပ်ပေးသဖြင့်
user content က markup ထိုးထည့်လို့ မရပါ။ `markdown_to_html` က
source ထဲက raw HTML ကို escape လုပ်ပြီး `http`/`https`/`mailto`/
relative URL များကိုသာ link လုပ်သည်; `javascript:`, `data:`
စသည့် scheme များသည် plain text အဖြစ်သာ ထွက်သည်။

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

Export များ (`markdown_` prefix):

- Escape: `markdown_escape`, `markdown_escape_html`
- Build: `markdown_heading` (1–6), `markdown_link`,
  `markdown_image` (unsafe URL scheme ဆိုလျှင် raise),
  `markdown_bold`, `markdown_italic`, `markdown_code`,
  `markdown_code_block` (code ထဲက backtick ထက် fence ရှည်သည်),
  `markdown_list`, `markdown_ordered_list`, `markdown_checklist`
  (`{"text": ..., "done": true}` item များ), `markdown_quote`,
  `markdown_hr`, `markdown_table`, `markdown_document`
- Read: `markdown_headings` (ATX, fenced code ကျော်သည်),
  `markdown_links` (link + image, code ကျော်သည်)
- Render: `markdown_to_html` — သတ်မှတ်ထားသော subset သာ:
  ATX heading, paragraph, list (checklist အပါအဝင်), blockquote,
  fenced code, rule; inline code/bold/italic/strikethrough/
  link/image။ Table, setext heading, reference link, nested list
  တို့ကို v1 တွင် render မလုပ်သေးပါ။
