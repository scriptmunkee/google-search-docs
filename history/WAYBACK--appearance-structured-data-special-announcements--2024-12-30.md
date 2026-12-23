---
title: "Special announcement (SpecialAnnouncement) structured data (BETA)"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/special-announcements
current_page: none
google_last_updated: not shown
captured: 2024-12-30
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Special announcement (SpecialAnnouncement) structured data (BETA)

 Many organizations, such governments, health organizations, schools, and more, may need to publish urgent announcements (such as COVID-19 announcements) that affect schedules and other aspects of everyday life. This includes the closure of facilities, rescheduling of events, and new availability of medical facilities (for example, testing centers). Here are some examples of special announcements:

- Announcement of a shelter-in-place directive
- Closure notice (for example, closing a school or public transportation)
- Announcement of government benefits (for example, unemployment support, paid leave, or one-time payments)
- Quarantine guidelines
- Travel restrictions
- Notification of a new drive-through testing center
- Announcement of an event transitioning from offline to online, or cancellation
- Announcement of revised hours and shopping restrictions
- Disease spread statistics and maps

If you want to update your business hours, we recommend that you use LocalBusiness markup or update your business profile on Google. Additionally, you can use SpecialAnnouncement to announce your new store hours. This may not show up in Google Search, but it does help Google understand the data behind special announcements.

 Note: The actual appearance in search results might be different. You can preview most features with the Rich Results Test.

##  How to implement special announcements

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 There are two ways that you can implement your special announcements:

- Add SpecialAnnouncement structured data to your web pages (recommended): Structured data is a standardized format for providing information about a page and classifying the page content. If you're new to structured data, you can learn more about how structured data works.
- Submit announcements in Search Console: If you don't have access to your site's HTML, or you need to quickly submit the announcement (and you don't have time to implement structured data), you can submit the announcement in Search Console. The tool is only for short-lived announcements that are set to expire within a month of posting. Also, there is currently no way to update your announcement (with structured data, it's possible to update your announcement with more details or extend the date).

##  How to add structured data

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 Structured data is a standardized format for providing information about a page and classifying the page content. If you're new to structured data, you can learn more about how structured data works.

 Here's an overview of how to build, test, and release structured data.

- Add the required properties. Based on the format you're using, learn where to insert structured data on the page.
 Using a CMS? It may be easier to use a plugin that's integrated into your CMS.
 Using JavaScript? Learn how to generate structured data with JavaScript.

- Follow the guidelines.
- Validate your code using the Rich Results Test and fix any critical errors. Consider also fixing any non-critical issues that may be flagged in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results).
- Deploy a few pages that include your structured data and use the URL Inspection tool to test how Google sees the page. Be sure that your page is accessible to Google and not blocked by a robots.txt file, the noindex tag, or login requirements. If the page looks okay, you can ask Google to recrawl your URLs.
Note: Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it.

- To keep Google informed of future changes, we recommend that you submit a sitemap. You can automate this with the Search Console Sitemap API.

##  Submit a special announcement for your site in Search Console (BETA)

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 Government agencies and official health organizations can submit an important announcement on their site, particularly if they are unable to use structured data. This includes the closure of facilities, rescheduling of events, and new availability of medical facilities (for example, testing centers). Google Search uses this information to better understand the content on your web page and show the important announcement to relevant people alongside your web page result.
 Open announcement submission tool
Limitations of the tool: This is a beta version. We're currently developing the tool, and you may not see results in Google Search right away.

- The tool requires that announcements expire within 1 month of posting, so this method is only for short-lived announcements.
- If you don't set an expiration date, your announcement will default to expire 7 days from the time the announcement was posted.
- The tool is focused on health and government organizations; it doesn't support news articles.

##  Feature availability

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 You may see changes in requirements or guideline, and you may not see results in Google Search right away. We are focusing on announcements from health and government organizations. You can provide structured data or submit your announcement in Search Console in advance, to ensure that your announcements are eligible when the feature becomes available. This helps Google understand the data behind special announcements.

##  Examples

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

###  Shelter-in-place announcement

 Here's an example of a shelter-in-place announcement that affects multiple counties.

###  JSON-LD

