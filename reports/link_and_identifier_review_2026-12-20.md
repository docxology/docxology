# Access review for December 20, 2026

The [December 18 release](https://github.com/docxology/docxology/commit/fb90ef1729e0850b4ef3a8015712ae5f94c1a755)
had 28 externally hosted URLs with warnings across 1,374 checked URLs.
All 28 have reader routes in the [access directory](../discovery.html#access-alternatives).
For that set, 22 routes cover the same work, record, edition, archived page or query.
Six give related evidence. The [network triage](external_links_triage_2026-12-20.md)
keeps the observed status and links to each relevant row.
The refresh also saw a Frontiers Loop timeout. Its dated profile capture
returned HTTP 200.

## Record and edition verification

- The ten DOI handles are registered. The Crossref API returned matching DOI
  records for all ten. Seven site-hosted full texts now appear before their
  citation metadata. Both Science DOIs identify containing features. Use the
  catalog entries for [Lessons from the colony](../papers/2016_LessonsFromColony/)
  and [Disinforge](../papers/2021_Disinforge/) to find each contribution.
- For MIT Press, the dated publisher capture for *Active Inference* supplies
  hardcover ISBN 9780262045353. The Crossref book DOI uses electronic ISBN
  9780262369978. The distributor’s listing for *Fundamentals of Active Inference*
  matches the hardcover ISBN 9780262050951 and the March 17, 2026 publication date.
- The authors’ r2061 release matches MUEFOC. The local copy gives the cataloged
  full text. ProPublica’s API confirms Active Inference Institute and EIN
  88-2985125. The Christie’s lot and guide captures match their original URLs.
  The lot credits cards 24–26. The guide records the price for the complete set.
- DBLP XML matches person ID 346/2173. ORCID XML matches the stated iD and owner
  name. The ResearchGate and PhilPeople archives match the original profiles
  on their capture dates.
- The live exact-author Europe PMC API returned ten results, including eight
  MED and two PPR records. The pinned December 16 inventory preserves the same
  query as of that date for API outages.

## Related evidence from the initial review

- The original Medium interview was independently read in full. Its approved
  reader route is the Curio Cards artist profile, which gives related
  background. The LinkedIn post verifies the public byline.
- PhilPeople’s publications tab lists five items. Three distinct titles match
  the researcher, one is a duplicate and one belongs to legal scholar Daniel
  Friedmann. OpenAlex covers one matching work. Use the site bibliography for
  the separately maintained catalog.
- ORCID supplies identity evidence for ScholarGPS. The Semantic Scholar author
  search returns candidates, including a profile with works by different
  people. The original providers remain the source of their own metrics.
- The Troncale organizer archive covers the event. The versioned Zenodo
  record confirms the speaker, date and deposited slides. The session slot
  remains unverified in the schedule.

## Christie’s auction chronology

The [lot record](https://www.christies.com/en/lot/lot-6337619) and [contemporary sale report](https://press.christies.com/post-war-to-present-achieves-highest-total-34409820/?lang=eng)
record the October 1, 2021 close in New York and a sale price of 393 ETH.
The later collecting guide gives September 30 and a different USD conversion.
Current site copy uses the closing date from the auction records and the
price in ETH. Dated source notes retain the guide’s account.

## Follow-up on the six context-only routes

The follow-up checks upgraded three entries in the access directory on December 20, 2026.

- [Curio DAO’s Paragraph republication](https://paragraph.com/@curio-dao/jfCSK9ivdbXSw3jqaQqW) contains all eight sections from the [Medium interview](https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534) and retains its August 21, 2022 date. It has a revised headline and minor copy edits. [Curio Cards’ documentation](https://docs.curio.cards/) identifies the publisher’s prior channels. The interview’s [original Mirror address](https://mirror.xyz/0x8Fbf5c7Ca1295e892cC865500A8420C3316b889c/ztyis_d2IhlBUAb0LI4mCjJrvomZr939O1T71a5-R1Y) redirects to the Paragraph copy.
- The [October 7, 2025 capture of Sched’s print program](https://web.archive.org/web/20251007094325/https://troncale.sched.com/print#c091ab33fb97fc9fd0419b1fa329c7b7) contains 27 scheduled entries. It places Daniel Ari Friedman’s *Active Inference and Systems Process* session on September 17, 2025 from 3:30 to 4:30 p.m. The [Zenodo deposit](https://zenodo.org/records/17138224) supplies the talk slides.
- The [site-hosted PhilPeople publication list](../pages/philpeople-publications-2026-12-20.html) transcribes all five entries on the [provider tab](https://philpeople.org/profiles/daniel-ari-friedman/publications) as observed on December 20, 2026. The Springer record ties the two ant-colony entries to one article. The [BnF catalog](https://catalogue.bnf.fr/ark:/12148/cb40033152b) identifies the author of the unrelated book. This snapshot covers that date’s list only. The checker pins its content hash.

Three routes retain context coverage after further checks.

- [LinkedIn](https://www.linkedin.com/in/danielarifriedman) returned an access block. The archived profile URL served a CAPTCHA and the checked public post covers only the byline.
- [ScholarGPS](https://scholargps.com/scholars/96885945987887/daniel-ari-friedman) blocked the named profile and bare scholar ID. The archives checked yielded no usable profile capture. The [ORCID record](https://pub.orcid.org/v3.0/0000-0001-6232-9096) supplies identity information.
- [Semantic Scholar’s exact-name relevance search](https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance) returned an empty HTTP 202 response. The [documented API](https://api.semanticscholar.org/graph/v1/swagger.json) exposes author candidates and separate paper search modes. None reproduces the quoted web query with its relevance ordering. One author candidate contains publications by different people.

## Second follow-up on the three context-only records

The December 20, 2026 recheck examined the three original sources, their existing context routes, and the alternate LinkedIn hostname. None of the additional routes reproduced the profile or search. The [access directory](../discovery.html#access-alternatives) keeps the context labels.

- **LinkedIn.** A GET at the [bare-host profile](https://linkedin.com/in/danielarifriedman) returned HTTP 200 and a reCAPTCHA page. The [www profile](https://www.linkedin.com/in/danielarifriedman) returned HTTP 999. The existing post confirms the byline. A [Wayback replay](https://web.archive.org/web/20260918021442id_/https://linkedin.com/in/danielarifriedman) contains the challenge page. Six [Common Crawl indexes](https://commoncrawl.org/cdxj-index) from 2022 to 2026 had no matching profile entry. [LinkedIn’s desktop export](https://www.linkedin.com/help/linkedin/answer/a541960/) can provide a dated profile PDF for eligible members.
- **ScholarGPS.** The [exact ID and slug](https://scholargps.com/scholars/96885945987887/daniel-ari-friedman) and bare ID returned HTTP 403. The [December 16 review](link_and_identifier_review_2026-12-16.md) records confirmation of the profile ID. [Wayback](https://archive.org/wayback/available?url=https%3A%2F%2Fscholargps.com%2Fscholars%2F96885945987887%2Fdaniel-ari-friedman), Arquivo.pt, and the 39 [Common Crawl editions](https://data.commoncrawl.org/cc-index/collections/index.html) from 2023-06 through 2026-51 yielded no matching profile capture. The [ORCID record](https://pub.orcid.org/v3.0/0000-0001-6232-9096) gives identity context. A dated print of the ScholarGPS profile could preserve the visible publications, metrics and rankings.
- **Semantic Scholar.** The [quoted web query](https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance) returned HTTP 202 with no results body. Wayback, Arquivo.pt, and four Common Crawl index editions from 2024 to 2026 yielded no usable capture. The [publisher’s crawler policy](https://www.semanticscholar.org/robots.txt) excludes the search path. The [API specification](https://api.semanticscholar.org/api-docs/) separates relevance search, bulk title and abstract phrase search, and author lookup. A dated capture would need the quoted query, relevance sort and ordered results.

The external-link checker now uses GET and validates the body for both LinkedIn hostnames. Triage preserves each HTTP status and links both warnings to the single LinkedIn profile row in Discovery.
