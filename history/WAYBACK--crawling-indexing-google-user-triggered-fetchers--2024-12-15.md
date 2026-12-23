---
title: "List of Google user-triggered fetchers"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers
current_page: none
google_last_updated: not shown
captured: 2024-12-15
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# List of Google user-triggered fetchers

 User-triggered fetchers are initiated by users to perform a fetching function within a Google product. For example, Google Site Verifier acts on a user's request, or a site hosted on Google Cloud (GCP) has a feature that allows the site's users to retrieve an external RSS feed. Because the fetch was requested by a user, these fetchers generally ignore robots.txt rules. The general technical properties of Google's crawlers also apply to the user-triggered fetchers.

 The IP ranges the user-triggered fetchers use are published in the user-triggered-fetchers.json and user-triggered-fetchers-google.json objects. The user-triggered fetchers' reverse DNS mask, depending on whether the fetcher is Google or user owned, matches ***-***-***-***.gae.googleusercontent.com or google-proxy-***-***-***-***.google.com respectively.

 The following list shows the user-triggered fetchers, their user agent strings as they appear in the HTTP requests, and the products they are associated with. The list is not exhaustive, it only covers the requestors that are more likely to show up in log files and that we've received questions about.

 Caution: The user agent string can be spoofed. Learn how to verify if a visitor is a Google crawler.

## Feedfetcher

*OLD VERSION Google guidance, captured 2024-12-15, not current. From: List of Google user-triggered fetchers (https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers)*

  | User-Agent in HTTP requests  |

```
FeedFetcher-Google; (+http://www.google.com/feedfetcher.html)
```

  | Associated products  |  Feedfetcher is used for crawling RSS or Atom feeds for Google News and PubSubHubbub.

## Google Publisher Center

*OLD VERSION Google guidance, captured 2024-12-15, not current. From: List of Google user-triggered fetchers (https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers)*

  | User-Agent in HTTP requests  |

```
GoogleProducer; (+https://developers.google.com/search/docs/crawling-indexing/google-producer)
```

  | Associated products  |  Google Publisher Center fetches and processes feeds that publishers explicitly supplied for use in Google News landing pages.

## Google Read Aloud

*OLD VERSION Google guidance, captured 2024-12-15, not current. From: List of Google user-triggered fetchers (https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers)*

  | User-Agent in HTTP requests  |

  | Mobile agent  |

```
Mozilla/5.0 (Linux; Android 7.0; SM-G930V Build/NRD90M) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/59.0.3071.125 Mobile Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943)
```

  | Desktop agent  |

```
Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/41.0.2272.118 Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943)
```

  | Former agent (deprecated)  |  google-speakr

  | Associated products  |  Upon user request, Google Read Aloud fetches and reads out web pages using text-to-speech (TTS).

## Google Site Verifier

*OLD VERSION Google guidance, captured 2024-12-15, not current. From: List of Google user-triggered fetchers (https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers)*

  | User-Agent in HTTP requests  |

```
Mozilla/5.0 (compatible; Google-Site-Verification/1.0)
```

  | Associated products  |  Google Site Verifier fetches Search Console verification tokens.
