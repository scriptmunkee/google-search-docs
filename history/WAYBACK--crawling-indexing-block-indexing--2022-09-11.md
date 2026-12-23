---
title: "Block Search indexing with noindex"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/block-indexing
current_page: https://developers.google.com/search/docs/crawling-indexing/block-indexing
google_last_updated: not shown
captured: 2022-09-11
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Block Search indexing with noindex

 You can prevent a page or other resource from appearing in Google Search by including a noindex meta tag or header in the HTTP response. When Googlebot next crawls that page and sees the tag or header, Google will drop that page entirely from Google Search results, regardless of whether other sites link to it.

 Important: For the noindex directive to be effective, the page or resource must not be blocked by a robots.txt file, and it has to be otherwise accessible to the crawler. If the page is blocked by a robots.txt file or the crawler can't access the page, the crawler will never see the noindex directive, and the page can still appear in search results, for example if other pages link to it.

 Using noindex is useful if you don't have root access to your server, as it allows you to control access to your site on a page-by-page basis.

## Implementing noindex

*OLD VERSION Google guidance, captured 2022-09-11, not current. From: Block Search indexing with noindex (https://developers.google.com/search/docs/crawling-indexing/block-indexing)*

 There are two ways to implement noindex: as a meta tag and as an HTTP response header. They have the same effect; choose the method that is more convenient for your site and appropriate for the content type.

### <meta> tag

 To prevent most search engines from indexing a page on your site, place the following meta tag into the <head> section of your page:

```

<meta name="robots" content="noindex">
```

To prevent only Google web crawlers from indexing a page:

```

<meta name="googlebot" content="noindex">
```

 Be aware that some search engines might interpret the noindex directive differently. As a result, it is possible that your page might still appear in results from other search engines.

 Read more about the noindex meta tag.

 If you use a CMS, such as Wix or Blogger, you might not be able to edit your HTML directly. Instead, your CMS might have a search settings page or some other mechanism to tell search engines about meta tags.

 If you want to add a meta tag to your website, search for instructions about modifying the <head> of your page on your CMS (for example, search for "wix add meta tags").

### HTTP response header

 Instead of a meta tag, you can also return an X-Robots-Tag header with a value of either noindex or none in your response. A response header can be used for non-HTML resources, such as PDFs, video files, and image files. Here's an example of an HTTP response with an X-Robots-Tag instructing search engines not to index a page:

```

HTTP/1.1 200 OK
(…)
X-Robots-Tag: noindex
(…)
```

 Read more about the noindex response header.

### Help us spot your meta tags

 We have to crawl your page in order to see meta tags and HTTP headers. If a page is still appearing in results, it's probably because we haven't crawled the page since you added the tag. You can request that Google recrawl a page using the URL Inspection tool. Another reason could also be that the robots.txt file is blocking the URL from Google web crawlers, so they can't see the tag. To unblock your page from Google, you must edit your robots.txt file. You can edit and test your robots.txt using the robots.txt Tester tool.
