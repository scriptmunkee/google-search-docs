---
title: "Reduce the Googlebot crawl rate"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate
current_page: none
google_last_updated: not shown
captured: 2022-09-25
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Reduce the Googlebot crawl rate

 Google has sophisticated algorithms to determine the optimal crawl rate for a site. Our goal is to crawl as many pages from your site as we can on each visit without overwhelming your server's bandwidth. In some cases, Google's crawling of your site might be causing a critical load on your infrastructure, or cause unwanted costs during an outage. To alleviate this, you may decide to reduce the number of requests made by Googlebot.

Warning: When considering reducing the Googlebot crawl rate, keep in mind that this will have broad effects. Googlebot will discover fewer new pages, existing pages will be refreshed less frequently (for example, prices and product availability may take longer to be reflected in Search), and removed pages may stay in the index longer.

 If you decide to reduce the Googlebot crawl rate, here are some options:

- Reduce crawl rate with Search Console (recommended)
- Let Google reduce the crawl rate automatically

## Reduce crawl rate with Search Console (recommended)

*OLD VERSION Google guidance, captured 2022-09-25, not current. From: Reduce the Googlebot crawl rate (https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate)*

 To quickly reduce the crawl rate, you can change the Googlebot crawl rate in Search Console. Changes made to this setting are generally reflected within days. To use this setting, first verify your site ownership. Make sure that you avoid setting the crawl rate to a value that's too low for your site's needs. Learn more about what crawl budget means for Googlebot.

 If the Crawl Rate Settings is unavailable for your site, file a special request to reduce the crawl rate. You cannot request an increase in crawl rate.

## Let Google reduce the crawl rate automatically

*OLD VERSION Google guidance, captured 2022-09-25, not current. From: Reduce the Googlebot crawl rate (https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate)*

 If you need to urgently reduce the crawl rate for short period of time (for example, a couple of hours, or 1-2 days), then return an informational error page with a 500, 503, or 429 HTTP response status code instead of all content. Googlebot reduces your site's crawling rate when it encounters a significant number of URLs with 500, 503, or 429 HTTP response status codes (for example, if you disabled your website). The change is reflected both in the crawling of the URLs that return these errors, as well as the website overall. Once the number of these errors is reduced, the crawl rate will automatically start increasing again.

Warning: We don't recommend that you do this for a long period of time (meaning, longer than 1-2 days). If Googlebot observes these status codes on the same URL for multiple days, it may drop the URL from Google's index.
