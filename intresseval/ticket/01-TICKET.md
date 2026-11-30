# Ticket: Service selection in the contact form (homepage + /kontakt/)

Paste the fields below into the CRM's "Föreslå förbättring" form. Assign to: Chris.

---

## Title
Contact form: service selection on homepage + /kontakt/ and routing to the right pipeline

## Description
The customer should choose what they need help with in the contact form: Elservice, Laddbox, Elcentral, Batterilagring (one or several). The choice decides which pipeline the lead lands in.

1. WHERE: Only the form on the homepage (page-id 15417) and https://ampy.se/kontakt/ (page-id 17138). The form on all service, product and pSEO pages must NOT change. Those are correct as they are, and we already have tracking there on where customers come from. NOTE: all of those pages currently use the same form element (brxe-imeimm). Duplicate the section for homepage + /kontakt/ instead of editing the shared one.

2. DESIGN: Locked and ready in the repo Ampy-main-form (github.com/julius447/Ampy-main-form), folder intresseval/. Locked design: intresseval/c/. Production code: intresseval/implementation/ (intresseval.css + intresseval.js, loaded via FluentSnippets on those two pages only). The field in Bricks is a regular checkbox field; the script turns it into the dropdown. Step by step: intresseval/ticket/02-IMPLEMENTATION.md.

3. CRM MAPPING: The choice is sent with the lead and decides the pipeline:
- Elservice → Service pipeline. As today.
- Laddbox → Laddbox pipeline. Existing automation as today. NO automatic quote.
- Elcentral → Elcentral pipeline. Existing automation + the quote is sent AUTOMATICALLY.
- Batterilagring → Battery pipeline. As today.
- Several services selected → Service pipeline (as today, no automatic quote).
Details and open questions: intresseval/ticket/03-CRM-MAPPING.md.

Attached: Ticket documentation.zip (all of the above + screenshots).

## Dream scenario
A customer ticks "Elcentral" on /kontakt/ and has a quote in their inbox within minutes, without anyone on the team touching it. Ticking "Laddbox" sends the lead straight into the Laddbox pipeline and sales take it from there. Several services go to the Service pipeline for a person to handle. The forms on the service and pSEO pages, and the tracking there, stay exactly as today.

## Priority
Normal (Julius decides)

## No notification
Off (the team should be pinged)

## Attachments
Ticket documentation.zip
