---
title: "Make your links crawlable"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
current_page: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
google_last_updated: not shown
captured: 2022-12-06
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Make your links crawlable

Google can follow your links only if they use proper <a> tags with resolvable URLs:

## Use proper <a> tags

*OLD VERSION Google guidance, captured 2022-12-06, not current. From: Make your links crawlable (https://developers.google.com/search/docs/crawling-indexing/links-crawlable)*

Google can follow links only if they are an <a> tag with an href attribute. Links that use other formats won't be followed by Google's crawlers. Google cannot follow <a> links without an href attribute or other tags that perform a links because of script events. Here are examples of links that Google can and can't follow:

Can follow:

- <a href="https://example.com">
- <a href="/relative/path/file">

 Note that links are also crawlable when you use JavaScript to insert them into a page dynamically as long as it uses the markup shown above.

Can't follow:

- <a routerLink="some/path">
- <span href="https://example.com">
- <a onclick="goto('https://example.com')">

## Link to resolvable URLs

*OLD VERSION Google guidance, captured 2022-12-06, not current. From: Make your links crawlable (https://developers.google.com/search/docs/crawling-indexing/links-crawlable)*

Ensure that the URL linked to by your <a> tag is an actual web address that Googlebot can send requests to, for example:

Can resolve:

- https://example.com/stuff
- /products
- /products.php?id=123

Can't resolve:

- javascript:goTo('products')
- javascript:window.location.href='/products'
- #
