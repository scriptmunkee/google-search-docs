---
title: "Method: urlNotifications.publish  |  Indexing API"
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
section: Indexing API and Trends API
google_last_updated: 2024-10-31
retrieved: 2026-12-23
---

# Method: urlNotifications.publish

- [HTTP request](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.HTTP_TEMPLATE)
- [Request body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.request_body)
- [Response body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.response_body)
  - [JSON representation](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.PublishUrlNotificationResponse.SCHEMA_REPRESENTATION)
- [Authorization Scopes](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.aspect)
- [Try it!](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#try-it)

Notifies that a URL has been updated or deleted.

### HTTP request

`POST https://indexing.googleapis.com/v3/urlNotifications:publish`

The URL uses [Google API HTTP annotation](https://github.com/googleapis/googleapis/blob/master/google/api/http.proto) syntax.

### Request body

The request body contains an instance of `UrlNotification`.

### Response body

If successful, the response body contains data with the following structure:
Output for urlNotifications.publish

| JSON representation ||
|---|---|
| ``` { "urlNotificationMetadata": { object(`UrlNotificationMetadata`) } } ``` |

| Fields ||
|---|---|
| `urlNotificationMetadata` | ``object(`UrlNotificationMetadata`)`` Description of the notification events received for this URL. |

### Authorization Scopes

Requires the following OAuth scope:

- `https://www.googleapis.com/auth/indexing`

## Try it!

*From: Method: urlNotifications.publish  |  Indexing API (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish)*
