---
title: "Method: urlNotifications.publish"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
google_last_updated: not shown
captured: 2019-02-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

- HTTP request
- Request body
- Response body

- JSON representation

- Authorization Scopes
- Try it!

Notifies that a URL has been updated or deleted.

### HTTP request

POST https://indexing.googleapis.com/v3/urlNotifications:publish

The URL uses Google API HTTP annotation syntax.

### Request body

The request body contains an instance of UrlNotification.

### Response body

If successful, the response body contains data with the following structure:

Output for urlNotifications.publish

  | JSON representation

  |

```

{
  "urlNotificationMetadata": {
    object(UrlNotificationMetadata)
  }
}
```

  | Fields

  | urlNotificationMetadata  |
object(UrlNotificationMetadata)

 Description of the notification events received for this URL.

### Authorization Scopes

Requires the following OAuth scope:

- https://www.googleapis.com/auth/indexing

## Try it!

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Method: urlNotifications.publish (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish)*

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see our Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

 Last updated July 2, 2019.
