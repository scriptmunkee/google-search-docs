---
title: "Search documentation updates 2023"
source: https://developers.google.com/search/updates
section: Documentation changelog
google_last_updated: 2026-12-11
retrieved: 2026-12-28
---

# Search documentation updates 2023

## 2023 updates

### December 2023

- **December 19** : Further clarified how Google handles sites with a high proportion of non-consensual explicit imagery in our [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) and [ranking systems guide](https://developers.google.com/search/docs/ranking/ranking-systems-guide).
- **December 18** : Added transcript of [December 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/december).
- **December 14** : Updated the [Discussion Forum](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum) and [Q\&A page](https://developers.google.com/search/docs/appearance/structured-data/qapage) documentation to explicitly clarify that author URLs are recommended.
- **December 13** : Updated the [Organization](https://developers.google.com/search/docs/appearance/structured-data/organization) documentation to explain that `telephone` and `email` can be specified at the Organization level besides `contactPoint`.
- **December 12** : Added information about [course info](https://developers.google.com/search/docs/appearance/structured-data/course-info#feature-availability) availability.
- **December 4** : Added [vacation rental structured data](https://developers.google.com/search/docs/appearance/structured-data/vacation-rental) documentation.
- **December 1** : Removed mentions of the Mobile Friendly Test and the Mobile Usability report throughout our documentation, [as they are going away](https://developers.google.com/search/blog/2023/04/page-experience-in-search#search-console-reports).

### November 2023

- **November 29** : Add new [Organization](https://developers.google.com/search/docs/appearance/structured-data/organization) documentation, which merges the Logo documentation and includes more organizational information (such as contact info, legal name, and business identifiers).
- **November 27** : Added [profile page structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/profile-page), [discussion forum structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum), and expanded recommendations for [Q\&A page structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/qapage).
- **November 15** :
  - Added documentation for [Notes and your website](https://developers.google.com/search/docs/appearance/notes-and-your-website).
  - Added [course info structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/course-info).
  - Added a best practice about [avoiding flight prices in title links](https://developers.google.com/search/docs/appearance/title-link#flight-pages), as Google is less likely to show this information when generating title links for flight pages.
- **November 14** : Since we received many questions about the Google Safety crawler over the past year, added it to the [list of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#special-case-crawlers).
- **November 8** : Updated the [reviews system documentation](https://developers.google.com/search/docs/ranking/reviews-system) to explain that this system is being improved at a regular and ongoing pace.
- **November 1** : Added a recommendation to include time and timezone information in [Video structured data](https://developers.google.com/search/docs/appearance/structured-data/video).

### October 2023

- **October 18** :
  - Added a reference to the Rich Results Test in the [Subscription and paywalled structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content#example), as this data type is now supported in the testing tool. Also added a [Generative AI in Search considerations](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content#gen-ai) section. Added information about SGE (Search Generative Experience) to the [Robots meta tag, `data-nosnippet`, and X-Robots-Tag specifications page](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) for the [`nosnippet`](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#nosnippet) and [`max-snippet`](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#max-snippet) rules.
  - Clarified in the [favicon documentation](https://developers.google.com/search/docs/appearance/favicon-in-search) that both the favicon file and the home page of the site must be allowed for crawling by Googlebot-Image and Googlebot respectively. Also removed information about the Google Favicon HTTP `user-agent` string throughout our documentation, as this is no longer used. The removal of the HTTP `user-agent` string means no changes for site owners. Google Favicon depended on the `Googlebot-Image` and `Googlebot` robots.txt user agent tokens, which remain supported.
- **October 17** :
  - Added a reminder to provide the timezone in [Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) and clarified what happens if a timezone isn't provided.
  - Added mention about [Googlebot's timezone, which is PST](https://developers.google.com/search/docs/crawling-indexing/googlebot).
- **October 16** : Added [vehicle listing structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/vehicle-listing).
- **October 13** : Removed the host group visual element from the [Visual Elements gallery](https://developers.google.com/search/docs/appearance/visual-elements-gallery), as it no longer appears in Google Search results.

### September 2023

- **September 29** : Added more explanation about [why Discover traffic may change over time](https://developers.google.com/search/docs/appearance/google-discover#traffic-changes).
- **September 28** : Added a new user agent token, [`Google-Extended`](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-extended), which acts as a new control that web publishers can use to manage whether their sites help improve Bard and Vertex AI generative APIs, including future generations of models that power those products.
- **September 27** : Clarified how Google handles sites with a high proportion of CSAM content in our [spam policies](https://developers.google.com/search/docs/essentials/spam-policies#legal-removals) and [ranking systems guide](https://developers.google.com/search/docs/ranking/ranking-systems-guide#removals).
- **September 26** :
  - Revamped two previously published blog posts into new documentation pages with tips to [debug drops in search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) and [improve SEO with a Search Console bubble chart](https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis).
  - Merged two introductory Search Console articles into [one starter guide](https://developers.google.com/search/docs/monitor-debug/search-console-start).
- **September 22** : Clarified in the [developer's guide](https://developers.google.com/search/docs/fundamentals/get-started-developers) that Google Search currently may not index content inside CSS content properties as that isn't part of the DOM.
- **September 14** :
  - Added new guidance about [hosting third-party content](https://developers.google.com/search/updates/helpful-content-update#hosting-third-party-content) and more explanation on [what to do after a helpful content system update](https://developers.google.com/search/updates/helpful-content-update#what-to-do) (perhaps you don't need to do anything, or perhaps self-assess your content).
  - Added new points about [removing content or changing dates](https://developers.google.com/search/docs/fundamentals/creating-helpful-content#changing-dates) to the help page on how to create helpful, reliable people-first content.
  - Removed the [How-to rich result case study](https://developers.google.com/search/case-studies/stylecraze-case-study), as [this feature is deprecated](https://developers.google.com/search/blog/2023/08/howto-faq-changes).
  - Removed the [How-to structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/how-to), as this rich result is no longer shown in search results, on both desktop and mobile devices. [Read more in the blog post](https://developers.google.com/search/blog/2023/08/howto-faq-changes).
  - Updated the [FAQ structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage) to state that the feature is only shown for well-known, authoritative government and health websites.
- **September 11** : Fixed a typo in the user-agent string of the [Google-InspectionTool](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#google-inspectiontool) common crawler.
- **September 7** : Updated the [feature availability section](https://developers.google.com/search/docs/appearance/site-names#availability) in the site names documentation, as [site names are now available](https://developers.google.com/search/blog/2023/09/site-names-global-rollout) in all languages where Google Search is available.
- **September 6** : Added transcript of [September 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/september).

### August 2023

- **August 24** : Added CSV to [the list of indexable file types](https://developers.google.com/search/docs/crawling-indexing/indexable-file-types).
- **August 15** : Clarified that we only support standard schema.org enumeration values for [local business opening hours](https://developers.google.com/search/docs/appearance/structured-data/local-business#dayofweek), and these values must be in English per the schema.org specification.
- **August 9** : Added transcript of [August 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/august).
- **August 2** :
  - Removed unneeded mention of `"@id"` in the [site names](https://developers.google.com/search/docs/appearance/site-names) documentation.
  - Clarified in the [local business structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/local-business) that the `review` and `aggregateRating` properties are only recommended for sites that capture reviews about other local businesses. This is not new information; see the [guidelines about self-serving reviews](https://developers.google.com/search/docs/advanced/structured-data/review-snippet#self-serving) and [the update on our blog post from 2019](https://developers.google.com/search/blog/2019/09/making-review-rich-results-more-helpful#updated).

### July 2023

- **July 28** : Added new sections to the site name documentation: [what to do if your preferred site name isn't selected](https://developers.google.com/search/docs/appearance/site-names#troubleshooting), guidance around [choosing an alternative name](https://developers.google.com/search/docs/appearance/site-names#choosing-site-name), and information about a [known issue](https://developers.google.com/search/docs/appearance/site-names#known-issue). Site names are now available on both desktop and mobile devices.
- **July 20** : Based on user feedback, we clarified [what characters Google Search supports in URLs](https://developers.google.com/search/docs/crawling-indexing/url-structure).
- **July 19** : Added a new case study about [how video SEO features helped three global publishers reach their audiences](https://developers.google.com/search/case-studies/cross-regional-video-seo-case-study).
- **July 18** : Removed the `related:` operator from the [search operators documentation](https://developers.google.com/search/docs/monitor-debug/search-operators), as it's no longer supported.
- **July 11** : Added transcript of [July 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/july).

### June 2023

- **June 13** : Added examples of how to handle derivatives, integrals, and limits in the `potentialAction.mathExpression-input` field in the [`MathSolver` documentation](https://developers.google.com/search/docs/appearance/structured-data/math-solvers#math-expression-input).
- **June 7** : Added transcript of [June 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/june).

### May 2023

- **May 30** : Added `.ai` to the [list of TLDs that Google Search treats as a global TLD (gTLD)](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites#generic-domains).
- **May 26** : Added a [recommendation for adult sites with age gate interstitials](https://developers.google.com/search/docs/crawling-indexing/safesearch#agegates).
- **May 24** :
  - Updated the [list of countries](https://developers.google.com/search/docs/appearance/structured-data/event#region-availability) where the events search experience is launched to only include those where users can see that experience. The previous list also included regions where users could see events in Knowledge Panels.
  - In November 2020 we accidentally updated the [Google Read Aloud user agent string](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#google-read-aloud) in our documentation, replacing the `+https://support.google.com/webmasters/answer/1061943` crawler documentation URL with `+https://developers.google.com/search/docs/advanced/crawling/overview-google-crawlers`. We reverted that change.
- **May 22** : Updated our documentation on [site names](https://developers.google.com/search/docs/appearance/site-names) to mention subdomains.
- **May 17** :
  - Updated the [translated results documentation](https://developers.google.com/search/docs/appearance/translated-results) to include the following languages: Bengali, English, French, German, Marathi, Portuguese, Spanish, Tamil, Telugu.
  - Added a new crawler, [Google-InspectionTool](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#google-inspectiontool) to the list of Google crawlers.
- **May 10** :
  - Added a new recommendation for [Digital Source Type](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata#digital-source-type) to the Image Metadata documentation.
  - Added a banner to pages about Core Web Vitals for informing about [Interaction to Next Paint (INP)](https://developers.google.com/search/blog/2023/05/introducing-inp) as a replacement for FID in March 2024.
- **May 4** :
  - Moved the [video `description` property](https://developers.google.com/search/docs/appearance/structured-data/video#description-property) to the recommended table, as [it's no longer required](https://support.google.com/webmasters/answer/6211453#rich_result_reports).
  - Added transcript of [May 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/may).
- **May 2** : Updated our [documentation about canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting#syndicated-content) with explicit recommendations for syndicated content.

### April 2023

- **April 28** : Removed the opt out section from [Education Q\&A](https://developers.google.com/search/docs/appearance/structured-data/education-qa) structured data documentation.
- **April 26** : Increased the maximum number of return countries (`applicableCountry`) from 25 to 50 in the [return policy information](https://developers.google.com/search/docs/appearance/structured-data/product#merchant-listings_merchant-return-policy) in the Product structured data documentation.
- **April 24** : Reorganized the page about [Google's crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers) so the user agents are now in logical clusters based on their capabilities and triggers.
- **April 21** : Added more information about the [different crawlers Google uses](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot), along with the JSON formatted list of IP addresses the different crawlers use.
- **April 20** : Added a new generic crawler, `GoogleOther`, to the [list of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleother).
- **April 19** : Updated the [guidance on
  creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) to include page experience, revised the [page
  experience help page](https://developers.google.com/search/docs/appearance/page-experience), partially moving content to a new [Core Web Vitals page](https://developers.google.com/search/docs/appearance/core-web-vitals).
- **April 17** : Added [return policy information](https://developers.google.com/search/docs/appearance/structured-data/product#merchant-listings_merchant-return-policy) to the Product structured data documentation.
- **April 12** : Added transcript of [April 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/april).
- **April 3** : Updated the eligibility criteria for the [package tracking documentation](https://developers.google.com/search/docs/appearance/package-tracking) Early Adoption Program to focus on India, Japan, and Brazil.

### March 2023

- **March 17** : We further clarified that the [15MB fetch size limit](https://developers.google.com/search/docs/crawling-indexing/googlebot) applies to each fetch of the individual subresources referenced in the HTML as well (in particular, JavaScript and CSS files).
- **March 13** :
  - Updated the User Agent string for [AdsBot Mobile Web Android](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers). If you hardcoded the old value in your code, update the string to avoid potential bugs.
  - Added an overview page for the [Google SEO Office Hours](https://developers.google.com/search/help/office-hours).
- **March 9** : Added transcript of [March 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/march).
- **March 2** : Removed South Korea from the [available regions](https://developers.google.com/search/docs/appearance/structured-data/job-posting#region-availability) for the job search experience on Google.

### February 2023

- **February 23** : Removed the hosting location requirement from the [favicon documentation](https://developers.google.com/search/docs/appearance/favicon-in-search); you don't need to host the favicon in the same domain in order to be eligible for a favicon in Google Search results.
- **February 22** : Clarified that Discover uses many of the same signals as Search, in both the [Discover documentation](https://developers.google.com/search/docs/appearance/google-discover) and the [helpful content system page](https://developers.google.com/search/updates/helpful-content-update).
- **February 15** : Added new [best practices for links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).
- **February 13** :
  - Simplified the wording in the [Policy circumvention section](https://developers.google.com/search/docs/essentials/spam-policies#policy-circumvention) of our spam policies based on user feedback.
  - Based on user feedback, we revamped our [documentation about sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). Notably, we reduced duplication between [the sitemaps protocol](https://sitemaps.org/) and our documentation, added more examples to our documentation about sitemap extensions, and added a new document about how to [combine sitemap extensions](https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions).
- **February 10** : Added the [`GoogleProducer` user agent](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleproducer) to the list of Google crawlers (this is not a new user agent; this is a documentation update only).
- **February 8** : Added new guidance about [thinking in terms of "Who, How, and Why"](https://developers.google.com/search/docs/fundamentals/creating-helpful-content#ask-who-how-why) in relation to how content is produced.
- **February 3** : Clarified why [JSON-LD is recommended for structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#supported-formats): it's because it's generally the easiest for website owners to implement and maintain. All 3 supported formats are equally fine for Google, as long as they are valid and implemented properly per the feature's documentation.
- **February 2** : Refreshed our documentation about canonicalization. To better help site owners, the original documentation is split in three distinct sections:
  1. [What is URL canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization).
  2. [How to specify a canonical with `rel="canonical"` and other methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
  3. [Fix canonicalization issues](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting).
- **February 1** : Added a new section for [Authors on the Google Search Central Blog](https://developers.google.com/search/blog/authors).

### January 2023

- **January 31** : Added transcript of [January 2023 Google SEO Office Hours](https://developers.google.com/search/help/office-hours/2023/january).
- **January 25** : Added a new case study about [how Vimeo improved Video SEO at scale for their customers](https://developers.google.com/search/case-studies/vimeo-case-study) by using the `indexifembedded` rule combined with `noindex` and adding structured data.
- **January 23** :
  - Added guidance about what to include in the [RSS feed for the Follow feature in Google Discover](https://developers.google.com/search/docs/appearance/google-discover#feed-guidelines): the `<title>` element and your per item `<link>` elements.
  - Updated the [Images best practices](https://developers.google.com/search/docs/appearance/google-images) to clarify that [Google parses `<img>` elements](https://developers.google.com/search/docs/appearance/google-images#semantic-html) (even when they're enclosed in other elements such as `<picture>` elements) when indexing images. Also updated the alt text and filenames in the examples to be more descriptive.
- **January 6** : Clarified that `www` and `m` prefixes for domain names are generally considered as root domain names for [Site Names in Google Search](https://developers.google.com/search/docs/appearance/site-names).
- **January 5** : Added information about the `If-Modified-Since` request header to our [documentation about managing crawl budget](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#if-modified-since).
- **January 3** : Removed the 110 character limit for the `headline` property in the [Article structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/article#article-types). There's no hard character limit; instead, we recommend that you write concise titles as long titles may be truncated on some devices.

