# CASTING: kwaliteitspoort (2-12-2026)

Geen credits gebruikt. Wacht op Daisy's goedkeuring van het proefstuk.

## 1. Toegang
Higgsfield werkt (saldo 2.416,49 credits, plan Ultra). Beschikbare videomodellen die voor dit werk in aanmerking komen: Seedance 2.5, Cinema Studio 4.0, Kling 4.0 (ook Seedance 2.0, MiniMax H3, Grok Video 1.5). Alles wat nodig is bestaat dus; er is geen reden om iets met FFmpeg te "nabootsen".

## 2. Wat er nu is en of het deugt
| Onderdeel | Oordeel | Actie |
|---|---|---|
| animatic-casting.mp4 | Geen film. Stilstaande kaarten en foto's, alleen voor timing. Mag nooit als beeld in de film. | Blijft planningsdocument, niet in de film. |
| Script, 13 shots, humor | Blijft (concept goedgekeurd). Shotvolgorde 3 en 7 en 10 krijgen regie-uitwerking hieronder. | Behouden. |
| klembord.png (shot 11) | Platte kaart. Niet bruikbaar als eigen shot. | Wordt een echt shot: klembord in Santa's hand, tekst er achteraf op getrackt (AI schrijft geen tekst). |
| eindkaart.png | Kaart met panterprint en foto-uitsnede, ziet eruit als presentatie. | Vervangen door een laatste filmshot van de Jeep in de Breedestraat met de CTA als titel in huisstijl. |
| laatste.png (Boring was never the plan.) | Titelkaart, is toegestaan als eindtitel in huisstijl. | Behouden. |
| Echte Jeep-stills (start-jeep.png e.a.) | Goed als referentie en startframe voor echte videogeneratie, geen filmscène. | Alleen als bron voor generatie. |
| Marketing Jeep.jpg grille-uitsnede (shot 9) | Te grof. | Opnieuw genereren met referentie. |
| Alle dieren, Santa, panter | Bestaan nog niet. | Nieuw genereren, na goedkeuring proefstuk. |
| Shots 6, 10 | Zwakste schakels (panter geeuwt, silhouetten). | Eerst schrappen als de kwaliteit tegenvalt. |

## 3. Proefstuk: shot 3 (de wereld in één beeld)
Waarom dit shot: het bevat precies wat het moeilijkst is en wat de film draagt: Daisy, de echte Jeep en de panter in dezelfde fysieke ruimte, met licht en schaduw die kloppen. Lukt dit, dan lukt de rest. Mislukt dit, dan weten we dat vóór de ruim 900 credits.

**Scène (regie):** Breedestraat, Otrobanda, zonnig, geen donkere lucht. De originele FUNkiness! Jeep staat geparkeerd langs de stoeprand voor het gele gebouw, motor uit. Daisy staat aan de linkerzijde van de motorkap in profiel, in haar panterprintjurk, en typt op een laptop die op de motorkap staat. Ze kijkt naar het scherm, niet in de lens. Op het dak ligt de gevlekte panter, vlak, kop op de voorpoten, staart die over de rand hangt. Op de achtergrond rijden langzaam twee auto's door de straat.

**Actie van seconde 0 tot 6:**
- 0-2 s: Daisy typt rustig, haar hoofd beweegt licht met het typen. De panter ademt zichtbaar, de staartpunt tikt één keer. Zachte wind beweegt haar haar en de rand van haar jurk.
- 2-4 s: de camera schuift langzaam naar voren (motivated push-in, kniehoogte), de Jeep blijft scherp. Een auto rijdt achter de Jeep langs in onscherpte.
- 4-6 s: de panter tilt haar kop op, oren draaien naar rechts, ze kijkt de straat in. Daisy ziet dat in haar ooghoek, stopt met typen en kijkt op naar rechts buiten beeld (zijprofiel). Einde van het shot op die blik (sluit aan op shot 4 en 7).

**Camera en licht:** 9:16, 35 mm-equivalent, f/2.8, lichte handheld-adem, geen shake. Zon schuin van rechtsboven, zachte schaduw onder de Jeep en onder de panter op het dak, natuurlijke highlight roll-off. Kleur: warme natuurlijke huid, de panterprint van de Jeep als sterkste kleur, niets oververzadigd.

