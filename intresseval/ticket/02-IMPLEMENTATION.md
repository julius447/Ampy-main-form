# Implementation: intresseval i kontaktformuläret

Till: Chris · Låst design 2026-11-30 · Repo: julius447/Ampy-main-form → `intresseval/`

| Vad | Var |
|---|---|
| Låst design (klickbar) | https://julius447.github.io/Ampy-main-form/intresseval/c/ |
| Färdig kod mot riktigt Bricks-fält (klickbar) | https://julius447.github.io/Ampy-main-form/intresseval/implementation/forhandsvisning/ |
| CSS | `intresseval/implementation/intresseval.css` |
| JS | `intresseval/implementation/intresseval.js` |
| Nuvarande formulär (1:1-kopia av live) | https://julius447.github.io/Ampy-main-form/intresseval/clone/ |

## 1. Omfattning: bara två sidor

- **Ja:** startsidan (page-id **15417**) och `/kontakt/` (page-id **17138**).
- **Nej:** alla tjänste-, produkt- och pSEO-sidor. Deras formulär ska vara exakt som i dag (mätningen där bygger på det).

**Viktigt:** formuläret är i dag samma element överallt. Startsidan, /kontakt/, /elservice/elcentral/, /laddbox/ och /batterilagring/ har alla `brxe-imeimm` i sektionen `#mainform` (kontrollerat 2026-11-30). Ändrar du det delade formuläret ändras alla sidor. Gör så här:

1. Duplicera sektionen/mallen `#mainform` till t.ex. "Main form – intresseval".
2. Använd kopian på startsidan och /kontakt/. Alla andra sidor behåller originalet.
3. Kontrollera efteråt att en tjänstesida (t.ex. /laddbox/) inte har fått fältet.

## 2. Fältet i Bricks

Lägg till ett fält i kopians formulär, **ovanför Meddelande**:

| Inställning | Värde |
|---|---|
| Typ | Checkbox |
| Label | `Vad vill du ha hjälp med?` |
| Alternativ (i denna ordning, exakt stavning) | `Elservice` · `Laddbox` · `Elcentral` · `Batterilagring` |
| Required | Ja (skriptet tar bort webbläsarens "alla måste kryssas" och kräver i stället minst ett val) |
| Bredd | 100 % |

Skriptet hittar fältet självt (kryssrutefältet vars alternativ är de fyra tjänsterna). Ingen klass eller ID behövs.

## 3. FluentSnippets

Två snippets, **villkor: bara page-id 15417 och 17138**:

- `intresseval.css` → CSS-snippet, i head.
- `intresseval.js` → JS-snippet, i footer.

CSS:en innehåller också mobiländringen: på mobil (≤768 px) ligger de tre stegen ("Skicka in dina uppgifter" …) **under** formuläret i stället för över. Det är bara CSS, inget flyttas i Bricks.

## 4. Vad som skickas

Bricks skickar kryssrutorna som vanligt, en lista med de valda texterna, t.ex. `["Laddbox", "Elcentral"]`. Lägg till fältet i formulärets action (webhook/CRM) under ett tydligt namn, förslag: `intresse`. Mappningen i CRM:et beskrivs i `03-CRM-MAPPNING.md`.

## 5. Testlista före live

- [ ] Startsidan och /kontakt/ visar fältet. /laddbox/, /elservice/elcentral/, /batterilagring/ och en pSEO-sida gör det **inte**.
- [ ] Dator: fältet ser ut som den låsta designen (c/). Listan fälls ut, etiketterna visas i fältet, × tar bort, "Välj alla" fungerar.
- [ ] Mobil (390 px): fältet är lika brett som adressfältet. De tre stegen ligger under formuläret. Inget går utanför skärmen.
- [ ] Skicka utan val: formuläret stoppas, texten "Välj minst en tjänst." visas och listan öppnas.
  (Skriptet stoppar submit i capture-fasen före Bricks. Testa att det fungerar med Bricks formulärskript på riktigt.)
- [ ] Skicka med ett val och med flera val: CRM:et tar emot `intresse` med rätt värden.
- [ ] Mätningen är oförändrad: lead-händelsen skickas **en** gång per inskick (jämför med i dag).
- [ ] Testleads raderas efteråt.

## 6. Tillgänglighet (redan byggt)

Riktiga kryssrutor (Bricks egna), knappen har `aria-expanded`, Esc stänger och fokus går tillbaka, klick utanför stänger, × har "Ta bort [tjänst]" som etikett, felet läses upp (`role="alert"`).
