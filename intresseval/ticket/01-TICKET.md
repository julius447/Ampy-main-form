# Ticket: Intresseval i kontaktformuläret (startsidan + /kontakt/)

Klistra in fälten nedan i CRM:ets "Föreslå förbättring". Till: Chris.

---

## Rubrik
Kontaktformuläret: intresseval på startsidan + /kontakt/ och routing till rätt pipeline

## Beskrivning
Kunden ska välja vad hen vill ha hjälp med i kontaktformuläret: Elservice, Laddbox, Elcentral, Batterilagring (en eller flera). Valet ska styra vilken pipeline leaden hamnar i.

1. VAR: Bara formuläret på startsidan (page-id 15417) och https://ampy.se/kontakt/ (page-id 17138). Formuläret på tjänste-, produkt- och pSEO-sidorna ska INTE ändras. De är rätt som de är och vi har redan mätning på var kunderna kommer ifrån där. OBS: alla de sidorna använder i dag samma formulärelement (brxe-imeimm). Gör en kopia av sektionen för startsidan + /kontakt/ i stället för att ändra den delade.

2. DESIGN: Låst och klar i repot Ampy-main-form (github.com/julius447/Ampy-main-form), mappen intresseval/. Låst design: intresseval/c/. Färdig kod: intresseval/implementation/ (intresseval.css + intresseval.js, laddas via FluentSnippets bara på de två sidorna). Fältet i Bricks är ett vanligt kryssrutefält, skriptet gör om det till rullgardinen. Steg-för-steg finns i intresseval/ticket/02-IMPLEMENTATION.md.

3. CRM-MAPPNING: Valet skickas med leaden och styr pipeline:
- Elservice → servicepipelinen. Som i dag.
- Laddbox → laddboxpipelinen. Befintlig automation som i dag. INGEN automatisk offert.
- Elcentral → elcentralpipelinen. Befintlig automation + offerten går iväg AUTOMATISKT.
- Batterilagring → batteripipelinen. Som i dag.
Detaljer, flerval och öppna frågor i intresseval/ticket/03-CRM-MAPPNING.md.

Bifogat: Ticket documentation.zip (allt ovan + skärmdumpar).

## Drömscenariot
Kunden kryssar i "Elcentral" på /kontakt/ och har en offert i inkorgen inom några minuter, utan att någon av oss rör ärendet. Kryssar hen i "Laddbox" landar leaden direkt i laddboxpipelinen och säljaren tar det därifrån. Tjänstesidornas formulär och mätningen där är exakt som i dag.

## Prioritet
Normal (Julius väljer)

## Ingen notis
Av (teamet ska pingas)

## Bilagor
Ticket documentation.zip