## 4. Productiemethode
1. **Startframe (geen filmscène, alleen basis):** Nano Banana 2 (1,5 credit per beeld, maximaal 3 pogingen = 4,5). Referenties: echte Jeep (start-jeep.png en Marketing Jeep.jpg), Daisy in panterprint (scene-ref.png / start-zwaai.png), panter (panter-ref-crop.png), Breedestraat (breedestraat-bron.png). Het startframe wordt pas goedgekeurd als de Jeep exact de echte is (bestickering, kleur, logo).
2. **Draft** (Seedance 2.5, omni_reference, 480p, 6 s, geen audio): 18 credits. Controle op alle acceptatiecriteria (sectie 6). Draft afgekeurd = niet automatisch opnieuw, eerst overleg met Daisy.
3. **Final** (alleen na jouw aparte GO): Seedance 2.5 omni_reference, 1080p, 6 s: 96 credits. Daarna upscale via Higgsfield (ongeveer 1 credit).
4. **Nabewerking, onzichtbaar:** kleur matchen op de echte Breedestraat-beelden, lichte filmkorrel, BT.709-label, geen filters om fouten te verbergen. Geluid (wind, cicades, voetstap, laptoptoetsen, voorbijrijdende auto) komt uit Higgsfield search_sound_effects, niet uit het model.

## 5. Modelkeuze (één advies)
**Seedance 2.5, omni_reference.** Reden: met dit model en de echte Jeep als referentie is de Black Friday-commercial gemaakt en door Daisy goedgekeurd; het houdt Jeep, gezicht en dier het best constant en neemt start- en eindframe-sturing aan. Cinema Studio 4.0 kost hetzelfde (96 voor 6 s in 1080p) maar heeft geen aangetoonde meerwaarde voor deze scène. Kling 4.0 is veel goedkoper (22,5 credits voor 6 s in 1080p) maar ik heb er geen bewijs van dat het de echte Jeep-bestickering vasthoudt; ik kies niet op prijs. Als het proefstuk faalt, test ik Kling 4.0 als tweede model (22,5 credits) voordat er iets anders verandert.

## 6. Prompt (Engels, voor Seedance 2.5 omni_reference)
> Real documentary-style commercial footage, a sunny late morning on Breedestraat in Otrobanda, Curaçao. Locked camera height at knee level, 35 mm lens, f/2.8, a very slow motivated push-in over six seconds, with a faint natural breathing handheld movement. The original FUNkiness! leopard-print wrapped Jeep Wrangler from the reference photos, exactly as in the references, parked at the curb in front of the yellow colonial building, engine off. A woman in a leopard-print dress, same face, hair and build as the reference, stands at the front left fender in side profile, typing on a laptop resting on the hood, her eyes on the screen, never looking at the camera. A spotted leopard (reference image) lies flat on the roof of the Jeep, head on its front paws, tail hanging over the edge; it breathes visibly and the tip of the tail twitches once. Seconds 0 to 2: she types, light wind moves her hair and the hem of her dress. Seconds 2 to 4: the camera pushes in slowly; a car passes out of focus behind the Jeep. Seconds 4 to 6: the leopard lifts its head and turns its ears and gaze down the street to the right; the woman notices, stops typing and looks up to the right, still in profile. Warm sun from upper right, soft contact shadows on the roof and under the Jeep, natural skin texture, natural highlight roll-off, no lens flare, no text. Physically correct weight and contact: paws on the roof, tail hanging, laptop on the hood.

**Referentiebeelden:** start-jeep.png (Jeep + Breedestraat), Marketing Jeep.jpg (detail bestickering), scene-ref.png (Daisy in panterprint), panter-ref-crop.png (panter), plus het goedgekeurde startframe als start_image.

## 7. Acceptatiecriteria (shot wordt afgekeurd bij één nee)
1. Beweegt alles echt (geen bewegende foto, geen glijdende poten)?
2. Is de Jeep exact de originele (logo, bloemen, kleur)?
3. Is Daisy herkenbaar, panterprintjurk, nooit in de lens?
4. Beweegt de panter als een echt dier (ademhaling, staart, kop)?
5. Kloppen licht, schaduwen en schaal tussen Jeep, Daisy en panter?
6. Geen morphing, flikker of AI-artefacten?
7. Zou een reclamebureau dit durven publiceren?

