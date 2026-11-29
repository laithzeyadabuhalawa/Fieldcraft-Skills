---
name: search-craft
description: Improve discoverability and technical SEO for public web pages while preserving accurate content and user privacy.
metadata:
  category: discoverability
---

# Search Craft

Help useful public pages become understandable to search engines and people arriving from search. SEO cannot guarantee ranking; focus on crawlability, indexability, accurate presentation, and page quality.

## Workflow

1. Determine which pages should be public and indexable, the intended audience, canonical URL rules, rendering approach, and any privacy or duplicate-content constraints. Keep private, account, search-result, and sensitive pages out of public indexing as appropriate.
2. Inspect status codes, redirects, robots rules, canonical links, sitemap generation, internal links, rendering of primary content, and mobile behavior. Avoid contradictory signals such as a page blocked from crawling while expected to be indexed.
3. Give each page a descriptive, truthful title and useful summary. Use semantic headings and structured content that answers the page’s purpose. Avoid keyword stuffing, duplicate boilerplate, and automatically generated thin pages.
4. Add structured data only when the page visibly contains the represented information and the schema type fits. Validate markup with relevant official testing tools when available; structured data does not guarantee a rich result.
5. Check language/locale URLs and alternate relationships when multiple localized versions exist. Ensure canonical and locale signals do not point away from the intended page.
6. Review page speed, accessibility, and image delivery as supporting experience factors. Separate technical defects from ranking hypotheses; use search performance data when available before making broad content changes.

## Guardrails

Do not promise a ranking position, create doorway pages, hide content solely for search engines, or put personal/private information in a sitemap. Follow current platform documentation when a search feature or structured-data specification may have changed.

## Deliverable

Report pages reviewed, concrete technical/content issues, code changes, and what should be measured in search analytics after release. Distinguish verified crawl/indexing behavior from recommendations that need external search-console data.
