# CRM-mappning: intresseval → pipeline

Gäller bara leads från **startsidan och /kontakt/**. Leads från tjänste-, produkt- och pSEO-sidorna routas **som i dag**.

## Regler

| Kunden kryssar i | Pipeline | Automation för nya leads | Automatisk offert |
|---|---|---|---|
| Elservice | Service | Som i dag | Nej (som i dag) |
| Laddbox | Laddbox | Som i dag (välkomstsms + mejl, larm om offerten inte skickats inom 4 h) | **Nej** |
| Elcentral | Elcentral | Som i dag | **Ja, skickas automatiskt** |
| Batterilagring | Batteri | Som i dag | Nej (som i dag) |

Fältet kommer som en lista: `intresse: ["Laddbox", "Elcentral"]`. Texterna är exakt `Elservice`, `Laddbox`, `Elcentral`, `Batterilagring`.

## Öppna frågor (Julius beslutar)

**J1. Kunden väljer flera tjänster. Vad händer?**
Förslag: ett ärende per vald tjänst, i respektive pipeline, på samma kontakt. Då körs varje pipelines automation som den är byggd och ingen förfrågan tappas. Exempel: Laddbox + Elcentral ger ett laddboxärende (ingen auto-offert) och ett elcentralärende (auto-offert).
Alternativ: ett ärende i en huvudpipeline enligt en fast ordning, och övriga val som anteckning.

**J2. Vilken offert går ut automatiskt på Elcentral?**
`[GAP]` Vilken offertmall och vilket pris används, och går den på sms, mejl eller båda? Behövs innan automationen slås på.

**J3. Tom eller okänd lista.**
Fältet är obligatoriskt i formuläret, men om `intresse` ändå saknas (t.ex. gammal cache): routa som i dag.

## Att känna till

- Hur CRM:et väljer pipeline för webbleads i dag syns inte från sajten. `[GAP]` för den som bygger mappningen.
- Laddboxautomationen (beslut 2026-10-22): nya laddboxleads hoppar över Inkorgen och landar i Offert. Ingen ändring i den.