```
<html>
  <head>
    <title>Shelter-in-place announcement</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "SpecialAnnouncement",
      "name": "Shelter-in-place for 3 California counties",
      "text": "As of 11:59 pm on March 17, 2024, all individuals in the 3 counties must strictly follow the provisions in this new Order. This new Order will be in effect through March 30, 2024.",
      "datePosted": "2024-03-17T08:00",
      "expires": "2024-03-24T23:59",
      "quarantineGuidelines": "https://example.org/california/shelter-in-place/",
      "diseasePreventionInfo": "https://example.org/california/prevention-tips/",
      "spatialCoverage": [
        {
          "type": "AdministrativeArea",
          "name": "San Francisco County, CA"
        },
        {
          "type": "AdministrativeArea",
          "name": "Marin County, CA"
        },
        {
          "type": "AdministrativeArea",
          "name": "Santa Clara County, CA"
        }
      ]
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

###  Microdata

```
<html itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
<head>
  <title itemprop="name">Shelter-in-place for 3 California counties</title>
</head>
<body>
  <p itemprop="datePosted" content="2024-03-17T08:00">March 17, 2024</p>
  <meta itemprop="expires" content="2024-03-30T08:00" />
  <p itemprop="text">As of 11:59 pm on March 17, 2024, all individuals in the 3 counties must strictly follow the provisions in this new Order. This new Order will be in effect through March 30, 2024.</p>
  <p itemprop="quarantineGuidelines" content="https://example.org/california/shelter-in-place/"><a href="https://example.org/california/shelter-in-place/">Learn more</a>.</p>
  <meta itemprop="diseasePreventionInfo" content="https://example.org/california/prevention-tips/" />
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="San Francisco County, CA" />
    </div>
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="Marin County, CA" />
  </div>
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="Santa Clara County, CA" />
  </div>
</body>
</html>
```

###  Multiple updates on a single page

 Here's an example of an updates page that has multiple announcements.

###  JSON-LD

```
<html>
  <head>
    <title>CA Updates on COVID-19</title>
    <script type="application/ld+json">
  [{
      "@context": "https://schema.org",
      "@type": "SpecialAnnouncement",
      "name": "Shelter-in-place for 3 California counties",
      "text": "<a href=https://example.org/california/executive-order-123>Executive order 123</a> requires residents to shelter-in-place through April 30. Additional disease prevention and quarantine guidelines are also available.",
      "datePosted": "2024-04-01T08:00",
      "expires": "2024-05-03T23:59",
      "quarantineGuidelines": "https://example.org/california/shelter-in-place",
      "diseasePreventionInfo": "https://example.org/california/prevention-tips",
      "spatialCoverage": [
        {
          "type": "AdministrativeArea",
          "name": "Santa Clara County, CA"
        },
        {
          "type": "AdministrativeArea",
          "name": "Marin County, CA"
        },
        {
          "type": "AdministrativeArea",
          "name": "Santa Clara County, CA"
        }
      ]
    },
  {
      "@context": "https://schema.org",
      "@type": "SpecialAnnouncement",
      "name": "New information regarding worker benefits during COVID-19",
      "text": "A new summary chart explains the benefits for workers that are impacted by COVID-19. <a href=https://example.org/california/summary-of-benefits>Learn more</a>.",
      "datePosted": "2024-03-30T08:00",
      "expires": "2024-04-06T23:59",
      "newsUpdatesAndGuidelines": "https://example.org/california/worker-benefits-covid-19",
      "spatialCoverage":
        {
          "type": "State",
          "name": "CA"
        }
    },
    {
      "@context": "https://schema.org",
      "@type": "SpecialAnnouncement",
      "name": "Updates on key federal changes to make food and health care more accessible",
      "text": "The Federal Government is making food and health care more accessible.",
      "datePosted": "2024-03-29T08:00",
      "expires": "2024-04-05T23:59",
      "newsUpdatesAndGuidelines": "https://example.org/california/food-health-guidelines",
      "diseasePreventionInfo": "https://example.org/california/prevention-tips",
      "spatialCoverage":
        {
          "type": "State",
          "name": "CA"
        }
      }
  ]
    </script>
  </head>
  <body>
  </body>
</html>
```

###  Microdata

```
<html>
<head>
  <title itemprop="name">CA Updates on COVID-19</title>
