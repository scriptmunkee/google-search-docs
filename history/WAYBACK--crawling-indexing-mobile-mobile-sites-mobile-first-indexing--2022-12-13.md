---
title: "Mobile site and mobile-first indexing best practices"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
current_page: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
google_last_updated: not shown
captured: 2022-12-13
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Mobile site and mobile-first indexing best practices

 Google predominantly uses the mobile version of a site's content, crawled with the smartphone agent, for indexing and ranking. This is called mobile-first indexing.

 While it's not required to have a mobile version of your pages to have your content included in Google's Search results, it is very strongly recommended. These best practices apply to mobile sites in general, and by definition to mobile-first indexing.

 Mobile-first indexing is enabled by default for all new websites (new to the web or previously unknown to Google Search). For older or existing websites, we continue to monitor and evaluate pages based on the best practices detailed in this guide. We inform site owners in Search Console of the date when their site was switched to mobile-first indexing.

 To make sure that your users have the best experience, follow the best practices detailed in this guide.

## Create a mobile-friendly site

*OLD VERSION Google guidance, captured 2022-12-13, not current. From: Mobile site and mobile-first indexing best practices (https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)*

 If you haven't already, create a mobile-fiendly website so your users visiting your site through a mobile phone can have a stellar experience. There are three configurations you can choose from to create a mobile-friendly site:

-  Responsive design: Serves the same HTML code on the same URL regardless of the users' device (for example, desktop, tablet, mobile, non-visual browser), but can display the content differently based on the screen size. Google recommends Responsive Web Design because it's the easiest design pattern to implement and maintain.
-  Dynamic serving: Uses the same URL regardless of device. This configuration relies on user-agent sniffing and the Vary: user-agent HTTP response header to serve a different version of the HTML to different devices.
-  Separate URLs: Serves different HTML to each device, and on separate URLs. Like dynamic serving, this configuration relies on the user-agent and Vary HTTP headers to redirect users to the device-appropriate version of the site.

 The contents of this guide only apply to dynamic serving and separate URL configurations. In case of responsive design, the content and the metadata are the same on the mobile and desktop version of the pages.

 If you use a CMS, such as Wix or Blogger, you might need to find a new mobile-friendly theme for your site if you can't modify your existing theme. Try searching for the name of your CMS and "mobile friendly", for example, "wix mobile friendly".

## Make sure that Google can access and render your content

*OLD VERSION Google guidance, captured 2022-12-13, not current. From: Mobile site and mobile-first indexing best practices (https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)*

Make sure that Google can access and render your mobile page content and resources.

-  Use the same meta robots tags on the mobile and desktop site. If you use a different meta robots tag on the mobile site (especially the noindex or nofollow tags), Google may fail to crawl and index your page when your site is enabled for mobile-first indexing.
-  Don't lazy-load primary content upon user interaction. Google won't load content that requires user interactions (for example, swiping, clicking, or typing) to load. Make sure that Google can see lazy-loaded content.
-  Let Google crawl your resources. Some resources have different URLs on the mobile site from those on the desktop site. If you want Google to crawl your URLs, make sure that you're not blocking the URL with the disallow directive.

## Make sure that content is the same on desktop and mobile

*OLD VERSION Google guidance, captured 2022-12-13, not current. From: Mobile site and mobile-first indexing best practices (https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)*

 Even with the equivalent content, differences in DOM or layout between desktop and mobile page can result in Google understanding the content differently. However having the same content on the desktop and mobile version ensures that the two versions can rank for the same keywords.

-   Make sure that your mobile site contains the same content as your desktop site.  If your mobile site has less content than your desktop site, consider updating your mobile site so that its primary content is equivalent to your desktop site. You can have a different design on mobile to maximize user experience (for example, moving content into accordions or tabs); just make sure that the content is equivalent to the desktop site, since almost all indexing on your site comes from the mobile site.
 If it's your intention that the mobile page should have less content than the desktop page, you can expect some traffic loss when your site is enabled mobile-first indexing, since Google can't get as much information from your page as before. Instead of removing content, consider moving content into accordions or tabs to save space.

-   Use the same clear and meaningful headings on the mobile site as you do on the desktop site.
