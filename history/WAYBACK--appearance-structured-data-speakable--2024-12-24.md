---
title: "Speakable (Article, WebPage) structured data (BETA)"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/speakable
current_page: https://developers.google.com/search/docs/appearance/structured-data/speakable
google_last_updated: not shown
captured: 2024-12-24
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Speakable (Article, WebPage) structured data (BETA)

This feature is in beta and subject to change. We're currently developing this feature and you may see changes in requirements or guidelines.

The speakable schema.org property identifies sections within an article or webpage that are best suited for audio playback using text-to-speech (TTS). Adding markup allows search engines and other applications to identify content to read aloud on Google Assistant-enabled devices using TTS. Web pages with speakable structured data can use the Google Assistant to distribute the content through new channels and reach a wider base of users.

The Google Assistant uses speakable structured data to answer topical news queries on smart speaker devices. When users ask for news about a specific topic, the Google Assistant returns up to three articles from around the web and supports audio playback using TTS for sections in the article with speakable structured data. When the Google Assistant reads aloud a speakable section, it attributes the source and sends the full article URL to the user's mobile device through the Google Assistant app.

## Example

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

The following is an example of speakable structured data using JSON-LD code and the xPath content-locator value:

```
<html>
  <head>
    <title>Speakable markup example</title>
    <meta name="description" content="This page is all about the quick brown fox" />
    <script type="application/ld+json">
    {
     "@context": "https://schema.org/",
     "@type": "WebPage",
     "name": "Quick Brown Fox",
     "speakable":
     {
      "@type": "SpeakableSpecification",
      "xPath": [
        "/html/head/title",
        "/html/head/meta[@name='description']/@content"
        ]
      },
     "url": "https://www.example.com/quick-brown-fox"
     }
    </script>
  </head>
  <body>
  </body>
</html>
```

## Country and language availability

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

The speakable property works for users in the U.S. that have Google Home devices set to English, and publishers that publish content in English. We hope to launch in other countries and languages as soon as sufficient number of publishers have implemented speakable.

## Getting started

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

For your news content to be eligible as answers to topical news queries, follow these steps:

- Make sure that you follow our guidelines.
- Add speakable structured data to your web page.

## Guidelines

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

You must follow these guidelines for speakable content to be eligible to appear in news results.

- Technical guidelines
- Content guidelines
- Search Essentials
- Structured data general guidelines

### Technical guidelines

Follow these guidelines when implementing speakable markup for Google Assistant.

- Don't add speakable structured data to content that may sound confusing in voice-only and voice-forward situations, like datelines (location where the story was reported), photo captions, or source attributions.
- Rather than highlighting an entire article with speakable structured data, focus on key points. This allows listeners to get an idea of the story and not have the TTS readout cut off important details.

### Content guidelines

Follow these guidelines when writing content that you intend to mark up with speakable structured data.

- Content indicated by speakable structured data must have concise headlines and/or summaries that provide users with comprehensible and useful information.
- If you include the top of the story in speakable structured data, we suggest that you rewrite the top of the story to break up information into individual sentences so that it reads more clearly for TTS.
- For optimal audio user experiences, we recommend around 20-30 seconds of content per section of speakable structured data, or roughly two to three sentences.

## Structured data type definitions

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

Speakable is used by the Article or Webpage object. The full definition of speakable is available at schema.org/speakable. You must include the required properties for your content to be eligible for this feature.

The speakable property can be repeated an arbitrary number of times, with two kinds of possible content-locator values: CSS selectors and xPaths. Use one of the following properties:

 | Required properties

  | cssSelector  |
Text

Addresses content in the annotated pages (such as class attribute). Use either cssSelector or xPath; don't use both. For example:

```
"speakable":
  {
  "@type": "SpeakableSpecification",
  "cssSelector": [
    ".headline",
    ".summary"
  ]
}
```

  | xPath  |
Text
Addresses content using xPaths (assuming an XML view of the content). Use either cssSelector or xPath; don't use both. For example:

```
"speakable":
  {
  "@type": "SpeakableSpecification",
  "xPath": [
    "/html/head/title",
    "/html/head/meta[@name='description']/@content"
  ]
}
```

## Troubleshooting

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

 If you're having trouble implementing or debugging structured data, here are some resources that may help you.

- If you're using a content management system (CMS) or someone else is taking care of your site, ask them to help you. Make sure to forward any Search Console message that details the issue to them.
- Google does not guarantee that features that consume structured data will show up in search results. For a list of common reasons why Google may not show your content in a rich result, see the General Structured Data Guidelines.
- You might have an error in your structured data. Check the list of structured data errors and the Unparsable structured data report.
- If you received a structured data manual action against your page, the structured data on the page will be ignored (although the page can still appear in Google Search results). To fix structured data issues, use the Manual Actions report.
- Review the guidelines again to identify if your content isn't compliant with the guidelines. The problem can be caused by either spammy content or spammy markup usage. However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to identify these issues.
- Troubleshoot missing rich results / drop in total rich results.
- Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the Google Search crawling and indexing FAQ.
- Post a question in the Google Search Central forum.

### Can't trigger content

error Problem: You can't trigger your content through the Google Assistant using TTS audio.

done Fix the issue

- Try the following voice commands:

- "What's the latest news about $topic?"
- "What's the latest on $topic?"
- "Play news about $topic."

- If you're still having trouble, it may be because ranking is determined algorithmically. The Google Assistant provides up to three articles from different news publications through TTS audio playback. For more information about how Google ranks articles, see How Search works.

## More audio solutions

*OLD VERSION Google guidance, captured 2024-12-24, not current. From: Speakable (Article, WebPage) structured data (BETA) (https://developers.google.com/search/docs/appearance/structured-data/speakable)*

In addition to speakable structured data, you can use other Google Assistant audio solutions for your news content, such as advanced integration of Google Assistant for your own custom applications. For example, allowing users to interact with the app through Google Assistant. For more information, see the Actions on Google developer guide.

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2024-10-31 UTC.

     [[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Missing the information I need","missingTheInformationINeed","thumb-down"],["Too complicated / too many steps","tooComplicatedTooManySteps","thumb-down"],["Out of date","outOfDate","thumb-down"],["Samples / code issue","samplesCodeIssue","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2024-10-31 UTC."],[[["Speakable structured data enables Google Assistant to read aloud sections of your web page or article using text-to-speech (TTS)."],["This feature is currently in beta and is available for English content in the U.S. on Google Home devices."],["By implementing speakable structured data, you can reach a wider audience and make your content accessible through voice search."],["You need to follow technical and content guidelines to ensure your content is eligible for this feature and provides an optimal user experience."],["Content marked as speakable should be concise, focus on key points, and ideally contain around 20-30 seconds of audio per section."]]],[]]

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