</head>
<body>
<div itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
  <h2 itemprop="name">Shelter-in-place for 3 California counties</h2>
  <meta itemprop="datePosted" content="2024-03-17T08:00" />
  <meta itemprop="expires" content="2024-03-30T08:00" />
  <p itemprop="text"><a href=https://example.org/california/executive-order-123>Executive order 123</a> requires residents to shelter-in-place through April 30. Additional disease prevention and quarantine guidelines are also available.</p>
  <p itemprop="quarantineGuidelines" content="https://example.org/california/shelter-in-place/"><a href="https://example.org/california/shelter-in-place/">Learn more</a>.</p>
  <meta itemprop="diseasePreventionInfo" content="https://example.org/california/prevention-tips/" />
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="San Francisco County, CA" />
    </div>
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="Marin County, CA" />
  </div>
  <div itemprop="spatialCoverage" itemtype="https://schema.org/AdministrativeArea" itemscope>
    <meta itemprop="name" content="Santa Clara County, CA" />
  </div>
</div>
<div itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
  <h2 itemprop="name">New information regarding worker benefits during COVID-19</h2>
  <meta itemprop="datePosted" content="2024-03-30T08:00" />
  <meta itemprop="expires" content="2024-04-06T23:59" />
  <p itemprop="text">A new summary chart explains the benefits for workers that are impacted by COVID-19. <a href=https://example.org/california/summary-of-benefits>Learn more</a>.</p>
  <meta itemprop="newsUpdatesAndGuidelines" content="https://example.org/california/worker-benefits-covid-19" />
  <div itemprop="spatialCoverage" itemtype="https://schema.org/State" itemscope>
    <meta itemprop="name" content="CA" />
    </div>
</div>
<div itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
  <h2 itemprop="name">Updates on key federal changes to make food and health care more accessible</h2>
  <meta itemprop="datePosted" content="2024-03-29T08:00" />
  <meta itemprop="expires" content="2024-04-05T23:59" />
  <p itemprop="text">The Federal Government is making food and health care more accessible.</p>
  <meta itemprop="newsUpdatesAndGuidelines" content="https://example.org/california/food-health-guidelines" />
  <meta itemprop="diseasePreventionInfo" content="https://example.org/california/prevention-tip" />
  <div itemprop="spatialCoverage" itemtype="https://schema.org/State" itemscope>
    <meta itemprop="name" content="CA" />
    </div>
</div>
</body>
</html>
```

###  Government benefits announcement

 Here's an example of an announcement of a new government benefit for small businesses.

###  JSON-LD

```
<html>
  <head>
    <title>New Paycheck Protection Program for small business</title>
    <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "SpecialAnnouncement",
    "name": "New Paycheck Protection Program for small business",
    "text": "Example Administration announces a new loan that helps small businesses keep their workforce employed during the Coronavirus (COVID-19) crisis.",
    "datePosted": "2024-03-30T08:00",
    "expires": "2024-04-24T23:59",
    "category": "https://www.wikidata.org/wiki/Q81068910",
    "spatialCoverage": {
      "type": "Country",
        "name": "US"
        },
    "governmentBenefitsInfo": {
      "@type": "GovernmentService",
      "name": "Paycheck Protection Program",
      "url":  "https://www.sba.gov/funding-programs/loans/coronavirus-relief-options/paycheck-protection-program-ppp"
        }
      }
    }
  }
    </script>
  </head>
  <body>
  </body>
</html>
```

###  Microdata

```
<html itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
<head>
  <title itemprop="name">New Paycheck Protection Program for small business</title>
</head>
<body>
  <meta itemprop="datePosted" content="2024-03-30T08:00" />
  <meta itemprop="expires" content="2024-04-24T23:59" />
  <p itemprop="text">Example Administration announces a new loan that helps small businesses keep their workforce employed during the Coronavirus (COVID-19) crisis.</p>
  <div itemprop="spatialCoverage" itemtype="https://schema.org/Country" itemscope>
    <meta itemprop="name" content="US" />
  </div>
  <div itemprop="governmentBenefitsInfo" itemtype="https://schema.org/GovernmentService" itemscope>
    <meta itemprop="url" content="https://www.example.gov/funding-programs/loans/coronavirus-relief-options/paycheck-protection-program-ppp" />
    <meta itemprop="name" content="US Small Business Administration" />
  </div>
