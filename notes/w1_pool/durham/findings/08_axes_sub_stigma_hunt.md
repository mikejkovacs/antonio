# Durham W1 — hunt record, 08_axes_sub_stigma

STATUS: IN PROGRESS (written early per finder brief)

## Progress log (append-only; written as the sweep runs)

### Method chosen, and why
- 211 family is BANNED for this sweep (owner decision 2026-08-21). Replacement instruments used:
  **Central East Healthline taxonomy** (`centraleasthealthline.ca/listServices.aspx?id=<node>&region=DurhamWest|DurhamNorthEast`),
  **provider own-sites + sitemaps**, `dsontario.ca/funded-services`, municipal/hospital sites.
- Prior finder `02_211index_ceh_subagent` enumerated **81 healthline leaf nodes**; I checked its node
  table first and found my axes' nodes were **NOT among them**, except node 10977 (Service Animals)
  and 11237 (MH Courts & Diversion), which it counted but never NAMED. So the healthline leg for
  axes 1, 2, 4 and 6 was unrun before this file.
- Nodes I enumerated (both region slugs each): 10464 Victim Services · 10669 Gender-Based Violence
  Prevention · 10714 GBV Shelters · 10835 Adult Survivors of Abuse · 10092 Intimate Partner Violence
  Counselling · 10501 Child Abuse/Well-being · 402601 Abuse & Sexual Assault Helplines ·
  10096 Sexual Health Clinics · 10455 LGBTQ+ · 402613 Family Planning · 10166 Hospice Palliative
  In-Home · 10167 Palliative Pain & Symptom · 10168 Inpatient Hospice Units · 11236 Hospice
  Residences · 10572 Food Banks · 10978 Community Food Programs · 10719 Community Meals ·
  11237 MH Courts & Diversion · 10977 Service Animals.
- ⚠ Confirmed the prior agent's trap: the healthline's "located in Durham West" run is polluted with
  Toronto-addressed records (Aura Freedom, Canadian Centre for Victims of Torture, Working Women CC,
  MAG Toronto Bail Centre all appear under "located in Durham West"). **Address read off each record.**

### Domain probes (curl --compressed, real title read; 000 = no resolve/connect)
200 drcc.ca · 200 lukesplace.ca · 200 herizonhouse.com · 200 bethesdahouse.ca ·
200 thedenisehouse.com · 200 victimservicesdurham.ca · 200 durhamcas.ca · 200 jhsdurham.on.ca ·
200 cldn.ca · 200 communitylivingoc.ca · 200 canopysupport.ca · 200 cmhadurham.ca ·
200 ontarioshores.ca · 200 lakeridgehealth.on.ca · 200 grandviewkids.ca · 200 ywcadurham.org ·
200 feedtheneedindurham.ca · 200 cdcd.org · **403 www.dafrs.com (Cloudflare "Just a moment...")** ·
000 denisehouse.ca · 000 vsdr.net · 000 communitylivingapw.ca · 000 clapw.ca ·
000 participationhouse.ca · 000 durhamclc.ca (all four 000s = wrong guessed domain, resolved later)

### ⚠ Catchment correction found in passing (axis-2 adjacent)
`06_snowball`/`04_provlocal` carry **Canopy Support Services** as Durham's Passport agency. Canopy's
OWN site states its **Adult Protective Services (APSW)** programme is **NOT** available in Durham:
eligibility is *"Currently living in Peterborough, City of Kawartha Lakes, Northumberland, or
Haliburton"* (https://www.canopysupport.ca/adult-protective-services, LOADED-OK). Same for the
**APS Housing Initiative**. This is exactly the "we carry this body ≠ we carry what it does" trap:
Canopy is Durham's Passport agency AND a non-Durham APS agency in the same organisation.