## 8. Kosten van het proefstuk (echte offertes van 2-12-2026)
| Stap | Credits |
|---|---|
| Startframe, max. 3 pogingen | 4,5 |
| Draft 6 s, 480p | 18 |
| Final 6 s, 1080p (alleen na aparte GO) | 96 |
| Upscale | ±1 |
| **Totaal als alles in één keer slaagt** | **±120** |
| **Plafond proefstuk (met één extra draft en één extra final)** | **±235** |

De overige scènes worden pas gemaakt als dit proefstuk is goedgekeurd. Afgekeurde beelden worden niet automatisch opnieuw gegenereerd.

## 9. Uitvoering proefstuk (2-12-2026, na GO van Daisy)
- Startframe v1 (Nano Banana 2, 1 poging, 1,5 credit): proefstuk/startframe-v1.png, job a7d67bca-4181-4954-bcfd-4974eb39f166. Jeep-wrap en logo kloppen, panter overtuigend, Daisy in panterprintjurk. Kader strakker dan bedoeld.
- Draft v1 (Seedance 2.5 omni_reference, 480p, 6 s, 18 credits): proefstuk/draft-shot3-v1.mp4, job 53f3191d-93af-4a65-befc-1ff7a40b33fe. Verbruikt tot nu toe ±19,5 credits.
- Eigen beoordeling draft: Jeep-wrap en logo consistent, Daisy typt natuurlijk, panter blijft op het dak, push-in aanwezig. Aandachtspunten: kader wijkt af van het startframe (Jeep verder weg), panter klein in beeld, voorbijrijdende auto niet duidelijk zichtbaar, 480p te laag om huid/vacht definitief te beoordelen.
- Geen final gestart. Wacht op Daisy's oordeel en aparte GO.

## 10. Ronde 2 (2-12-2026, na GO van Daisy)
- Wijzigingen: magenta jurk met panterprint ceintuur, panter op roze kleed, Daisy kijkt niet omhoog, strakker kader gevraagd.
- Startframe v2 (1,5 credit): proefstuk/startframe-v2.png, job 9959071d-43e1-4fc2-bdef-55f02be07c8f.
- Draft v2 (18 credits): proefstuk/draft-shot3-v2.mp4, job e2e04b75-46ff-4637-99b9-dff4b094f84e. Oude draft v1 verwijderd.
- Verbruik proefstuk totaal: ±39 credits. Geen final gestart.
- Beoordeling: jurk, kleed, Jeep en logo consistent, Daisy's profiel en gezicht blijven gelijk, panter tilt kop op in het laatste deel. Nog zwak: model kadreert wijder dan het startframe (Jeep en panter kleiner), voorbijrijdende auto niet zichtbaar.

## 11. Homepage op de laptop: verworpen (2-12-2026)
Daisy wilde de FUNkiness!-homepage op het laptopscherm. De test met een getrackt screenshot werd door Daisy afgekeurd ("nep en korrelig"). Testbestanden en script verwijderd. Besluit: geen homepage of andere tekst op het scherm; het scherm blijft een neutraal, zacht oplichtend scherm zonder leesbare tekst. De typende handen moeten duidelijk zichtbaar zijn (continu typen, zichtbare toetsbeweging).

## 12. Final proefstuk (2-12-2026, na GO)
- Final: proefstuk/proefstuk-shot3-1080p.mp4 (Seedance 2.5, 1080p, 6 s, BT.709, 24 fps, 96 credits, job d4433b08-c365-4f16-8d84-1a278649bc40, gefinaliseerd vanuit draft v2). Draft v2 verwijderd. Totaal proefstuk ±135 credits; saldo ±2.281.
- Eigen controle op 1080p: Jeep-wrap en logo consistent in alle frames, panter overtuigend en rustig op het roze kleed, push-in zichtbaar, Daisy typt door, gezicht in profiel gelijk op 0,1/2/3,5/5/5,9 s. Aandachtspunten: haar zit op de AI-beelden opgestoken (referentie: krullen), voorbijrijdende auto niet zichtbaar, kleine extra figuur in rood in deuropening op de achtergrond. Upscale (±1 credit) nog niet gedaan, wacht op Daisy's oordeel.