</body>
</html>
```

###  School closure announcement

 Here's an example of a school closure announcement.

###  JSON-LD

```
<html>
  <head>
    <title>COVID-19 School Announcements</title>
    <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "SpecialAnnouncement",
    "name": "COVID-19 School Announcements",
    "text": "All schools will remain closed through a minimum of May 1 in alignment with school
    districts across all Bay Area counties.",
    "datePosted": "2024-03-17T08:00",
    "expires": "2024-03-24T23:59",
    "schoolClosuresInfo": "https://example-school-district.org/announcements/extended-closure-notice",
    "announcementLocation": {
      "@type": "CivicStructure",
      "name": "Example School",
      "url": "https://example-school.org/"
    }
  }
    </script>
  </head>
  <body>
  </body>
</html>
```

###  Microdata

```
<html itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
<head>
  <title itemprop="name">COVID-19 School Announcements</title>
</head>
<body>
  <p itemprop="datePosted" content="2024-03-17T08:00">March 17, 2024</p>
  <meta itemprop="expires" content="2024-03-30T08:00" />
  <p itemprop="text">All schools will remain closed through a minimum of May 1 in alignment with school districts across all Bay Area counties.</p>
  <p itemprop="schoolClosuresInfo" content="https://example-school-district.org/announcements/extended-closure-notice"><a href="https://example-school-district.org/announcements/extended-closure-notice">Learn more</a>.</p>
  <div itemprop="announcementLocation" itemtype="https://schema.org/CivicStructure" itemscope>
    <meta itemprop="name" content="Example School" />
    <meta itemprop="url" content="https://example-school.org/" />
  </div>
</body>
</html>
```

###  Testing facility announcement

 Here's an example of a testing facility announcement.

###  JSON-LD

```
<html>
  <head>
    <title>COVID-19 testing facility announcement</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "SpecialAnnouncement",
      "name": "Example Health Care announces COVID-19 testing facility",
      "text": "Example Health Care's same-day primary care program is offering drive-through testing, by appointment, for SARS-CoV-2, the coronavirus that causes COVID-19.",
      "datePosted": "2024-03-16T08:00",
      "expires": "2024-03-24T23:59",
      "gettingTestedInfo": "https://med.example.edu/news/covid-19-testing-facility.html",
      "announcementLocation" : {
        "@type": "CivicStructure",
        "name": "Example Health Care",
        "url": "https://examplehealthcare.org/"
        }
      }
    </script>
  </head>
  <body>
  </body>
</html>
```

###  Microdata

```
<html itemscope itemprop="SpecialAnnouncement" itemtype="https://schema.org/SpecialAnnouncement">
<head>
  <title itemprop="name">Example Health Care announces COVID-19 testing facility</title>
</head>
<body>
  <p itemprop="datePosted" content="2024-03-17T08:00">March 17, 2024</p>
  <meta itemprop="expires" content="2024-03-30T08:00" />
  <p itemprop="text">Example Health Care's same-day primary care program is offering drive-through testing, by appointment, for SARS-CoV-2, the coronavirus that causes COVID-19.</p>
  <p itemprop="gettingTestedInfo" content="https://med.example.edu/news/covid-19-testing-facility.html"><a href="https://med.example.edu/news/covid-19-testing-facility.html">Learn more</a>.</p>
  <div itemprop="announcementLocation" itemtype="https://schema.org/CivicStructure" itemscope>
    <meta itemprop="name" content="Example Health Care" />
    <meta itemprop="url" content="https://examplehealthcare.org/" />
  </div>
