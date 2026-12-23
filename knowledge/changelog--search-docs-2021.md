---
title: "Search documentation updates 2021"
source: https://developers.google.com/search/updates
section: Documentation changelog
google_last_updated: 2026-12-11
retrieved: 2026-12-23
---

# Search documentation updates 2021

## 2021 updates

### December 2021

- **December 16** : Converted our old [blog post](https://developers.google.com/search/blog/2016/08/helping-users-easily-access-content-on) about intrusive interstitials into [guidelines](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials). There are no substantial changes compared to what we have in the blog post.
- **December 1** : Added [Write high quality product reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews) to bring together advice from several blog posts.

### November 2021

- **November 18** : Explained how to [opt out of Google Read Aloud](https://developers.google.com/search/docs/crawling-indexing/read-aloud-user-agent#prevent) and clarified the [crawling behavior of the user agent](https://developers.google.com/search/docs/crawling-indexing/read-aloud-user-agent#crawling).
- **November 17** :
  - Added an [interactive checklist](https://developers.google.com/search) that suggests readings based on the profile users select.
  - Added documentation about [translated
    results](https://developers.google.com/search/docs/appearance/translated-results) and how to [enable
    your ad network to work with translation-related Google Search features](https://developers.google.com/search/docs/appearance/ad-network-and-translation).
- **November 16** : Added a guideline about [logos and white backgrounds](https://developers.google.com/search/docs/appearance/structured-data/logo#logo-property).
- **November 10** :
  - Updated [Logo](https://developers.google.com/search/docs/appearance/structured-data/logo) documentation to support new flexibility in using the [`ImageObject`](https://schema.org/ImageObject) type to specify an organization logo.
  - [Published the list of Googlebot IP addresses](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot).
- **November 4** : Removed the recommendation to verify that SXGs are well-formed from the [signed exchange documentation](https://developers.google.com/search/docs/appearance/signed-exchange). Added a note that Google will automatically retry without an SXG `Accept` header in these cases.
- **November 4** : Updated the [page experience documentation](https://developers.google.com/search/docs/appearance/page-experience) to include the [upcoming desktop rollout](https://developers.google.com/search/blog/2021/11/bringing-page-experience-to-desktop).
- **November 2** : Added a recommendation about creating a dedicated page for each video to the [Video best practices](https://developers.google.com/search/docs/appearance/video#help-google-find).

### October 2021

- **October 28** : Removed the following structured data fields from documentation, since they are unused by Google Search and Rich Result Test doesn't flag warnings for them:
  - `HowTo`: `description`.
  - `QAPage`: `mainEntity.suggestedAnswer.author`, `mainEntity.dateCreated`, `mainEntity.suggestedAnswer.dateCreated`, `mainEntity.acceptedAnswer.author`, `mainEntity.acceptedAnswer.dateCreated`, and `mainEntity.author
    `.
  - `SpecialAnnouncement`: `provider`, `audience`, `serviceType`, `address`, and `category`.
- **October 15** : Added a requirement that the `author.name` field in [Review snippets](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) must be less than 100 characters to be eligible for use in Search features.
- **October 13** : Clarified that `VideoGame` is not a valid node type for [Software Apps](https://developers.google.com/search/docs/appearance/structured-data/software-app#extended-properties-for-app-subtypes). To make sure that your Software App is still eligible for a rich result appearance, co-type the `VideoGame` type with another supported type.
- **October 8** : Updated our documentation about titles and snippets in Google Search results. There are now two separate documents that explain each of these search result features:
  - **[Control your title
    links in search results](https://developers.google.com/search/docs/appearance/title-link)** : Created a new page to describe how to control title links in search results. Introduced a new term, *title link* , for the title of a search result on Google Search and other properties to help clarify when we mean the title link in search results versus a `<title>` element on a web page. Added examples of [how
    Google may adjust title links](https://developers.google.com/search/docs/appearance/title-link#examples). There aren't any changes to the [best practices
    for writing descriptive `<title>` elements](https://developers.google.com/search/docs/appearance/title-link#page-titles).
  - **[Control your
    snippets in search results](https://developers.google.com/search/docs/appearance/snippet)** : Created a new page to describe how to control snippets in search results. The updates were minimal structural updates; there aren't any changes to the [guidelines](https://developers.google.com/search/docs/appearance/snippet#meta-descriptions) themselves.

### September 2021

- **September 27** : Added new documentation on [Best practices for ecommerce sites in Google Search](https://developers.google.com/search/docs/specialty/ecommerce).
- **September 1** : Added documentation about the [beta
  Follow feature and your website](https://developers.google.com/search/docs/advanced/mobile/google-discover#follow).

### August 2021

- **August 11** : Added a new case study about how [large
  images in Discover improve CTR and increase visits to publisher sites](https://developers.google.com/search/case-studies/large-images-case-study).
- **August 9** : The [Schema
  Markup Validator](https://validator.schema.org/) has stabilized, and Google now redirects the Structured Data Testing Tool to a [landing page](https://developers.google.com/search/docs/advanced/structured-data) to help you select the right tool.
- **August 6** : Added a new recommended `author.url` property to the [`Article` structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/article). The `url` property helps Google disambiguate the correct author of the article.

### July 2021

- **July 30** : Added technical, content, and quality guidelines to the [Math solver guidelines](https://developers.google.com/search/docs/appearance/structured-data/math-solvers#guidelines) and removed solution page markup instructions to make it easier for site owners to get their math solver site on Search. It is fine to remove any existing solution page markup.
- **July 29** : Added a new case study about how [MX Player boosted organic traffic 3x by maximizing video discoverability on Google](https://developers.google.com/search/case-studies/mx-case-study).
- **July 28** :
  - Removed [guidance](https://developers.google.com/search/docs/appearance/structured-data/factcheck#technical-guidelines) about hosting multiple factchecks per page. To be eligible for the single fact check rich result, a page must only have one `ClaimReview` element.
  - Added details about [signed exchange](https://developers.google.com/search/docs/appearance/signed-exchange) cache lifetime.
- **July 26** : Added a requirement that `priceRange` fields in [Local
  business](https://developers.google.com/search/docs/appearance/structured-data/local-business) must be less than 100 characters to be eligible for use in Search features.
- **July 22** :
  - Added example use cases for the [FAQ
    guideline](https://developers.google.com/search/docs/appearance/structured-data/faqpage#content-guidelines) about hidden content on the page. The user must be able to access the answer on the page, and clicking an expandable section to view the answer is a valid use case.
  - Removed the `@id` property from the [Local
    business documentation](https://developers.google.com/search/docs/appearance/structured-data/local-business). The `url` property alone is a sufficient identifier to understand the local business.
- **July 21** : Added a set of new documentation about the [search operators](https://developers.google.com/search/docs/monitor-debug/search-operators) available in Google Search.
- **July 13** : Added a new [editorial
  guideline](https://developers.google.com/search/docs/appearance/structured-data/job-posting#editorial) to the `JobPosting` documentation. Added a new optional property for [`directApply`](https://developers.google.com/search/docs/appearance/structured-data/job-posting#direct-apply).

### June 2021

- **June 29** : Significantly expanded our [redirects guide](https://developers.google.com/search/docs/crawling-indexing/301-redirects) with the different kinds of redirects and their effects on Google Search.
- **June 25** : Added a page that details [how different HTTP status codes, and network and DNS errors affect crawling and indexing](https://developers.google.com/search/docs/crawling-indexing/http-network-errors).
- **June 18** : Based on feedback we've received from Search Central Product Experts and through the feedback tool, we've made several updates to our documentation:
  - Simplified the [introduction page](https://developers.google.com/search/docs/crawling-indexing/robots/intro) to make it clearer what is robots.txt and what is its intended use.
  - Expanded the instructions about [creating](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt) and [updating](https://developers.google.com/search/docs/crawling-indexing/robots/submit-updated-robots-txt) robots.txt files.
  - Removed redundant sections from our documentation about [how Google handles robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt).
  - Simplified sentences across all robots.txt documentation in English. This helps with localization.
  - Removed redundant documentation about how to build, test, and release structured data. Each feature has guidance about this, embedded directly into each guide (for example, the [Video structured data guide](https://developers.google.com/search/docs/appearance/structured-data/video#add-structured-data)).
  - Improved the troubleshooting sections across all structured data feature guides (for example, the [Product structured data guide](https://developers.google.com/search/docs/appearance/structured-data/product#troubleshooting)).
  - Added more beginner-friendly information about how to [get
    started with structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#get-started).
- **June 15** : Updated the timeline in the [page
  experience documentation](https://developers.google.com/search/docs/appearance/page-experience). The page experience update is now slowly rolling out to all users. It will be complete by the end of August 2021.
- **June 11** :
  - Clarified the [Sitelinks search box](https://developers.google.com/search/docs/appearance/structured-data/sitelinks-searchbox#potential-action-target) documentation to explain the more standard and explicit form for specifying the search box `urlTemplate`. Google will still accept the shorthand form as noted.
  - Added a new optional property to the [Dataset documentation](https://developers.google.com/search/docs/appearance/structured-data/dataset): `funder`.
- **June 10** : Deprecated the [critic
  review documentation](https://developers.google.com/search/docs/appearance/structured-data/critic-review). We initially tested critic review markup with a group of site owners, and ultimately found that it wasn't useful for the ecosystem at scale. This deprecation doesn't affect any other features on Google Search that use review markup. You can leave the markup on your site so that search engines can better understand your web page.
- **June 8** : Added [`BackOrder`](https://schema.org/BackOrder) as an allowed value for the `availability` property in [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product).
- **June 4** : Added [`gtin`](https://schema.org/gtin) as an allowed identifier and clarified how to correctly use [`isbn`](https://schema.org/isbn) for [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product).
- **June 3** : Added support for the [`inLanguage`](https://schema.org/inLanguage) property to the [Math solvers documentation](https://developers.google.com/search/docs/appearance/structured-data/math-solvers#math-solver).
- **June 1** :
  - Modified the [Math Solver developer
    documentation](https://developers.google.com/search/docs/appearance/structured-data/math-solvers#problem-type-definitions) to add six new [problem types.](https://developers.google.com/search/docs/appearance/structured-data/math-solvers#problem-type-definitions)
  - Updated the `DuplexWeb` user agent (in [Overview of Google crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers)) to use a more recent system and Chrome version.

### May 2021

- **May 18** :
  - Added [documentation](https://developers.google.com/search/docs/appearance/structured-data/video#key-moments) for [`SeekToAction` structured
    data](https://developers.google.com/search/docs/appearance/structured-data/video#seek), which is an alternative way to participate in the key moments feature. [`Clip`](https://developers.google.com/search/docs/appearance/structured-data/video#clip) structured data is now out of beta, and available to be used by any site.
  - Modified the [`JobPosting` region availability list](https://developers.google.com/search/docs/appearance/structured-data/job-posting#region-availability) to include Austria and Denmark.
- **May 6** : Modified the [publisher
  logo requirements of AMP `Article`](https://developers.google.com/search/docs/appearance/structured-data/article#article-types) structured data to more accurately reflect that we understand both raw URLs as well as `ImageObject` markup.

### April 2021

- **April 19** : Added new documentation for how to [Get
  started with signed exchanges on Google Search](https://developers.google.com/search/docs/appearance/signed-exchange). Learn more about the [signed exchange (SXG)
  announcement in our blog post](https://developers.google.com/search/blog/2021/04/more-details-page-experience#sxg).
- **April 8** : Added a new quality guideline to the [Discover documentation](https://developers.google.com/search/docs/advanced/mobile/google-discover). Discover focuses on interest-based feeds (for example, articles and videos), and filters out content that might confuse readers (for example, Discover might not recommend job applications, petitions, forms, code repositories, or satirical content that's removed from its original context).
- **April 7** : Updated the [`Video`
  structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/video#thumbnail-url) to state that the `thumbnailUrl` property must use one of the [supported Google Images file
  formats](https://developers.google.com/search/docs/appearance/google-images#supported-image-formats). Previously, the documentation didn't include WebP and SVG.
- **April 1** : Clarified the [key
  moments feature](https://developers.google.com/search/docs/appearance/video#key-moments). Google Search tries to automatically detect the segments in your video and show key moments to users, without any effort on your part. Alternatively, there are two ways that you can manually tell Google which timestamp and label to use: [`Clip` structured data](https://developers.google.com/search/docs/appearance/structured-data/video#clip) and [updating the description
  of a YouTube video](https://developers.google.com/search/docs/appearance/structured-data/video#best-practices-youtube).

  > [!NOTE]
  > Currently, Google is working with a wide range of providers to ensure that the use of `Clip` structured data works well at scale (our interest form is closed, as we have reached capacity). You're welcome to [read the documentation](https://developers.google.com/search/docs/appearance/structured-data/video#clip) and implement `Clip` structured data in advance. Keep in mind that Google doesn't guarantee that your structured data will show up in search results, even if your page is marked up correctly according to the Rich Results Test.

### March 2021

- **March 29** : Removed the interest form for the [Key moments feature](https://developers.google.com/search/docs/appearance/structured-data/video#clips-example). The feature remains in development with a select group of providers, but the program is no longer accepting submissions.
- **March 25** : Added new structured data documentation for [practice problems](https://developers.google.com/search/docs/appearance/structured-data/practice-problems) and [math solvers](https://developers.google.com/search/docs/appearance/structured-data/math-solvers).
- **March 24** :
  - Based on user feedback, we added examples for the property `experienceRequirements.monthsOfExperience` in the [`JobPosting`
    structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/job-posting#education-and-experience-properties-beta).
  - Added a new optional property to the [Dataset documentation](https://developers.google.com/search/docs/appearance/structured-data/dataset): `isAccessibleForFree`.
- **March 17** : Updated the [video
  best practices](https://developers.google.com/search/docs/appearance/video) to more clearly emphasize the important guidelines. Removed duplicate content and updated the screenshots.
- **March 16** : Based on user feedback, we added more examples for the [`max-snippet` robots `meta` rule](https://developers.google.com/search/docs/advanced/robots/robots_meta_tag#all), and also specified for each tag what Google's default behavior is when the tags are omitted.
- **March 11** : Added new beta properties to the [`JobPosting`
  structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/job-posting#education-and-experience-properties-beta). You may not see any appearance or effect in Google Search right away, as we are still developing how we are using this information.
  - `educationRequirements.credentialCategory`
  - `experienceRequirements`
  - `experienceRequirements.monthsOfExperience`
  - `experienceInPlaceOfEducation`
- **March 8** : Added the `JP_E-CODE` value as an accepted value for the [`PropertyValue`](https://developers.google.com/search/docs/appearance/structured-data/book#propertyvalue-identifier) property in the [`Book`
  documentation.](https://developers.google.com/search/docs/appearance/structured-data/book)
- **March 1** : Removed instructions for submitting sitemaps on Google Sites from the [sitemap guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). Google Sites doesn't create a sitemap for sites anymore.

### February 2021

- **February 8** : Removed the page about joining the 3D and AR Early Adopters Program. The [feature](https://support.google.com/websearch/answer/9817187) remains in development with a select group of providers, but the program is no longer accepting submissions.
- **February 2**: Removed the documentation for cross-language search results. This page was specific to an experimental approach with a small group of providers, and we're removing the page because it's obsolete.

### January 2021

- **January 28** : Updated the [`Event` structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/event) to state that the [`offers.priceCurrency`](https://developers.google.com/search/docs/appearance/structured-data/event#offers-priceCurrency) property requires an ISO 4217 currency code.
- **January 22** : Added documentation for the [price drop enhancement](https://developers.google.com/search/docs/appearance/structured-data/product#price-drop) for product rich results.
- **January 20** : Updated the [Job
  Training documentation](https://developers.google.com/search/docs/appearance/structured-data/job-training) to clarify that the appearance isn't available on Google Search right now.
- **January 5** : Updated the [list of recommended hreflang checker tools](https://developers.google.com/search/docs/specialty/international/localized-versions#debugging-hreflang-errors) and removed those that don't work anymore.

