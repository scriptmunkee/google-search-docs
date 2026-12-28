---
title: "Search documentation updates 2022"
source: https://developers.google.com/search/updates
section: Documentation changelog
google_last_updated: 2026-12-11
retrieved: 2026-12-28
---

# Search documentation updates 2022

## 2022 updates

### December 2022

- **December 29** : Added transcript of [December 2022 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2022/december).
- **December 19** : Removed the [Web Light documentation](https://developers.google.com/search/docs/crawling-indexing/mobile/web-light) and retired the [Web Light user agent](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#retired). We introduced Web Light to enable us to serve faster, lighter pages to people searching on entry-level devices. While this feature has worked as intended and enabled broader access to the richness of the web, increased affordability of more powerful smartphones has diminished the need for such functionality. We remain committed to evolving and refining the Search experience to meet the changing needs of our users.
- **December 14** :
  - Added link spam specific information to the [spam updates](https://developers.google.com/search/updates/spam-updates) documentation.
  - Added a new page on [how to use the Google Search Status Dashboard](https://developers.google.com/search/help/status-dashboard).
  - Updated [Learning Video structured data](https://developers.google.com/search/docs/appearance/structured-data/learning-video) to state that the `text` field is recommended instead of required for Problem walkthrough videos and clips.
- **December 13** :
  - Added a section for [transcripts from the Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2022/november).
  - Added the new [Visual Elements Gallery of Google Search](https://developers.google.com/search/docs/appearance/visual-elements-gallery).
  - Cleaned up and consolidated our [mobile site and mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile) related documentation. Unsurprisingly, there's no additions.
- **December 6** : Updated the [Helpful content system page](https://developers.google.com/search/updates/helpful-content-update) to state that the classifier works globally across all languages.
- **December 2** : Added two new myths to the [crawl budget documentation](https://developers.google.com/crawling/docs/myths-about-crawling). `noindex` isn't a good way to control crawl budget (but can be a method to indirectly free up crawl budget in the long run), and pages that serve `4xx` status codes (except `429`) don't waste crawl budget.
- **December 1** : Retired the [Duplex on the web user agent](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#retired).

### November 2022

- **November 23** : Added descriptions to enumerated properties, such as availability, in [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product) to support page translation to non-English languages.
- **November 22** :
  - Added a list of currently supported languages for [video key moments](https://developers.google.com/search/docs/appearance/video#key-moments).
  - Clarified the eligibility criteria for rich result appearance in the [General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies).
- **November 21** :
  - Added a new section on [Policy circumvention](https://developers.google.com/search/docs/essentials/spam-policies#policy-circumvention) and clarified our phrasing in the [Legal](https://developers.google.com/search/docs/essentials/spam-policies#copyright-removal-requests) and [personal information removals](https://developers.google.com/search/docs/essentials/spam-policies#online-harassment-removals) sections to align with definitions of those systems in the new [Guide to Google Search ranking systems](https://developers.google.com/search/docs/ranking/ranking-systems-guide).
  - Added a new [Guide to Google Search ranking systems](https://developers.google.com/search/docs/ranking/ranking-systems-guide).
- **November 15** : Removed the [Mobile recharge Early Adoptors Program signup page](https://developers.google.com/search/docs/appearance/mobile-recharge), as we received enough signups.
- **November 14** : Updated [Review Snippet structured data](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) to recommend using dot separators for decimal ratings. If you're currently using comma separators for decimal ratings in your markup, you'll still be eligible for review snippets. However, we recommend that you update your markup for a more accurate interpretation.
- **November 9** : Clarified that it's fine to use JavaScript to insert [crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) into pages.
- **November 8** :
  - Clarified in the [sitemap documentation for localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions#sitemap) that child elements don't count towards the total number of URLs in a sitemap file.
  - Added notes to the [AdsBot](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers) user agents that they ignore the global (`*`) `user-agent` rules in robots.txt. This was documented already in our [robots.txt documentation](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt); we added the notes for consistency.

### October 2022

- **October 24** : Clarified that [site names are supported](https://developers.google.com/search/docs/appearance/site-names#technical-guidelines) at the domain level, and not at the subdomain or subdirectory level. [Favicons are supported](https://developers.google.com/search/docs/appearance/favicon-in-search#guidelines) at the domain and subdomain level, and not at the subdirectory level.
- **October 14** : Added the [site name documentation](https://developers.google.com/search/docs/appearance/site-names).
- **October 13** :
  - Added new pages for the following Google ranking updates. The information itself isn't new; the pages contain consolidated information from previous blog posts about each of these updates.
    - [Google Search's core updates and your website](https://developers.google.com/search/updates/core-updates)
    - [Google Search's helpful content update and your website](https://developers.google.com/search/updates/helpful-content-update)
    - [Google Search's product reviews update and your website](https://developers.google.com/search/updates/product-reviews-update)
    - [Google Search's spam updates and your website](https://developers.google.com/search/updates/spam-updates)
  - Refreshed and renamed the Webmaster Guidelines. Notable changes include:
    - [Google Search Essentials](https://developers.google.com/search/docs/essentials): Replaces the Webmaster Guidelines overview page. It includes new sections: technical requirements, spam policies, and key best practices.
    - [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical): Covers what Google needs from a web page to show it in Google Search.
    - [Spam policies for Google web search](https://developers.google.com/search/docs/essentials/spam-policies): Replaces the Quality Guidelines section of the Webmaster Guidelines. It's been rewritten to cover more relevant examples and use more precise language. Notable updates include:
      - [Link spam](https://developers.google.com/search/docs/essentials/spam-policies#link-spam): Consolidates previous pages on Paid links and Link schemes.
      - [Malware and malicious behaviors](https://developers.google.com/search/docs/essentials/spam-policies#malware-and-malicious-behaviors): Consolidates information that was previously in the Security section on our site.
      - [Hacked content](https://developers.google.com/search/docs/essentials/spam-policies#hacked-content): Consolidates information that was previously in the Security section on our site.
      - [Thin affliliate pages](https://developers.google.com/search/docs/essentials/spam-policies#thin-affiliate-pages): Consolidates previous pages on Thin content and Affiliate programs.

      New sections include:
      - [Misleading functionality](https://developers.google.com/search/docs/essentials/spam-policies#misleading-functionality)
      - [Copyright-removal requests](https://developers.google.com/search/docs/essentials/spam-policies#copyright-removal-requests)
      - [Online harassment removals](https://developers.google.com/search/docs/essentials/spam-policies#online-harassment-removals)
      - [Scam and fraud](https://developers.google.com/search/docs/essentials/spam-policies#scam-and-fraud)
    - [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): This document consolidates advice from the [helpful content blog post](https://developers.google.com/search/blog/2022/08/helpful-content-update) and the [core updates post](https://developers.google.com/search/blog/2019/08/core-updates); none of the content is new.
- **October 12** : Added support for image credits to the [Image Metadata structured data](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata) documentation. Previously, you could only provide image credit information with IPTC photo metadata.
- **October 7** : Added examples of product review pages to [Write high quality product reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews).

### September 2022

- **September 20** : Added the [Google Site Verifier](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#google_site_verifier) user agent.
- **September 13** :
  - Major update to [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product) documentation to document requirements for eligibility to Merchant Listings experiences based on structured data. See the blog [New Search Console Merchant Listings report: expanding eligibility with Product structured data](https://developers.google.com/search/blog/2022/09/merchant-listings) for details.
  - Re-added the `itemReviewed.datePublished` property. This was removed accidentally as part of the previous update to the [Fact Check structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/factcheck#structured-data-type-definitions).
- **September 9** : Removed the `datePublished` property from the [Fact Check structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/factcheck#structured-data-type-definitions). Currently, the `ClaimReview` publish date isn't used in the Fact Check rich result.
- **September 2** : Migrated the documentation about the [file types Google can index](https://developers.google.com/search/docs/crawling-indexing/indexable-file-types) from the Search Console Help Center (the content hasn't changed).
- **September 1** : Added more examples to show [how meta descriptions could be improved](https://developers.google.com/search/docs/appearance/snippet#use-quality-descriptions).

### August 2022

- **August 31** : Added a note on the use of JavaScript to add, change, or remove `meta` tags on a page to [the list of meta and inline tags Google Search understands](https://developers.google.com/search/docs/advanced/crawling/special-tags).
- **August 29** :
  - Added the [full list of supported academic values for `educationalLevel`](https://developers.google.com/search/docs/appearance/structured-data/learning-video#educational-level) in the Learning video structured data documentation.
  - Clarified how to specify multiple types in [Local Business structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business#local-business-properties). If you have multiple types, specify them in an array (`additionalType` isn't supported).
- **August 24** :
  - Added [content guidelines](https://developers.google.com/search/docs/appearance/structured-data/education-qa#content-guidelines) to the Education Q\&A structured data documentation.
  - Removed references to the [deprecated International Targeting report](https://support.google.com/webmasters/answer/12474899) in Search Console. The recommendations described in our documentation about [managing multiregional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) and [localized versions of your pages](https://developers.google.com/search/docs/specialty/international/localized-versions) remain relevant.
- **August 22** : Updated the [Article structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/article) to reflect that `Article` markup is open to all types of pages (as [announced in 2020 with the page experience update](https://developers.google.com/search/blog/2020/05/evaluating-page-experience#page-experience-and-the-mobile-top-stories-feature)).
- **August 11**: Removed our documentation about rich-media files, such as Silverlight and Flash. Turns out it's not 2005 anymore.
- **August 10** :
  - Added the `gtin12` property to the [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product) documentation. This has been supported; it's a documentation change only. Clarified that you can use the generic `gtin` property for all GTINs, but we recommend that you use the most specific one if possible.
  - Updated the [dynamic rendering](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering) documentation to explain that this isn't a recommended solution, and is a workaround if you have no other choice. Instead we recommend server-side rendering, static rendering, or client-side rendering with hydration.
- **August 9** : Added best practices for feeds to the [Follow feature documentation](https://developers.google.com/search/docs/advanced/mobile/google-discover#follow). We recommend that you:
  - Use a descriptive title for your RSS feed, just like you would for a web page.
  - For multiple feeds, we recommend that you use a single feed. Both methods are still supported, but we clarified that a single feed is easier for you to maintain and for users to subscribe to your feed.
- **August 8** : Clarified that we don't support the URL form for GTINs in [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product). Make sure to use the numerical GTIN form.
- **August 5** : Added documentation about the [pros and cons](https://developers.google.com/search/docs/appearance/structured-data/product#pros-cons) enhancement for editorial product review pages.

### July 2022

- **July 19** : Standardized how we refer to [headings and title text](https://developers.google.com/search/docs/appearance/title-link) on the page. Previously we used the word headline, but that can be confusing in other languages.
- **July 13** : Updated the User Agent string for [AdsBot Mobile Web](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers). If you hardcoded the old value in your code, update the string to avoid potential bugs.
- **July 7** : Added a new page for [Google Search ranking updates](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history). This is not new information; it's a compiled list of things we've previously confirmed on [our blog](https://developers.google.com/search/blog) or on [Twitter](https://twitter.com/googlesearchc).
- **July 6** : Reorganized the navigational structure to be based on topic instead of level. Removed duplicate guides that were aimed at basic or beginner level, as these documents were duplicating guidance already explained in the [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide).
- **July 4** : Clarified that you must add three courses to be eligible for the [`Course`
  rich result](https://developers.google.com/search/docs/appearance/structured-data/course). This is not a new requirement; it was previously only documented in the [Carousel documentation](https://developers.google.com/search/docs/appearance/structured-data/carousel).

### June 2022

- **June 30** : Added information about using JavaScript to [inject canonical link tags](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#properly-inject-canonical-links).
- **June 23** : Added information about how many bytes of textual content, such as HTML, [Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot) will crawl. For [FAQs on the matter, check out our blog post](https://developers.google.com/search/blog/2022/06/googlebot-15mb).
- **June 22** : Updated the [Job Posting](https://developers.google.com/search/docs/appearance/structured-data/job-posting) documentation to specify that when you use the `jobLocation` property, you must also include the `addressCountry` property.
- **June 17** : Clarified that [product rich results](https://developers.google.com/search/docs/appearance/structured-data/product#guidelines) support pages that focus on a single product, and that includes product variants where each product variant has a distinct URL.
- **June 10** : Documented new `Vary: Cookie` support for [signed exchanges](https://developers.google.com/search/docs/appearance/signed-exchange).
- **June 3** : Added a best practice for [script or language mismatches in titles](https://developers.google.com/search/docs/appearance/title-link#mismatch-of-script-or-language-used-in-title-elements). For `<title>` elements, use the same script and language as the page's primary content.
- **June 1** :
  - Added new [author markup best practices](https://developers.google.com/search/docs/appearance/structured-data/article#author-bp) to the Article structured data documentation.
  - Added new documentation about [Learning Video structured data](https://developers.google.com/search/docs/appearance/structured-data/learning-video).

### May 2022

- **May 31** : Removed the [Job training structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/job-training). We initially tested this markup with a group of site owners, and ultimately found that it wasn't useful for the ecosystem at scale. This change doesn't affect any other features that may use Job training markup. You can leave the markup on your site so that search engines can better understand your web page.
- **May 22** : Added [transparency guidelines for video thumbnails](https://developers.google.com/search/docs/appearance/video#provide-a-high-quality-thumbnail). Ensure that at least 80% of your thumbnail pixels have little or no transparency to enable video indexing.

<!-- -->

- **May 10** :
  - Added new [Education Q\&A](https://developers.google.com/search/docs/appearance/structured-data/education-qa) documentation.
  - Added new documentation about [using valid page metadata](https://developers.google.com/search/docs/advanced/guidelines/valid-html).
  - Added new [troubleshooting tip about headlines](https://developers.google.com/search/docs/appearance/title-link#no-clear-main-headline) in the title link documentation.
- **May 6** : Removed the deprecated tags and attributes from the [Image](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps#deprecated-tags-and-attributes) and [Video](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps#deprecated-tags-and-attributes) sitemaps documentation. For more information, refer to our [announcement about the deprecation](https://developers.google.com/search/blog/2022/05/spring-cleaning-sitemap-extensions).

### April 2022

- **April 14** : Consolidated our [How Search Works documentation for site owners](https://developers.google.com/search/docs/fundamentals/how-search-works) by merging the basic, beginner, and advanced versions into one central document. While we cleaned up the language slightly, we haven't added anything new to the How Search Works documentation.

### March 2022

- **March 23** : Added two more best practices when [writing high quality product reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews) for reviews comparing multiple products.
- **March 17** : Added a section to the SafeSearch documentation about [allowing Google to fetch your video content files](https://developers.google.com/search/docs/crawling-indexing/safesearch#allow-fetch).

### February 2022

- **February 25** : Removed a reference to the Crawl Stats report in the [signed
  exchange documentation](https://developers.google.com/search/docs/appearance/signed-exchange). This is no longer relevant as of the update from November 4.
- **February 11** : Added link to [SXG
  Validator Chrome extension](https://chrome.google.com/webstore/detail/sxg-validator/hiijcdgcphjeljafieaejfhodfbpmgoe) in the [signed
  exchange documentation](https://developers.google.com/search/docs/appearance/signed-exchange).

### January 2022

- **January 28** : Merged our SafeSearch documentation into [one new document](https://developers.google.com/search/docs/crawling-indexing/safesearch). We expanded on how SafeSearch works and added a troubleshooting section. The guidance remains the same: [add the `rating` `meta` tag to explicit pages](https://developers.google.com/search/docs/crawling-indexing/safesearch#add-metadata) and [group explicit content in a separate location on your site](https://developers.google.com/search/docs/crawling-indexing/safesearch#group-content).
- **January 21** : Added a new robots `meta` tag, [`indexifembedded`](https://developers.google.com/search/docs/advanced/robots/robots_meta_tag#indexifembedded), to the robots `meta` tag documentation. [Learn more about the new tag in our blog post](https://developers.google.com/search/blog/2022/01/robots-meta-tag-indexifembedded).
- **January 20** : Added a note describing how to specify [`Car`](https://schema.org/Car) markup and still have [Product review snippet](https://developers.google.com/search/docs/appearance/structured-data/product) feature eligibility.
- **January 18** : Removed guidance about specifying a range for the `cookTime`, `prepTime`, and `totalTime` properties in the [Recipe documentation](https://developers.google.com/search/docs/appearance/structured-data/recipe). Currently, the only supported method is an exact time; time ranges aren't supported. If you're currently specifying a time range and you'd like Google to better understand your time values, we recommend updating that value in your structured data to a single value (for example, `"cookTime": "PT30M"`).