</body>
</html>
```

##  Guidelines

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 You must follow these guidelines to be eligible to appear in special announcements on Google Search.

Warning: If your site abuses or fails to follow the guidelines, Google may take manual action to mark it ineligible to display as a rich result. If you receive a manual action, remedy the issue and submit your site for reconsideration.

- General structured data guidelines
- Search Essentials

##  Structured data type definitions

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 You must include the required properties for your content to be eligible for display as a special announcement on Google Search. We recommend that you also add the recommended properties if you have that information.

###  SpecialAnnouncement

 The full definition of SpecialAnnouncement is provided on schema.org. You can start using SpecialAnnouncement even though it's still under development on Schema.org. The Google-supported properties are the following:

 | Required properties

  |  datePosted   |
DateTime

The date that the special announcement was published in ISO-8601 format.

  |  name   |
Text

The short title of the special announcement. For example: "Stanford announces COVID-19 testing facility"

  | Either text or a specific property that points to more info   |
You must include either text, or one of the following properties that point to more info about the announcement, depending on the subject matter:

- diseasePreventionInfo
- diseaseSpreadStatistics
- gettingTestedInfo
- governmentBenefitsInfo
- newsUpdatesAndGuidelines
- publicTransportClosuresInfo
- quarantineGuidelines
- schoolClosuresInfo
- travelBans

While only one property is required, we encourage you to include as much information that's applicable to the announcement. You can include multiple properties (for example, both quarantineGuidelines and diseasePreventionInfo, if it makes sense in the context of the announcement.

 | Recommended properties

  | announcementLocation   |
LocalBusiness or CivicStructure

 The specific location that is associated with the SpecialAnnouncement. For example, a specific testing facility or business with special opening hours. For a larger geographic region, like a quarantine of an entire region, we recommend that you use spatialCoverage.

```
{
  "@context": "https://schema.org",
  "@type": "SpecialAnnouncement",
  "announcementLocation": {
    "@type": "CivicStructure",
    "name": "Palo Alto High School"
    "url":   "https://example-school.org/"
  }
}
```

  | announcementLocation.name   |
Text

 The name of the location that is the focus of the announcement. For example, the name of the testing facility.

  | announcementLocation.url   |
URL

 The URL where people can learn more about the announcement location. For example, the URL for the testing facility that explains where it is, hours, and who is eligible.

  | diseasePreventionInfo  |
URL or WebContent

Information about disease prevention, if applicable to the announcement.

  | diseaseSpreadStatistics  |
URL or WebContent or Dataset or Observation

If applicable to the announcement, the statistical information about the spread of a disease, either as WebContent, or described directly as a Dataset, or the specific Observation in the dataset. When a WebContent URL is provided, the page indicated might also contain more markup.

  | expires  |
DateTime

The date in which the content expires and is no longer useful or available in ISO-8601 format. Don't include this property if you don't know when the content will expire.

  | gettingTestedInfo  |
URL or WebContent

Information about getting tested for a MedicalCondition), if applicable to the announcement.

  | governmentBenefitsInfo  |
GovernmentService

Information about new government benefits, if applicable to the announcement. If you include governmentBenefitsInfo, you must add the following properties:

- governmentBenefitsInfo.name
- governmentBenefitsInfo.url

 For a full example of how these properties work, see the government benefits announcement example.

  | governmentBenefitsInfo.name  |
Text

The name of the government benefits. For example: "Paycheck Protection Program"

  | governmentBenefitsInfo.url  |
URL

The URL to more information about the government benefits.

  | newsUpdatesAndGuidelines  |
URL or WebContent

A page with news updates and guidelines about the special announcement, if applicable. This could be (but is not required to be) the main page containing SpecialAnnouncement markup on a site.

  | publicTransportClosuresInfo  |
URL or WebContent

Information about public transport closures, if applicable to the announcement.

  | quarantineGuidelines  |
URL or WebContent

Guidelines about quarantine rules, if applicable to the announcement.

  | schoolClosuresInfo  |
URL or WebContent

Information about school closures, if applicable to the announcement.

  | spatialCoverage  |
Place

The geographic region that is the focus of the special announcement, if applicable. For example, the announcement may be about a shelter-in-place that affects multiple regions. If the announcement affects both a region and a specific location (for example, a library closure that serves an entire region), use both spatialCoverage and announcementLocation.

```
{
  "@context": "https://schema.org",
  "@type": "SpecialAnnouncement",
  "spatialCoverage": [
    {
    "type": "AdministrativeArea",
    "name": "San Francisco County, CA"
    },
    {
    "type": "AdministrativeArea",
    "name": "Marin County, CA"
    },
    {
    "type": "AdministrativeArea",
    "name": "Santa Clara County, CA"
    }
  ]
}
```

  |  text   |
Text

The textual summary of the special announcement. The text may contain HTML content such as links and lists. Valid HTML tags include: <h1> through <h6>, <br>, <ol>, <ul>, <li>, <a>, <p>, <div>, <b>, <strong>, <i>, and <em>.

 For example: "Stanford Health Care's same-day primary care program is offering drive-through testing, by appointment, for SARS-CoV-2, the coronavirus that causes COVID-19."

  | travelBans  |
URL or WebContent

Information about travel bans, if applicable to the announcement.

## Monitor rich results with Search Console

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 Search Console is a tool that helps you monitor how your pages perform in Google Search. You don't have to sign up for Search Console to be included in Google Search results, but it can help you understand and improve how Google sees your site. We recommend checking Search Console in the following cases:

- After deploying structured data for the first time
- After releasing new templates or updating your code
- Analyzing traffic periodically

###  After deploying structured data for the first time

 After Google has indexed your pages, look for issues using the relevant Rich result status report. Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues in your structured data:

- Fix the invalid items.
- Inspect a live URL to check if the issue persists.
- Request validation using the status report.

###  After releasing new templates or updating your code
 When you make significant changes to your website, monitor for increases in structured data invalid items.

- If you see an increase in invalid items, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing template in a new and bad way.
- If you see a decrease in valid items (not matched by an increase in invalid items), perhaps you are no longer embedding structured data in your pages. Use the  URL Inspection tool to learn what is causing the issue.

###  Analyzing traffic periodically
 Analyze your Google Search traffic using the Performance Report. The data will show you how often your page appears as a rich result in Search, how often users click on it and what is the average position you appear on search results. You can also automatically pull these results with the Search Console API.

## Troubleshooting

*OLD VERSION Google guidance, captured 2024-12-30, not current. From: Special announcement (SpecialAnnouncement) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/special-announcements)*

 If you're having trouble implementing or debugging structured data, here are some resources that may help you.

- If you're using a content management system (CMS) or someone else is taking care of your site, ask them to help you. Make sure to forward any Search Console message that details the issue to them.
- Google does not guarantee that features that consume structured data will show up in search results. For a list of common reasons why Google may not show your content in a rich result, see the General Structured Data Guidelines.
- You might have an error in your structured data. Check the list of structured data errors and the Unparsable structured data report.
- If you received a structured data manual action against your page, the structured data on the page will be ignored (although the page can still appear in Google Search results). To fix structured data issues, use the Manual Actions report.
- Review the guidelines again to identify if your content isn't compliant with the guidelines. The problem can be caused by either spammy content or spammy markup usage. However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to identify these issues.
- Troubleshoot missing rich results / drop in total rich results.
- Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the Google Search crawling and indexing FAQ.
- Post a question in the Google Search Central forum.

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2024-10-31 UTC.

     [[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Missing the information I need","missingTheInformationINeed","thumb-down"],["Too complicated / too many steps","tooComplicatedTooManySteps","thumb-down"],["Out of date","outOfDate","thumb-down"],["Samples / code issue","samplesCodeIssue","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2024-10-31 UTC."],[[["Google's `SpecialAnnouncement` structured data enables organizations to highlight urgent, time-sensitive announcements in search results."],["Implementations include directly embedding structured data within web pages and using Search Console for short-lived announcements, each with advantages and limitations."],["Announcements can cover various scenarios, including facility closures, event reschedulings, and new medical facility availability, and should be structured according to specific guidelines."],["While in beta, using `SpecialAnnouncement` can prepare websites for future feature availability, currently prioritizing health and government organizations."],["Google encourages organizations to utilize this feature, enhanced by clear guidelines and code examples, to ensure critical, time-sensitive information reaches the public effectively."]]],[]]

-       LinkedIn
Join us on LinkedIn

-       YouTube
Watch our videos

-       Blog
Subscribe to our RSS feed

-       Podcast
Listen to Search Off the Record

-       X (Twitter)
Join us on X (Twitter)

-

### Get support

-   Go to the help forum
-   Submit a question for office hours
-   Report spam, phishing, or malware
-   More support resources

-

### Resources

-   Do you need an SEO?
-   SEO Starter Guide
-   Status of Search systems
-   Search Console documentation
-   Case Studies

-

### Tools

-   Search Console
-   Rich Results Test
-   PageSpeed Insights
-   AMP Test

-   Android
-   Chrome
-   Firebase
-   Google Cloud Platform
-   Google AI
-   All products

-   Terms
-   Privacy
-   Manage cookies
-  Sign up for the Google for Developers newsletter  Subscribe

-  English
-  Deutsch
-  Español
-  Español – América Latina
-  Français
-  Indonesia
-  Italiano
-  Polski
-  Português – Brasil
-  Tiếng Việt
-  Türkçe
-  Русский
-  العربيّة
-  हिंदी
-  ภาษาไทย
-  中文 – 简体
-  中文 – 繁體
-  日本語
-  한국어
