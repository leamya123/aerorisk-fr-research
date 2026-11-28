# December 2022 movement and permit audit

Reviewed 29 November 2026. Each row in [the movement ledger](DECEMBER_MOVEMENTS.csv) represents one advertised local sector. Six Monday/Wednesday dates produce twelve directional observations. Scheduled times are local. No date-matched actual takeoff or landing was established. All twelve outcomes are unresolved, including cancellation, diversion or substitution.

## Archive findings

| Record examined | Result and limit |
|---|---|
| [Carrier schedule, 23 November, p. 1](https://docs.publicnow.com/viewDoc?hash_primary=0234D2FF51A21FBA885DE95A364C6EF22E08866E) | Provides the two local flight numbers, weekdays and scheduled times. The Nairobi departure falls on the preceding calendar day. |
| [Carrier network update, 23 December, p. 1, item 10](https://docs.publicnow.com/viewDoc?hash_primary=7CD7B0C7435D5D7FE474866D6400B4966E65CC90) | During the observation window the airline still described the twice-weekly routing and commercial offer. The two releases share an author. Neither contains actual times. |
| [OpenSky December archive](https://zenodo.org/records/7923702) | No inferred endpoint at either airport across all callsigns in the launch window. The resulting zero matches cannot estimate a completion rate. |
| [Flightera KQ514 history](https://www.flightera.net/en/flight/Kenya+Airways/KQ514) | The index lists ten December entries under a flight number also used on Nairobi–Accra. Direct requests for both December detail pages returned HTTP 403. The count cannot identify completed local sectors. |
| [Cirium historical status](https://developer.flightstats.com/api-docs/historical-flight-status/v3) | Contract archive can distinguish actual runway times and cancellations. No licensed extract obtained. |
| [GCAA international schedule, 21 March 2022](https://www.gcaa.com.gh/web/wp-content/uploads/2022/Statistics/SUMMER%20SCHEDULE%20%28INTERNATIONAL%20AIRLINES%29%20AT%20AS%2021ST%20MARCH%202022.pdf) | Lists other Kenya Airways routings in an earlier season. Searches of Ghana regulator and parliamentary material found no dated grant for local uplift on ACC–DSS in December. |
| [Senegal civil aviation code](https://primature.sn/publications/lois-et-reglements/code-de-laviation-civile) and [2022 traffic bulletin](https://anacim.sn/IMG/pdf/bulletin_statistiques_trafic_aerien_2022.pdf) | Searches of ANACIM and indexed Senegalese public records for Kenya Airways, Accra, autorisation and droits de trafic yielded rules and aggregate traffic. No carrier-specific decision located. |

Ten substantive questions remain open under [U01–U10](FINAL_EVIDENCE_PACKET.md#4-operational-checks-and-remaining-gaps). The twelve rows are the observations sought under U05. Public-record searches do not establish refusal, absence of an application, or zero local passengers.

## Draft to Ghana Civil Aviation Authority, information unit — unsent

Subject — December 2022 Accra–Dakar movements and Kenya Airways traffic authority

Dear Information Officer,

For historical aviation research, could you provide a public or redacted register extract for KQ514 Accra–Dakar and KQ515 Dakar–Accra on 12, 14, 19, 21, 26 and 28 December 2022? For each sector please identify the operating carrier, airports, local service date, actual runway departure or arrival time held at Accra, time zone and status, including cancellation, diversion or substituted number. Please label gate times separately. A blank field or date outside retention would be helpful if identified as such.

Could you also provide the decision or register reference, date, validity, issuing authority, legal basis and conditions applicable to local revenue passenger, freight and mail traffic on those sectors? Please include the relevant designation or timetable approval reference if held. A redacted extract is sufficient. If a record is held by the airport operator or another office, please identify the custodian. No passenger identifiers are requested. Thank you.

## Projet pour l’ANACIM, services du transport aérien et des statistiques — non envoyé

Objet — Mouvements à Dakar-Diass et autorisation de desserte, décembre 2022

Madame, Monsieur,

Pour une recherche historique, pourriez-vous communiquer un extrait du registre des mouvements de Dakar-Diass concernant les arrivées KQ514 en provenance d’Accra et les départs KQ515 à destination d’Accra les 12, 14, 19, 21, 26 et 28 décembre 2022 ? Pour chaque mouvement, nous recherchons la date locale, le transporteur effectif, les aérodromes, l’heure réelle d’atterrissage ou de décollage et son fuseau, ainsi que toute annulation, substitution ou déroutement consigné. Merci de distinguer les heures bloc des heures piste.

Pourriez-vous également communiquer la référence et, si possible, un extrait de la décision applicable à Kenya Airways sur ce tronçon, sa base juridique, l’autorité signataire, sa période de validité et les conditions relatives à l’embarquement et au débarquement de trafic commercial local (passagers, fret, poste) ? Si des statistiques mensuelles anonymisées existent, merci de préciser si elles distinguent les voyageurs payants dont le billet a pour origine et destination Accra et Dakar des voyageurs en correspondance ou en transit. Un extrait occulté convient. Si ces pièces relèvent d’un autre service ou de l’exploitant aéroportuaire, merci d’en indiquer le dépositaire. Nous vous remercions de votre aide.

## Additional archive and source checks

The Internet Archive availability service returned no snapshot for either FlightAware callsign landing page using 19 December 2022 as the reference date. The flight-specific request for KQA514 from DGAA to GOBD on 12 December returned HTTP 403. These results describe retrieval coverage only. ADS-B Exchange makes first-of-month samples public. None of the six service dates falls on the first. A search for winter schedules and foreign-carrier approvals at GCAA and ANACIM also surfaced a Senegalese summer 2024 timetable. It is outside the permit period. No decision number, effective date or authorization for local uplift was recovered. [Wayback KQA514 query](https://archive.org/wayback/available?url=flightaware.com/live/flight/KQA514&timestamp=20221219) · [KQA515 query](https://archive.org/wayback/available?url=flightaware.com/live/flight/KQA515&timestamp=20221219) · [ADS-B Exchange sample policy](https://www.adsbexchange.com/data-products/sample-data/) · [ANACIM Monday timetable](https://www.anacim.sn/IMG/pdf/lundi.pdf)

The eighteen input counts in [the statistical table](ROUTE_STATISTICS.csv) were checked against the Kenya Airways and all-carrier rows of the original annual bulletins. In order, each triplet below gives aircraft movements, passengers and freight in kilograms.

| ANACIM source | Kenya Airways at DSS | All carriers at DSS | Kenya Airways passenger share |
|---|---:|---:|---:|
| [2022, p. 20](https://anacim.sn/IMG/pdf/bulletin_statistiques_trafic_aerien_2022.pdf#page=20) | 212 / 20,160 / 27,080 | 25,455 / 2,623,221 / 34,309,369 | 0.77% |
| [2023, p. 19](https://www.anacim.sn/IMG/pdf/bulletin_statistiques_trafic_aerien_2023.pdf#page=19) | 550 / 46,875 / 24,170 | 28,481 / 2,942,595 / 38,624,108 | 1.59% |
| [2024, p. 28](https://anacim.sn/IMG/pdf/bulletin_statistiques_trafic_aerien_2024.pdf#page=28) | 664 / 54,089 / 61,508 | 27,715 / 2,925,964 / 39,921,789 | 1.85% |

Each share uses the passenger denominator printed in the same table. All six local dates derive from the two weekday patterns in the carrier notice. Neither an airport-wide carrier share nor a scheduled time measures revenue traffic between Accra and Dakar.
