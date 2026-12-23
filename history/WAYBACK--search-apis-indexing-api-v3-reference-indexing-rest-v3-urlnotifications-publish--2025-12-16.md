---
title: "Method: urlNotifications.publish Stay organized with collections Save and categorize content based on your preferences."
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
google_last_updated: not shown
captured: 2025-12-16
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

## Page Summary

*OLD VERSION Google guidance, captured 2025-12-16, not current. From: Method: urlNotifications.publish Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish)*

-
The Indexing API's urlNotifications.publish endpoint allows you to notify Google about URL updates or deletions.

-
Requests are sent as HTTP POST to https://indexing.googleapis.com/v3/urlNotifications:publish with a request body containing a UrlNotification object.

-
Successful responses provide metadata about the notification events received for the URL in the form of a UrlNotificationMetadata object.

-
Authorization requires the https://www.googleapis.com/auth/indexing OAuth scope.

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

*OLD VERSION Google guidance, captured 2025-12-16, not current. From: Method: urlNotifications.publish Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish)*
