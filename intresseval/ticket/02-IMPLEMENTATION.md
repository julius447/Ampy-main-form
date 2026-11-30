# Implementation: service selection in the contact form

For: Chris · Design locked 2026-11-30 · Repo: julius447/Ampy-main-form → `intresseval/`

| What | Where |
|---|---|
| Locked design (clickable) | https://julius447.github.io/Ampy-main-form/intresseval/c/ |
| Production code on a real Bricks checkbox field (clickable) | https://julius447.github.io/Ampy-main-form/intresseval/implementation/preview/ |
| CSS | `intresseval/implementation/intresseval.css` |
| JS | `intresseval/implementation/intresseval.js` |
| Current form (1:1 copy of live) | https://julius447.github.io/Ampy-main-form/intresseval/clone/ |

## 1. Scope: two pages only

- **Yes:** homepage (page-id **15417**) and `/kontakt/` (page-id **17138**).
- **No:** all service, product and pSEO pages. Their form must stay exactly as today (the tracking there depends on it).

**Important:** today the form is the same element everywhere. The homepage, /kontakt/, /elservice/elcentral/, /laddbox/ and /batterilagring/ all have `brxe-imeimm` inside the `#mainform` section (checked 2026-11-30). Editing the shared form changes every page. Do this instead:

1. Duplicate the `#mainform` section/template, e.g. "Main form – service selection".
2. Use the copy on the homepage and /kontakt/. All other pages keep the original.
3. Afterwards, check that a service page (e.g. /laddbox/) did not get the field.

## 2. The field in Bricks

Add one field to the copied form, **above Meddelande**:

| Setting | Value |
|---|---|
| Type | Checkbox |
| Label | `Vad vill du ha hjälp med?` |
| Options (in this order, exact spelling) | `Elservice` · `Laddbox` · `Elcentral` · `Batterilagring` |
| Required | Yes (the script removes the browser's "every box must be ticked" behaviour and requires at least one choice instead) |
| Width | 100% |

The script finds the field on its own (the checkbox field whose options are the four services). No class or ID needed.

## 3. FluentSnippets

Two snippets, **condition: page-id 15417 and 17138 only**:

- `intresseval.css` → CSS snippet, in head.
- `intresseval.js` → JS snippet, in footer.

The CSS also contains the mobile change: on mobile (≤768px) the three steps ("Skicka in dina uppgifter" …) sit **below** the form instead of above it. CSS only, nothing moves in Bricks.

## 4. What gets submitted

Bricks submits the checkboxes as usual: a list of the selected labels, e.g. `["Laddbox", "Elcentral"]`. Add the field to the form action (webhook/CRM) under a clear key, suggested: `intresse`. The CRM mapping is described in `03-CRM-MAPPING.md`.

## 5. Test checklist before going live

- [ ] Homepage and /kontakt/ show the field. /laddbox/, /elservice/elcentral/, /batterilagring/ and one pSEO page do **not**.
- [ ] Desktop: the field matches the locked design (c/). The list opens, tags show in the field, × removes, "Välj alla" works.
- [ ] Mobile (390px): the field is as wide as the address field. The three steps sit below the form. No horizontal scroll.
- [ ] Submit with nothing selected: the form is stopped, "Välj minst en tjänst." shows and the list opens.
  (The script stops submit in the capture phase, before Bricks. Test that this works with Bricks' form script on the real site.)
- [ ] Submit with one choice and with several: the CRM receives `intresse` with the right values.
- [ ] Tracking unchanged: the lead event fires **once** per submission (compare with today).
- [ ] Delete the test leads afterwards.

## 6. Accessibility (already built)

Real checkboxes (Bricks' own), the toggle has `aria-expanded`, Esc closes and returns focus, clicking outside closes, × has "Ta bort [service]" as its label, the error is announced (`role="alert"`).
