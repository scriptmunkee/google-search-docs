---
title: "Search documentation updates 2025"
source: https://developers.google.com/search/updates
section: Documentation changelog
google_last_updated: 2026-12-11
retrieved: 2026-12-28
---

# Search documentation updates 2025

## 2025 updates

### December 2025

December 18
:

    ### Clarifying JavaScript execution on non-200 HTTP status codes

    **What** : We added a note on [how Googlebot processes JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#how-googlebot-processes-javascript).

    **Why** : While pages with a `200` HTTP status code are sent to rendering, this might not be the case for pages with a non-`200` HTTP status code.

:

    ### Migrating more crawling documentation to a new location

    **What** : Migrated the following documentation to
    [Google's crawling infrastructure site](https://developers.google.com/crawling). The functionality hasn't changed,
    only the location of the documentation and some minor wording changes to clarify that some
    guidance applies to both Google Search and other Google products.

    - [Managing crawling of faceted navigation URLs](https://developers.google.com/crawling/docs/faceted-navigation)
    - [Optimize your crawl budget](https://developers.google.com/crawling/docs/crawl-budget)
    - [How HTTP status codes affect Google's crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)
    - [Debug DNS and network errors](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)

    **Why**: This documentation is more relevant to many Google products that use Google's crawlers,
    not just Search.

December 17
:

    ### Clarifying canonicalization best practices for JavaScript

    **What** : We added a section on [canonicalization best practices for JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#canonicalization)
    to our [JavaScript documentation](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) and the [best practices for consolidation of duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidation-of-duplicate-urls#best-practices).

    **Why**: Canonicalization happens before and after rendering, so it's important to make the canonical URL as clear as possible. With JavaScript, this means setting the canonical URL to the same URL as in the original HTML or if that isn't possible, to leave the canonical URL out of the original HTML.

December 15
:

    ### Clarifying noindex and JavaScript

    **What** : Clarified in our [JavaScript documentation](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
    how Google's crawler handles `noindex` tags in pages that use JavaScript.

    **Why** : While Google may be able to render a page that uses JavaScript, the behavior
    of this is not well defined and might change. If there's a possibility that you *do*
    want the page indexed, don't use a `noindex` tag in the original page code.

December 9
:

    ### Adding a section on smaller core updates

    **What** : Added information to the [core updates documentation](https://developers.google.com/search/docs/ranking/core-updates#how-long)
    about how Google continually makes updates to our search algorithms (including smaller core updates),
    and how that can affect your website.

    **Why**: To clarify that site owners that make content improvements can see a rise in position in Google Search results without
    having to wait for the next major core update.

### November 2025

November 20
:

    ### Migrating Google's crawling documentation to a new location

    **What** : Migrated the following crawling documentation to a new location,
    [Google's crawling infrastructure documentation](https://developers.google.com/crawling)
    (the content hasn't changed, only the location). Notable moves include:

    - [Overview of Google crawlers and fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers)
    - [Verify requests from Google crawlers and fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests)
    - [Reduce the Google crawl rate](https://developers.google.com/crawling/docs/crawlers-fetchers/reduce-crawl-rate)
    - [Google common crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)
    - [How Google interprets the robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)

    To subscribe to updates about Google's crawling infrastructure,
    add the [URL of the new changelog page](https://developers.google.com/crawling/docs/changelog) to your
    [feed reader](https://en.wikipedia.org/wiki/Comparison_of_feed_aggregators),
    or add the feed URL directly:
    `https://developers.google.com/crawling/docs/changelog/crawling_docs_updates.rss`.

    **Why**: Google's crawling infrastructure is shared across a variety of Google products beyond Search,
    including Google Shopping, News, Gemini, AdSense, and more. The new site
    is a more logical home for this documentation and makes it easier to document new features
    and updates that are relevant to all of these products.

November 19
:

    ### Removing guidance on the Follow feature in Discover

    **What** : Removed guidance on the [Follow feature](https://blog.chromium.org/2021/05/an-experiment-in-helping-users-and-web.html)
    from [Google Discover documentation](https://developers.google.com/search/docs/appearance/google-discover).

    **Why**: The Follow feature is no longer shown in Google Discover.

November 12
:

    ### Clarifying nesting in reviews and aggregate ratings

    **What** : Clarified the [review snippet documentation](https://developers.google.com/search/docs/appearance/structured-data/review-snippet#technical-guidelines) to explain that site owners
    should avoid using multiple ways of indicating what's being reviewed.

    **Why**: To prevent ambiguity and make sure Google can better interpret your review and aggregate rating structured data.

:

    ### Adding a new user-triggered fetcher

    **What** : We added the
    [`Google-Pinpoint`](https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers#google-pinpoint)
    fetcher to the list of user-triggered fetchers.

    **Why** : The `Google-Pinpoint` fetcher is used by the Pinpoint research tool.

:

    ### Launching new merchant shipping policies documentation

    **What** : Added documentation for [shipping policies](https://developers.google.com/search/docs/appearance/structured-data/shipping-policy).

    **Why**: We now support merchant-level shipping policy markup in Search.

November 5
:

    ### Removing and clarifying documentation for some structured data types

    **What** : Added a deprecation notice to the [practice problem](https://developers.google.com/search/docs/appearance/structured-data/practice-problems)
    documentation. Starting in January 2026, we'll also be removing support for that feature
    in Search Console rich result reporting, the Rich Result Test, and the
    [list of Search appearance filters](https://support.google.com/webmasters/answer/7576553#by_search_appearance&zippy=%2Csearch-appearance).
    The [Search Console API](https://developers.google.com/webmaster-tools) will continue to support the
    practice problem type through January 2026.

    Clarified that [Dataset structured data](https://developers.google.com/search/docs/appearance/structured-data/dataset)
    is only used by [Dataset Search](https://toolbox.google.com/datasetsearch/),
    and not Google Search. Removed the deprecation banner from
    [Book actions documentation](https://developers.google.com/search/docs/appearance/structured-data/book),
    as there's still a feature using the markup in Google Search.

    **Why** : As part of our [ongoing efforts to simplify the search results page](https://developers.google.com/search/blog/2025/11/update-on-our-efforts),
    we are phasing out the practice problem and dataset structured data types from Google
    Search results.

November 3
:

    ### Adding a new user-triggered fetcher

    **What** : Based on feedback, we added the
    [`Google-CWS`](https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers#google-cws)
    fetcher to the list of user-triggered fetchers.

### October 2025

October 15
:

    ### Update the list of Google products that use the Read Aloud service

    **What** : Update the documentation on [Google Read Aloud](https://developers.google.com/search/docs/crawling-indexing/read-aloud-user-agent) with an updated list of Google products that use the Read Aloud service.

    **Why**: Other Google products can now use the Google Read Aloud service.

October 9
:

    ### Adding `Google-NotebookLM` to the list of user-triggered fetchers

    **What** : Based on feedback, we added
    [`Google-NotebookLM`](https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers#notebooklm)
    to the list of user-triggered fetchers.

### September 2025

September 9
:

    ### Removing documentation for some deprecated structured data types

    **What** : Removed documentation for the following structured data types:
    [course info](https://developers.google.com/search/docs/appearance/structured-data/course-info),
    [estimated salary](https://developers.google.com/search/docs/appearance/structured-data/estimated-salary),
    [learning video](https://developers.google.com/search/docs/appearance/structured-data/learning-video),
    [special announcement](https://developers.google.com/search/docs/appearance/structured-data/special-announcement),
    and
    [vehicle listing](https://developers.google.com/search/docs/appearance/structured-data/vehicle-listing).

    **Why** : These structured data types are no longer shown in Google Search results. Learn
    more about this change in our [blog post](https://developers.google.com/search/blog/2025/06/simplifying-search-results).

### August 2025

August 28
:

    ### Adding guidance for JavaScript-based paywalls

    **What** : Added new guidance on [JavaScript-based paywall considerations](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript#paywall).

    **Why**: To help sites understand challenges with the JavaScript-based paywall design
    pattern, as it makes it difficult for Google to automatically determine which content is
    paywalled and which isn't.

    ### Expanding the structured data carousels (beta) feature to South Africa

    **What** : Updated the [structured data carousels (beta) documentation](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta#availability)
    to include South Africa.

    **Why**: The feature is available in South Africa.

### July 2025

July 11
:

    ### Updated documentation related to merchant return policies and loyalty programs

    **What** : Updated [merchant return policy](https://developers.google.com/search/docs/appearance/structured-data/return-policy) documentation and
    [merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#returns) documentation to
    clarify that (1) offer-level return policies only support a subset of organization-level return policies, and (2)
    merchant-level return policies must be defined under `Organization` markup.

    Updated [loyalty program](https://developers.google.com/search/docs/appearance/structured-data/loyalty-program) documentation and
    [merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#unit-price-specification-properties) documentation
    to clarify that (1) loyalty program information needs to be defined separately from offer-level loyalty benefits (price and points)
    under `Organization` markup on a separate page or on Merchant Center, and (2) shipping and returns loyalty benefits are
    not supported by Google at the moment.

    **Why**: Removing unclarities in the documentation and examples.

July 1
:

    ### Updating the Google Read Aloud user agent

    **What** : Updated [Google Read Aloud user agent](https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers)
    in HTTP requests with newer browser versions.

    **Why**: To accommodate sites which don't support old browser versions.

### June 2025

June 18
:

    ### Revamped the URL structure documentation

    **What** : Reorganized the [URL structure documentation](https://developers.google.com/search/docs/crawling-indexing/url-structure)
    so it has a clearer flow and is easier to navigate, with added examples based on real-world URLs we've encountered.

    **Why**: Every now and then, we revisit our documentation and look for ways to make it
    better. This is a docs-only change, no change in behavior.

June 17
:

    ### Adding feature availability information for loyalty program structured data

    **What** : Added a section on feature availability to the
    [loyalty program documentation](https://developers.google.com/search/docs/appearance/structured-data/loyalty-program#feature-availability).

    **Why**: The feature is available in Australia, Brazil, Canada,
    France, Germany, Mexico, the UK, and the US, on both desktop and mobile.

June 16
:

    ### AI Mode is now counting towards totals in Search Console

    **What** : Updated the [AI feature documentation](https://developers.google.com/search/docs/appearance/ai-features)
    to point to the [section about how AI Mode is counted](https://support.google.com/webmasters/answer/7042828#ai-mode&zippy=%2Ct%2Cai-mode)
    towards the overall search traffic in Search Console.

    **Why**: Data from AI Mode is now counting towards the totals in the Search Console
    Performance report.

June 12
:

    ### Retiring a few structured data features

    **What** : Added banners to a few structured data features to indicate upcoming changes: [book actions](https://developers.google.com/search/docs/appearance/structured-data/book),
    [course info](https://developers.google.com/search/docs/appearance/structured-data/course-info),
    [estimated salary](https://developers.google.com/search/docs/appearance/structured-data/estimated-salary),
    [`ClaimReview`](https://developers.google.com/search/docs/appearance/structured-data/factcheck),
    [learning video](https://developers.google.com/search/docs/appearance/structured-data/learning-video),
    [special announcement](https://developers.google.com/search/docs/appearance/structured-data/special-announcement),
    and
    [vehicle listing](https://developers.google.com/search/docs/appearance/structured-data/vehicle-listing).

    **Why** : As part of our ongoing efforts to simplify the Google Search results page, we
    will be phasing out support for a few structured data features in Search. Learn more in our
    [blog post](https://developers.google.com/search/blog/2025/06/simplifying-search-results).

June 11
:

    ### Spring cleaning in our multilingual documentation

    **What** : Removed a section from our [multilingual documentation](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
    about using robots.txt to block all automatically translated pages.

    **Why** : To align with our [spam policy update in March 2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies#scaled-content).
    This is a docs-only change, no change in behavior.

June 10
:

    ### Launching new merchant return policies and loyalty program documentation

    **What** : Added documentation for [loyalty programs](https://developers.google.com/search/docs/appearance/structured-data/loyalty-program)
    and migrated the [merchant return policy documentation](https://developers.google.com/search/docs/appearance/structured-data/return-policy)
    to a separate page.

    **Why** : We now support loyalty program markup in Search. We migrated merchant return
    policies from the [`Organization`](https://developers.google.com/search/docs/appearance/structured-data/organization) documentation
    to a [new dedicated document](https://developers.google.com/search/docs/appearance/structured-data/return-policy)
    to make it easier to find return policy guidance.

June 5
:

    ### Updating our guidance for event structured data

    **What** : Added more examples of eliglible and illegible events to the
    [events documentation](https://developers.google.com/search/docs/appearance/structured-data/event#content-guidelines).
    Also removed the online event properties.

    **Why**: To be eligible for the event experience on Google, events must be bookable by
    the general public and held at a physical location.

:

    ### Clarifying the use of the `image` property for recipes

    **What** : Clarified that the [`image` property in `Recipe` structured data](https://developers.google.com/search/docs/appearance/structured-data/recipe#image)
    doesn't influence the image that's chosen as a [text result image](https://developers.google.com/search/docs/appearance/visual-elements-gallery#text-result-image).

    **Why** : The `image` property in `Recipe` markup is only used for recipe rich
    results, not for text result images.

June 4
:

    ### Revamping our SafeSearch documentation

    **What** : Revamped our [documentation for sites with explicit content](https://developers.google.com/search/docs/specialty/explicit/guidelines)
    to make sure our guidance is up-to-date with Google Search policies and algorithmic protections.
    Among other updates, we introduced best practices for [moderating content and eliminating CSAM and non-consensual content](https://developers.google.com/search/docs/specialty/explicit/guidelines#prevent-user-generated-harmful-content),
    expanded documentation for [sharing video bytes](https://developers.google.com/search/docs/specialty/explicit/guidelines#allow-google-to-fetch),
    and added more guidance on
    [what to do if your site is incorrectly flagged as explicit](https://developers.google.com/search/docs/specialty/explicit/troubleshooting).

    **Why** : To better help site owners reach their target audience while respecting user
    preferences around explicit content and minimizing access to violative explicit content. Also, the
    troubleshooting section has been separated for more clarity. Finally, Google Search is updating
    the ranking algorithms to more strongly affect the sites that host explicit videos but don't
    [allow Googlebot to fetch those video files](https://developers.google.com/search/docs/specialty/explicit/guidelines#allow-google-to-fetch)
    (these sites may experience a significant drop in ranking, especially in Video mode).

### May 2025

May 21
:

    ### Adding documentation on AI features and using generative AI on your site

    **What** : Added new documentation on [AI features and your site](https://developers.google.com/search/docs/appearance/ai-features)
    and [Google Search's guidance on using generative AI content on your website](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content).
    Learn more in our
    [blog post on succeeding in Google's AI experiences on Search](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search).

:

    ### Expanding the structured data carousels (beta) feature to Turkey

    **What** : Updated the [structured data carousels (beta) documentation](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta#feature-availability)
    to include Turkey.

    **Why**: The feature is available in Turkey.

May 12
:

    ### Clarified best practices for shared images

    **What** : We updated the
    [Google Image SEO best practices](https://developers.google.com/search/docs/appearance/google-images)
    to clarify that URLs for images should be referenced consistently for easier crawling on larger websites.

### April 2025

April 25
:

    ### Updated the description of the Google-Extended product token

    **What** : Based on publisher feedback, we updated the [Google-Extended](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-extended)
    product token description to provide additional specificity and clarity.

:

    ### Correcting the description of the crawler preferences addressed to the `Googlebot-News` user agent

    **What** : Updated the
    [`Googlebot-News`](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#googlebot-news)
    user agent description.

    **Why** : The description for how crawling preferences addressed to
    `Googlebot-News` mistakenly stated that they'd affect the News tab on Google,
    which is not the case.

April 24
:

    ### Updating the merchant listing documentation on energy efficiency

    **What** : Updated the [merchant listing documentation](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)
    on energy efficiency. Specifically, removed the `EnergyConsumptionDetails`
    properties, added a note on backwards compatibility for developers that implemented the
    original markup, and added an alternative solution to the `certificationIdentification`
    property for merchants that don't have EPREL codes.

    **Why** : As [announced in October 2024](https://developers.google.com/search/updates#certifications), the `EnergyConsumptionDetails`
    type has been replaced with the more robust `Certification` type.

April 23
:

    ### Deprecating the special announcement feature

    **What** : Added a deprecation notice to the [special announcements documentation](https://developers.google.com/search/docs/appearance/structured-data/special-announcements).

    **Why**: This feature will be deprecated starting July 31, 2025.

April 11
:

    ### Updating the interest forms for structured data carousels (beta)

    **What** : Updated the [structured data carousels (beta) documentation](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta#feature-availability)
    to include the current interest forms and supported query types.

    **Why**: To reflect the current state of the feature and process for expressing interest.

April 1
:

    ### Expanding the education Q\&A carousel to Portuguese

    **What** : Updated the [education Q\&A documentation](https://developers.google.com/search/docs/appearance/structured-data/education-qa#feature-availability)
    to include Portuguese.

    **Why**: The education Q\&A carousel is available in Portuguese.

### March 2025

March 27
:

    ### Removing AI while browsing documentation

    **What** : Removed the AI while browsing feature from the
    [paywall documentation](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content).

    **Why**: The AI while browsing feature is no longer available.

March 17
:

    ### Expanding the education Q\&A carousel to more languages

    **What** : Updated the [education Q\&A documentation](https://developers.google.com/search/docs/appearance/structured-data/education-qa#feature-availability)
    to include Spanish and Vietnamese.

    **Why**: The education Q\&A carousel is available in more languages.

March 14
:

    ### Updating the return policy examples

    **What** : Added `returnPolicyCountry` to the return policy [examples](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing).

    **Why** : `returnPolicyCountry` is required for `MerchantReturnPolicy`.

March 7
:

    ### Removing page annotations documentation

    **What** : Removed the Page Annotations feature from the
    [control what you share with Google documentation](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share).

    **Why**: The Page Annotations feature is no longer available.

March 5
:

    ### Adding AI Mode to the robots `meta` tag documentation

    **What** : Added information about AI Mode to the
    [robots `meta` tags, `data-nosnippet`, and X-Robots-Tag specifications page](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag).

    **Why**: AI Mode is now available in Search Labs.

### February 2025

February 13
:

    ### Explaining how to encode various types of prices in structured data

    **What** : Added examples and instructions for using the `priceType` property
    and new beta `validForMemberTier` property to encode active prices, sale prices,
    strikethrough prices, and member prices in JSON-LD to the
    [Merchant listing structured data](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)
    guidelines.

    **Why** : To make it easier for merchants to specify complex pricing through structured
    data and bring parity with [price features in Merchant Center](https://support.google.com/merchants/answer/12922446).

February 6
:

    ### Adding documentation for using Google Analytics and Search Console data together

    **What** : Added new documentation about [using Search Console and Google Analytics data for SEO](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console).

    **Why**: Using Google Analytics and Search Console together can help you understand
    how people discover and experience your website, which can you make more informed
    decisions as you work on your site's SEO.

### January 2025

January 22
:

    ### Updating feature availability of breadcrumb markup

    **What** : Added a [feature availability](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb#availability)
    section to the breadcrumb documentation to state that they only appear on desktop search
    results, not mobile.

    **Why** : Because of how breadcrumbs get truncated on smaller screens, we've found this
    feature isn't as useful to people who are searching on mobile. Breadcrumbs will continue
    to appear on desktop search results. Learn more in our [blog post](https://developers.google.com/search/blog/2025/01/simplifying-breadcrumbs).

January 21
:

    ### Clarifying the site reputation abuse policy

    **What** : Updated the [site reputation abuse policy](https://developers.google.com/search/docs/essentials/spam-policies#site-reputation)
    to include guidance from our [blog post's FAQ on site reputation abuse](https://developers.google.com/search/blog/2024/11/site-reputation-abuse#faq).

    **Why**: To make it easier to find this guidance. These are editiorial changes only,
    no change in behavior.

January 15
:

    ### Adding a recommendation about accepting ratings and reviews

    **What** : Added a recommendation to our
    [review snippet documentation](https://developers.google.com/search/docs/appearance/structured-data/review-snippet#technical-guidelines).

    **Why**: We recommend implementing a setup that only accepts ratings and reviews that
    are accompanied by a review comment and author's name, as this approach can help your
    users understand the context for a given rating.

