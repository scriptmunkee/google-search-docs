---
title: "UrlNotificationMetadata"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata
google_last_updated: not shown
captured: 2019-02-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

- JSON representation

Summary of the most recent Indexing API notifications successfully received, for a given URL.

  | JSON representation

  |

```

{
  "url": string,
  "latestUpdate": {
    object(UrlNotification)
  },
  "latestRemove": {
    object(UrlNotification)
  }
}
```

  | Fields

  | url  |
string

 URL to which this metadata refers.

  | latestUpdate  |
object(UrlNotification)

 Latest notification received with type URL_UPDATED.

  | latestRemove  |
object(UrlNotification)

 Latest notification received with type URL_REMOVED.

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see our Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

 Last updated July 2, 2019.
