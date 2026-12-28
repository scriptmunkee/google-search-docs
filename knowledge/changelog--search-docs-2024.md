---
title: "Search documentation updates 2024"
source: https://developers.google.com/search/updates
section: Documentation changelog
google_last_updated: 2026-12-11
retrieved: 2026-12-28
---

# Search documentation updates 2024

## 2024 updates

### December 2024

December 18
:

    ### Consolidating the robots.txt error handling documentation

    **What** : Consolidated
    [robots.txt error handling documentation](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt#http-status-codes)
    into a single spot.

    **Why** : We previously had information about robots.txt error handling in several places
    (specifically, [HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors#http-status-codes)
    and [Search Console documentation](https://support.google.com/webmasters/answer/6062598)),
    which lead to some confusion. This is a docs-only change, no change in behavior.

December 17
:

    ### Documentation for managing crawling of faceted navigation URLs

    **What** : Added new documentation about
    [crawling faceted navigation URLs](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation).

    **Why** : While the information was already
    [public in form of a blog post](https://developers.google.com/search/blog/2014/02/faceted-navigation-best-and-5-of-worst),
    it was never officially made into documentation.

December 9
:

    ### Documentation for cache control support of Google's crawlers

    **What** : Added a section about how Google's crawlers handle cache control headers in
    the
    [overview of Google's crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers).

    **Why**: While the information was already public in form of a blog post, it was never
    officially made into documentation.

### November 2024

November 29
:

    ### Removing sitelinks search box documentation

    **What** : Removed the sitelinks search box documentation and
    [archived the `nositelinkssearchbox` rule](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#nositelinkssearchbox).

    **Why** : The sitelinks search box feature is [no longer available in Google Search
    results](https://developers.google.com/search/blog/2024/10/sitelinks-search-box).

November 20
:

    ### Added information about opting out of the Page Annotations feature.

    **What** : Added information about [opting out of the Page Annotations feature](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share#page-insights)
    that's available on the iOS Google App.

    **Why**: The new Page Annotations feature was launched recently.

November 19
:

    ### Updated our [site
    reputation abuse policy](https://developers.google.com/search/docs/essentials/spam-policies#site-reputation)

    **What**: Updated language to make it clear that using third-party content on a site
    in an attempt to exploit the site's ranking signals is a violation of this policy ---
    regardless of whether there is first-party involvement or oversight of the content.

    **Why** : See our [blog post](https://developers.google.com/search/blog/2024/11/site-reputation-abuse)
    for more details on what changed and why.

:

    ### Updated our Guide to [Google
    Search ranking systems](https://developers.google.com/search/docs/ranking/ranking-systems-guide)

    **What** : Brought over and expanded language from
    [March 2024 blog
    post FAQ](https://developers.google.com/search/blog/2024/03/core-update-spam-policies#expandable-3) about site signals.

    **Why**: To make it easier for those interested to understand through our
    documentation that we have both page-level and site-wide signals used in ranking.

November 13
:

    ### Added information on how
    [C2PA
    metadata can appear in Search](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata#c2pa-metadata)

    **What**: Added information on how Google extracts C2PA metadata for use in Search.

    **Why**: Google Search now supports this metadata in the "About this image" feature.

November 1
:

    ### Added notice about links for large websites with differing mobile and desktop pages

    **What** : Added a best practice about making sure all links are present on the mobile version to the
    [crawl budget
    documentation.](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#updates)

    **Why**: For large websites with separate HTML on mobile and desktop versions,
    the discovery of new pages can be slower if the mobile version does not
    include all the links that are present on the desktop version.

### October 2024

October 24
:

    ### New documentation for Google Trends

    **What** : Added a page explaining
    [how to get started with Google Trends](https://developers.google.com/search/docs/monitor-debug/trends-start).

    **Why**: Google Trends can help you better understand how people find information on Google
    Search, which can help you to develop your content strategy and refine how you talk to your audience.

:

    ### Updating favicon size and aspect ratio requirements

    **What** : Updated the [favicon guidelines](https://developers.google.com/search/docs/appearance/favicon-in-search#guidelines)
    to state that favicons must have a 1:1 aspect ratio and be at least 8x8px in
    size, with a strong recommendation for using a higher resolution favicon of at least 48x48px.

    **Why**: To reflect the actual requirements for favicons.

October 23
:

    ### Clarifying URL parameter best practices

    **What** : Added a URL parameters best practice to the
    [URL structure documentation](https://developers.google.com/search/docs/crawling-indexing/url-structure).

    **Why** : To make it easier to find guidance about URL parameters, as it was
    previously only mentioned in the [faceted navigation blog post](https://developers.google.com/search/blog/2014/02/faceted-navigation-best-and-5-of-worst#worst-practices).

October 7
:

    ### Clarifying support for robots.txt fields

    **What** : Clarified that fields that aren't listed in our [robots.txt documentation](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt#syntax)
    aren't supported.

    **Why**: We sometimes get questions about fields that aren't explicitly listed as supported,
    and we want to make it clear that they aren't.

October 3
:

    ### Adding support for certifications

    **What** : Added `Certification` markup support for merchant listings in the [product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#certification-example).

    **Why** : Starting in April 2025, we're replacing the `EnergyConsumptionDetails` type with the more robust `Certification` type, as the new type supports more countries and a broader scope of certifications.

October 2
:

    ### Removing `noarchive`

    **What** : Moved the `noarchive` rule to a [historical reference section](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#history-corner)
    in the robots `meta` tag documentation.

    **Why** : The cached link feature is no longer available in Google Search results.
    You don't need to remove the `meta` tag, as other search engines and services may be using it.

October 1
:

    ### Clarifying dynamically-generated `Product` markup

    **What** : Added two best practices for handling structured data when optimizing for
    shopping results in our documentation on [product markup](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#technical-guidelines)
    and [generating structured data with JavaScript](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript).
    We recommend putting `Product` markup in the initial HTML for best results, and
    making sure that your server can handle increased traffic if you're generating `Product`
    markup with JavaScript.

    **Why**: To clarify that JavaScript-generated markup is supported for ecommerce sites, but
    there are some best practices to keep in mind.

### September 2024

September 25
:

    ### Spam policy clarifications

    **What** : Clarified some wording in our [spam policies for Google web search](https://developers.google.com/search/docs/essentials/spam-policies)
    to focus more on what web spam is and the tactics involved. Also integrated an
    [explanation of close involvement](https://developers.google.com/search/blog/2024/03/core-update-spam-policies#coupons)
    from our blog post for easier reference, and clarified that trying to circumvent our
    policies can also result in ranking lower or not at all.

    **Why**: We review and refresh our documentation periodically. This update is part of
    that process.

September 24
:

    ### Removing the `cache:` search operator documentation

    **What** : Removed the `cache:` search operator documentation.

    **Why** : The `cache:` search operator no longer works in Google Search.

September 23
:

    ### Adding support for sale pricing

    **What** : Added the `priceType` property to the
    [merchant listing documentation](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#pricetype).
    Also added new [sale pricing examples](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#sale-pricing-example).

    **Why** : To make it easier for merchants to specify sale pricing through structured
    data and bring parity with [price features in Merchant Center](https://support.google.com/merchants/answer/6324471).

September 17
:

    ### Migrated the JavaScript guidance for infinite scroll

    **What** : Migrated guidance from the blog post on infinite scroll to our
    [documentation for infinite scroll](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading#paginated-infinite-scroll).
    There is no change in the guidance.

    **Why**: To make it easier to find our recommendations on infinite scroll and make sure
    it's still up to date.

September 16
:

    ### Updating the HTTP user agent string of `GoogleProducer`

    **What** : Updated the URL in the `GoogleProducer` HTTP user agent string in
    the documentation for
    [Google's user-triggered fetchers](https://developers.google.com/search/docs/crawling-indexing/google-producer)
    to match the value used by the actual fetcher.

    **Why** : The HTTP user agent string used by `GoogleProducer` was recently
    updated and future fetches will use the new value.

:

    ### Adding content encoding information to the crawler documentation

    **What** : Added information about the content encodings (compressions) supported by
    [Google's crawlers and user-triggered fetchers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers).
    This is just documentation change, no change in behavior.

    **Why** : We realized we never actually documented the content encodings Google's
    crawlers support, even though we
    [blogged about it in the past](https://developers.google.com/search/blog/2008/03/first-date-with-googlebot-headers-and).

:

    ### Reorganizing the crawler documentation

    **What** : Reorganized the documentation for
    [Google's crawlers and user-triggered fetchers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers).
    We also added explicit notes about what product each crawler affects, and added a
    robots.txt snippet for each crawler to demonstrate how to use the user agent tokens.
    There were no meaningful changes to the content otherwise.

    **Why**: The documentation grew very long which limited our ability to extend the
    content about our crawlers and user-triggered fetchers.

September 11
:

    ### Clarifying Indexing API usage guidelines

    **What** : Clarified that [submissions to the Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart#get-started) are subject to spam detection.

    **Why**: Usage of the Indexing API is subject to spam detection, and attempts to exceed
    quotas may result in revoked access.

September 10
:

    ### Video markup accepts `ineligibleRegion`

    **What** : Added the [`ineligibleRegion` property](https://developers.google.com/search/docs/appearance/structured-data/video#ineligible-region)
    to the video structured data documentation.

    **Why** : Google accepts the `ineligibleRegion` property as another way to
    [restrict a video](https://developers.google.com/search/docs/appearance/video#restrict-structured-data).

September 4
:

    ### Clarifying quota and usage of the Indexing API

    **What** : Clarified that the [default quota](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing#quota)
    is for setting up the Indexing API, and how to
    [request approval and quota](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing#request-more-quota).
    Also corrected a documentation error for [DefaultRequestsPerMinutePerProject quota](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing#quota)
    (it's always been a 380 quota).

    **Why**: To better explain that the default quota is for initial setup and testing, and
    it requires additional approval for usage and resource provisioning.

### August 2024

August 30
:

    ### Adding support for AVIF

    **What** : Added AVIF to the list of [supported image formats](https://developers.google.com/search/docs/appearance/google-images#supported-image-formats).

    **Why** : [Google Search now supports AVIF](https://developers.google.com/search/blog/2024/08/happy-avifriday).

August 26
:

    ### Clarifying how organization markup is used

    **What** : Updated the [introduction for organization markup](https://developers.google.com/search/docs/appearance/structured-data/organization)
    to clarify how the markup is used in Google Search.

    **Why**: To better explain that some properties can influence which logo is shown,
    while others are used behind the scenes.

:

    ### Adding `og:title` to the list of title link sources

    **What** : Added `og:title` to the [list of title link sources](https://developers.google.com/search/docs/appearance/title-link#sources).

    **Why** : Google Search can use content within `og:title` `meta`
    tags to automatically generate title links.

August 23
:

    ### Improving the Video SEO documentation

    **What** : Overhauled the [video SEO best practices](https://developers.google.com/search/docs/appearance/video).
    Notably, we clarified the [video indexing criteria](https://developers.google.com/search/docs/appearance/video#indexing-criteria)
    and [technical requirements](https://developers.google.com/search/docs/appearance/video#help-google-find),
    added a new [watch page](https://developers.google.com/search/docs/appearance/video#watch-page) section, and
    expanded our examples.

    **Why**: Based on feedback submissions, we revisited our video SEO guidance to clarify
    what's eligible for a video result and how site owners can make it easier for Google to find
    their videos.

:

    ### Clarifying how profile page and discussion forum markup is used

    **What** : Updated how [profile page](https://developers.google.com/search/docs/appearance/structured-data/profile-page)
    and [discussion forum](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)
    markup is used in Google Search.

    **Why**: Perspectives was renamed to Forums in Google Search.

August 20
:

    ### Introducing the Google-CloudVertexBot crawler

    **What** : Added Google-CloudVertexBot to the [list of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#google-cloudvertexbot), a new crawler
    that crawls sites on the site owners' request when building
    [Vertex AI Agents](https://cloud.google.com/generative-ai-app-builder/docs/prepare-data#website).

    **Why**: The new crawler was introduced to help site owners identify the new crawler
    traffic.

August 15
:

    ### Improvements to the core updates documentation

    **What** : Restructured the [core updates documentation](https://developers.google.com/search/updates/core-updates)
    so it has clearer sections and includes information from other docs (such as [traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
    and the [self-assessment](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) guidance).
    Reduced duplication with the [helpful content FAQ](https://developers.google.com/search/help/helpful-content-faq)
    and redirected that page. Moved the [helpful content system section](https://developers.google.com/search/docs/ranking/ranking-systems-guide#helpful-content)
    to the archived section of the ranking systems guide.

    **Why** : To better help site owners assess a traffic drop and make improvements to their
    site. Also, the [helpful content system became part of core ranking systems](https://developers.google.com/search/blog/2024/03/core-update-spam-policies)
    (as we previously shared in March 2024).

:

    ### Clarifying how AI Overviews are logged in Search Console

    **What** : Clarified that [AI Overviews are counted and logged in Search Console](https://developers.google.com/search/docs/appearance/ai-overviews#sc-logging)
    in the Performance report. This is a documentation clarification on methodology only, and
    not a change in Search Console reports.

    **Why**: To confirm the methodology behind how clicks, impressions, and position are
    recorded for AI Overviews, just as we do for featured snippets, carousels, and other types
    of Search results.

August 9
:

    ### Removing Notes documentation

    **What**: Removed the documentation about Notes.

    **Why** : The Notes experiment is no longer available. If you [created a note](https://support.google.com/websearch/answer/13875847),
    your notes content is available to download using
    [Google Takeout](https://takeout.google.com/) through the
    end of August 2024.

### July 2024

July 31
:

    ### Geo Data Upload string and URL update

    **What** : Replaced the Geo Data Upload tool references in the [Get on Google documentation](https://developers.google.com/search/docs/fundamentals/get-on-google)
    with the Google Maps Content Partners resource.

    **Why**: The Geo Data Upload name and support pages are deprecated.

July 31
:

    ### Non-consensual fake imagery update

    **What** : Clarified how Google handles sites with a high proportion of
    sexually explicit non-consensual, fake imagery in our
    [spam policies](https://developers.google.com/search/docs/essentials/spam-policies#legal-removals) and
    [ranking systems guide](https://developers.google.com/search/docs/ranking/ranking-systems-guide#online-harassment-removals).

July 24
:

    ### Google Publisher Center user agent string update

    **What** : Changed the [Google Publisher Center user agent string](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleproducer)
    from `GoogleProducer; (+http://goo.gl/7y4SX)` to
    `GoogleProducer; (+https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleproducer)`.
    If you hardcoded the old value in your code, update the string to avoid potential bugs.

    **Why** :
    [goo.gl is going away](https://developers.googleblog.com/en/google-url-shortener-links-will-no-longer-be-available/).

July 19
:

    ### A note about Notes

    **What** : Added a note about the status of Notes to the
    [Notes](https://developers.google.com/search/docs/appearance/notes-and-your-website)
    documentation.

    **Why**: Notes is winding down at the end of July 2024.

July 11
:

    ### Adding more detail about shipping and return policy precedence

    **What** : Added Search Console shipping and return settings as an option and expanded on
    how precedence works in the
    [organization](https://developers.google.com/search/docs/appearance/structured-data/organization#precedence)
    and [merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#precedence)
    documentation.

    **Why** : [Search Console now supports shipping and return settings](https://developers.google.com/search/blog/2024/07/configure-shipping-and-returns-search-console),
    and we want to make it clearer how overriding works when combining various configurations.

July 10
:

    ### Expanding translated results to more languages

    **What** : Updated the [translated results documentation](https://developers.google.com/search/docs/appearance/translated-results)
    to include the following languages: Arabic, Gujarati, Korean, Persian, Thai, Turkish, Urdu, Vietnamese.

    **Why**: Translated results now support more languages.

July 9
:

    ### Supporting a new IPTC digital source type

    **What** : Added [`compositeWithTrainedAlgorithmicMedia`](https://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia)
    to the [IPTC photo metadata documentation](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata#iptc-photo-metadata).

    **Why** : Google can now extract the `compositeWithTrainedAlgorithmicMedia` IPTC NewsCode.

July 5
:

    ### Clarifying fragment URL guidance

    **What** : Clarified our guidance about fragment URLs in the
    [URL structure documentation](https://developers.google.com/search/docs/crawling-indexing/url-structure).

    **Why**: To make it easier to find the guideline about fragment URLs, as it was
    previously only mentioned in the JavaScript and mobile sites documentation.

### June 2024

June 21
:

    ### Clarifying return policy precedence

    **What** : Clarified in the [organization-level return policy documentation](https://developers.google.com/search/docs/appearance/structured-data/organization#merchant-return-policy-properties)
    that product-level return policy markup takes precedence over organization-level return policy markup.
    If you choose to use both markup (whether it's at the product- or organization-level, or both)
    and settings in Merchant Center, the Merchant Center return policy information
    takes precedence for any products submitted in your Merchant Center product feeds.

    **Why**: To address user feedback about which return policy method takes precedence.

June 20
:

    ### Marking up categories with many items for structured data carousels (beta)

    **What** : Added guidance on how to mark up categories with many items to the
    [structured data carousels (beta)](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta#guidelines).

    **Why**: We received a question through our feedback button about how to implement this
    markup for categories with many items, such as paginated content or infinite scroll.

June 12
:

    ### Clarifying `link` tag attributes

    **What** : Clarified in our
    [`hreflang` documentation](https://developers.google.com/search/docs/specialty/international/localized-versions)
    that `link` tags for denoting alternate versions of a page must not be combined
    in a single `link` tag.

    **Why**: While debugging a report from a site owner we noticed we don't have this
    quirk documented.

June 11
:

    ### Adding support for `Organization`-level return policies

    **What** : Added documentation on how to specify a general
    [return policy for an `Organization`](https://developers.google.com/search/docs/appearance/structured-data/organization#merchant-return-policy-properties)
    as a whole.

    **Why**: This makes it easier to define and maintain general return policies for an entire site.

:

    ### Removing home activity documentation

    **What** : Removed documentation on [home activity structured data](https://developers.google.com/search/docs/appearance/structured-data/home-activities).

    **Why**: The home activity feature no longer appears in Google Search results.

June 4
:

    ### Publishing a new video SEO case study

    **What** : Added a new case study about how
    [Vidio brought more locally relevant video-on-demand (VOD) content for Indonesian users through Google Search](https://developers.google.com/search/case-studies/vidio-case-study).

    **Why**: To show how adding video structured data and following best practices
    can improve video discoverability.

:

    ### Updating Discussion Forum guidelines

    **What** : Confirm that [`SocialMediaPosting` markup is also supported](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum#content-guidelines) and allow
    [only image or video in comments without text](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum#comment-content).

    **Why**: To more accurately reflect how the data ingestion
    for these features work and to remove noise in validation reports.

:

    ### Resolving the issue with site names and internal pages

    **What** : Removed the warning about the issue that was preventing new
    [site names](https://developers.google.com/search/docs/appearance/site-names)
    from propagating to internal pages.

    **Why**: The issue has been resolved. Keep in mind that it takes time for
    Google to recrawl and process the new information, including recrawling your internal pages.

### May 2024

May 23
:

    ### Adding `epub` to indexable file types

    **What** : Added EPUB to [the list of indexable file types](https://developers.google.com/search/docs/crawling-indexing/indexable-file-types).

    **Why**: Google Search now supports epub.

May 16
:

    ### Introducing the `GoogleOther-Image` and `GoogleOther-Video` crawlers

    **What** : Added two new crawlers,
    [GoogleOther-Image](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleother-image)
    and
    [GoogleOther-Video](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers#googleother-video),
    which are versions of GoogleOther optimized for fetching image and video bytes
    respectively. While at it, we also updated the list of user agent strings of GoogleOther
    to better reflect the most active user agent versions.

    **Why**: The new crawlers were launched to better support crawling of binary data that
    may be used for research and development.

May 14
:

    ### Introduced AI Overviews in the documentation

    **What** : Added a separate page for
    [AI
    Overviews and your website](https://developers.google.com/search/docs/appearance/ai-overviews),
    and updated the existing pages for
    [robots meta tags](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) and
    [subscription and
    paywalled content](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content) accordingly.

    **Why**: AI Overviews in Search are replacing Search Generative Experience.

May 1
:

    ### Restructuring the `Product` structured data documentation

    **What** : Reorganized the `Product` structured data documentation into three pages:
    [intro to product markup](https://developers.google.com/search/docs/appearance/structured-data/product),
    [product snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet), and
    [merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing).
    Added a new section about
    [deciding which markup to use](https://developers.google.com/search/docs/appearance/structured-data/product#decide).

    **Why**: The previous tabbed structure was difficult to navigate and find the property you
    were looking for.

### April 2024

April 26
:

    ### Improvements to the debugging traffic drops documentation

    **What** : Expanded on the effects of [algorithmic updates](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops#algo)
    and how to identify them. Simplified the section on policy and manual actions to be about
    spam issues.

    **Why**: To better help site owners identify reasons for a traffic drop.

April 25
:

    ### Exporting an additional range of Google fetcher IP addresses

    **What** :
    [Added an additional list of IP addresses](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot)
    for fetchers that are controlled by Google products, as opposed to, for example, a user controlled
    [Apps Script](https://developers.google.com/apps-script).
    The new list,
    [`user-triggered-fetchers-google.json`](https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers-google.json),
    contains IP ranges that have been in use for a long time.

    **Why**: It became technically possible to export the ranges.

:

    ### Removing the iOS variant of AdsBot Mobile Web

    **What** : Removing the iOS variant of AdsBot Mobile Web from the
    [list of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers).

    **Why**: Simplify maintenance of AdsBot.

April 24
:

    ### Adding definitions for favicon `rel` attribute values

    **What** : Added definitions for each supported `rel` attribute value in the
    [favicon documentation](https://developers.google.com/search/docs/appearance/favicon-in-search#implementation).

    **Why**: We got a question about which value to use for a favicon and if there's a difference.

April 17
:

    ### Removing video carousel (limited access) documentation

    **What** : Removed video carousel guidance from the
    [video structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/video).

    **Why**: We initially tested video carousel markup with a group of site owners, and ultimately
    found that it wasn't useful for the ecosystem at scale. You can leave the markup on your
    site so that search engines and other systems can better understand your web page.

April 16
:

    ### Clarifying image extraction source

    **What** : [Clarified](https://developers.google.com/search/docs/appearance/google-images) that images are
    only extracted from the `src` attribute of `img` tags.

    **Why**: While not a new change, we occasionally get questions about what HTML
    elements Google Search can extract images from.

April 11
:

    ### Clarifying the beta carousels feature

    **What** : Clarified that the [beta carousel feature](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta)
    is for sites that have a summary page that links out to other detail pages on their website.
    The markup must be on the summary page, and you don't need to add markup to the detail
    pages in order to be eligible for this feature.

    **Why**: Based on feedback and questions you submitted, we added more precise guidance on what
    use cases are supported and what page you need to add markup. This is a documentation
    update only; there's no material change in feature requirements or eligibility.

### March 2024

March 28
:

    ### Clarified our changelog entry regarding availability of Web Stories

    **What** : Clarified our [February 8 changelog entry](https://developers.google.com/search/updates#web-stories-availability)
    regarding the feature availability of Web Stories in Google Images.

    **Why** : Web Stories continue to appear in Google Images, just as other web content may
    appear, but Web Stories no longer appear with the Web Stories icon in Google Images. Also,
    a bug that was blocking Search Console reporting for these URLs in Google Images
    [is now resolved](https://support.google.com/webmasters/answer/6211453#zippy=%2Cperformance-reports-search-results-discover-google-news).

March 25
:

    ### Added 3D models for products

    **What** : We added new `3DModel` markup support for merchant listings in the [product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing#3d-model-example).

    **Why**: Sometimes 3D models appear on pages with multiple products and are not clearly connected with any of them. This markup lets site owners link a 3D model to a specific product.

March 12
:

    ### Clarified references to page experience and Core Web Vitals

    **What** : Clarified how we talk about page experience and Core Web Vitals in our documentation on
    [page experience](https://developers.google.com/search/docs/appearance/page-experience),
    [signed exchanges](https://developers.google.com/search/docs/appearance/signed-exchange)
    and [ecommerce pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading).
    Additionally updated to reflect that [INP](https://web.dev/articles/inp) is now a Core Web Vital.

    **Why** : [INP replaces FID as a Core Web Vital](https://web.dev/blog/inp-cwv-launch).

March 6
:

    ### Cleaning up recipe documentation

    **What** : Removed guided recipes from the
    [recipe structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta).

    **Why** : As this [Google Assistant feature was removed](https://blog.google/products/assistant/google-assistant-update-january-2024/),
    we're updating our recipe markup documentation to reflect that change. There's no change needed
    from site owners; all properties continue to be recommended for use in Google Search.

March 5
:

    ### New spam policies

    We added 3 new spam policies:
    [expired domain abuse](https://developers.google.com/search/docs/essentials/spam-policies#expired-domains),
    [scaled content abuse](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content),
    and
    [site reputation abuse](https://developers.google.com/search/docs/essentials/spam-policies#site-reputation).
    Also added a new [FAQ on helpful content](https://developers.google.com/search/help/helpful-content-faq).
    Check out [our blog post](https://developers.google.com/search/blog/2024/03/core-update-spam-policies) for
    more details on what changed and why.

:

    ### Generic Chrome version for Google StoreBot

    **What** : Updated the Google StoreBot user agent (in [Overview of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers))
    to use a placeholder version of Chrome. If you hardcoded the old value in your code,
    update it to ignore the version.

    **Why**: To make it easier for the Google Shopping team to maintain the StoreBot crawler.

### February 2024

February 29
:

    ### Adding new carousel documentation (beta)

    **What** : Added documentation for [structured data carousels (beta)](https://developers.google.com/search/docs/appearance/structured-data/carousels-beta).

    **Why**: To make it easier for site owners to add carousel markup for new query types,
    such as for travel, local, and shopping queries.

:

    ### Added opt out information for place entities in Page Insights

    **What** : Added information about how site owners can [opt out of display in the Place Entity feature](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share#page-insights)
    in Page Insights.

    **Why**: To make it easier for site owners to control how their content appears on Google.

February 20
:

    ### Added support for product variants

    **What** : Added new [product variant structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/product-variants).
    Also added a new `isVariantOf` property to the
    [product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/product)
    and clarified that Google [support product variants with distinct URLs](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites#how-google-understands-urls-for-product-variants).

    **Why**: To better support product variant scenarios for ecommerce sites. Since product
    variants can be a complex and important concept for ecommerce websites (especially for categories like
    apparel and electronics), we're providing more examples and guidance on how to add product
    variant structured data.

:

    ### Clarified return fees markup for products

    **What** : Clarified when to use `FreeReturn` versus
    `ReturnShippingFees` as value for
    `returnFees`
    for product returns in the [product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/product).

    **Why**: To better support more granular shipping and return fee scenarios.

February 15
:

    ### Clarifying the extraction of `rel="canonical"` annotations

    **What** : Clarified that
    [`rel="canonical"` annotations](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#use-rel=canonical-link-annotations)
    with certain attributes are not used for canonicalization.

    **Why** : The `rel="canonical"` annotations help Google determine which URL
    of a set of duplicates is the canonical. Adding certain attributes to the
    `link` element changes the meaning of the annotation to denote a different
    device or language version. This is a documentation change only; Google has always ignored
    these `rel="canonical"` annotations for canonicalization purposes.

February 9
:

    ### Clarifying the use of spaces in product SKUs

    **What** : Clarified what characters are allowed in product SKUs in
    the [Product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/product#merchant-listings_product).

    **Why** : To better explain why a `sku` value might be invalid in the Rich
    Results Test.

    ### Image removals documentation refresh

    **What** : Part of our ongoing efforts to keep our documentation accurate, we updated
    the documentation for [image removals](https://developers.google.com/search/docs/crawling-indexing/prevent-images-on-your-page)
    with more precise language, and addressed some documentation feedback.

    **Why**: We review and, if necessary, refresh our documentation periodically. This
    update is part of that process.

February 8
:

    ### Updated the availability of Web Stories

    **What** : Updated the [feature availability](https://developers.google.com/search/docs/appearance/enable-web-stories#feature-availability)
    of Web Stories.

    **Why**: To make sure our documentation aligns with how the feature appears in Google Search.
    Web Stories don't appear in Google Images with an icon anymore, and the grid view is now a carousel view in
    Search results.

    ### Updated the description of the Google-Extended product token

    **What** : With the name change of Bard to Gemini Apps, we clarified that Gemini Apps is
    affected by [Google-Extended](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-extended),
    and, based on publisher feedback, we specified that Google-Extended doesn't affect Google
    Search.

February 7
:

    ### Updated Dynamic Search Ad targets crawl frequency

    **What** : Updated the crawl frequency for Dynamic Search Ad targets in the [managing crawl budget guide](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget).

    **Why**: To reduce stress on sites, Dynamic Search Ads crawls now occur less frequently, 21 days instead of 14 days.

February 6
:

    ### Revisited JavaScript documentation

    **What** : Reviewed our guidance on [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [fixing Search-related JavaScript problems](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript), [lazy-loading content](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading) to remove outdated or unnecessary information. We updated our documentation on [dynamic rendering](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering) to clarify it's a deprecated workaround.

    **Why**: Feedback from you showed us there are opportunities to improve and clarify a few aspects. A few things, like dynamic rendering, have evolved in the past few years and our documentation now reflects these developments.

February 5
:

    ### A new case study

    **What** : Added a new case study about how
    [How Wix generated value for their users by integrating Google APIs](https://developers.google.com/search/case-studies/wix-case-study).

    **Why**: To explain how a CMS platform can integrate Google APIs directly into their UI,
    and what impact it had for their users.

February 2
:

    ### Revamping the SEO Starter Guide

    The [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) got a
    refresh: we removed outdated content, streamlined and simplified other parts, and added a few
    sections. Check out our [blog post](https://developers.google.com/search/blog/2024/02/ssg-gets-a-makeover)
    for more in-depth explanation on what we changed and why.

### January 2024

January 25
:

    ### Refreshing the Googlebot documentation

    **What** : Part of our ongoing efforts to keep our documentation accurate, we updated
    the documentation for [Googlebot](http://googlebot.com/)
    with more precise language. There was no actionable change to the documentation otherwise.

    **Why**: We review and, if necessary, refresh our documentation periodically. This
    update is part of that process.

January 10
:

    ### More accessible anchor texts

    **What**: Part of our ongoing efforts to make our documentation more accessible, we
    updated various anchor texts so they're more descriptive of the target page.

    **Why** : Depending on the settings of a screen reader, the user may be jumping from
    link to link on a page, thus each
    [anchor text on a page should be descriptive](https://www.mtu.edu/accessibility/training/web/link-text/),
    even without the surrounding context.

January 9
:

    ### Switching `@id` references to use hashtags

    **What** : Switch all structured data code examples that use in-page
    `@id` references to use hashtags instead. For example, the
    [clips example in our recipe documentation](https://developers.google.com/search/docs/appearance/structured-data/recipe#video-with-clips).

    **Why**: It's a schema best practice to use hashtags as resolvable in-page node identifiers in RDF, and
    we want our examples follow best practices. However, you don't need to change your
    existing IDs if you're still using in-page identifiers.

    ### Adding support for `suggestedAge` to `Product`

    **What** : Added support for the `suggestedAge` property as an alternative
    to `suggestedMaxAge` and `suggestedMinAge`. Clarified the
    list of possible values for age ranges in our
    [Product structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/product).

    **Why**: We want to make it easier and more flexible for people to specify age ranges
    for a product. Also, the previous wording was
    confusing and didn't map well to the Merchant Center documentation about product age ranges.

January 5
:

    ### Clarifying primary source of snippets

    **What** : Clarified in our
    [documentation about snippets](https://developers.google.com/search/docs/appearance/snippet) that the
    primary source of the snippet is the page content itself.

    **Why**: The previous wording incorrectly implied that structured data and the meta
    description HTML element are the primary sources for snippets.

