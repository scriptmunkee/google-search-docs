---
title: "Verifying Googlebot and other Google crawlers"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot
current_page: none
google_last_updated: not shown
captured: 2023-11-27
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Verifying Googlebot and other Google crawlers

 You can verify if a web crawler accessing your server really is a Google crawler, such as Googlebot. This is useful if you're concerned that spammers or other troublemakers are accessing your site while claiming to be Googlebot.

Google's crawlers fall into three categories:

  | Type  | Description  | Reverse DNS mask  | IP ranges

  | Googlebot  | The main crawler for Google's search products. Always respects robots.txt rules.  |  crawl-***-***-***-***.googlebot.com or geo-crawl-***-***-***-***.geo.googlebot.com   | googlebot.json

  | Special-case crawlers  |  Crawlers that perform specific functions (such as AdsBot), which may or may not respect robots.txt rules.   | rate-limited-proxy-***-***-***-***.google.com  | special-crawlers.json

  | User-triggered fetchers  |  Tools and product functions where the end user triggers a fetch. For example, Google Site Verifier acts on the request of a user. Because the fetch was requested by a user, these fetchers ignore robots.txt rules.   | ***-***-***-***.gae.googleusercontent.com  |  user-triggered-fetchers.json

There are two methods for verifying Google's crawlers:

-  Manually: For one-off lookups, use command line tools. This method is sufficient for most use cases.
-  Automatically: For large scale lookups, use an automatic solution to match a crawler's IP address against the list of published Googlebot IP addresses.

## Use command line tools

*OLD VERSION Google guidance, captured 2023-11-27, not current. From: Verifying Googlebot and other Google crawlers (https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot)*

-  Run a reverse DNS lookup on the accessing IP address from your logs, using the host command.
-  Verify that the domain name is either googlebot.com, google.com, or googleusercontent.com.
-  Run a forward DNS lookup on the domain name retrieved in step 1 using the host command on the retrieved domain name.
- Verify that it's the same as the original accessing IP address from your logs.

Example 1:

```

host 66.249.66.1
1.66.249.66.in-addr.arpa domain name pointer crawl-66-249-66-1.googlebot.com.

host crawl-66-249-66-1.googlebot.com
crawl-66-249-66-1.googlebot.com has address 66.249.66.1
```

Example 2:

```

host 35.247.243.240
240.243.247.35.in-addr.arpa domain name pointer geo-crawl-35-247-243-240.geo.googlebot.com.

host geo-crawl-35-247-243-240.geo.googlebot.com
geo-crawl-35-247-243-240.geo.googlebot.com has address 35.247.243.240
```

Example 3:

```

host 66.249.90.77
77.90.249.66.in-addr.arpa domain name pointer rate-limited-proxy-66-249-90-77.google.com.

host rate-limited-proxy-66-249-90-77.google.com
rate-limited-proxy-66-249-90-77.google.com has address 66.249.90.77
```

## Use automatic solutions

*OLD VERSION Google guidance, captured 2023-11-27, not current. From: Verifying Googlebot and other Google crawlers (https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot)*

 Alternatively, you can identify Googlebot by IP address by matching the crawler's IP address to the lists of Google crawlers' and fetchers' IP ranges:

- Googlebot
- Special crawlers like AdsBot
- User triggered fetches

 For other Google IP addresses from where your site may be accessed (for example, Apps Scripts), match the accessing IP address against the general list of Google IP addresses. Note that the IP addresses in the JSON files are represented in CIDR format.
