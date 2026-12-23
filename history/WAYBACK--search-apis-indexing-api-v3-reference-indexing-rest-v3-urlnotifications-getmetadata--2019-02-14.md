---
title: "Method: urlNotifications.getMetadata"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata
google_last_updated: not shown
captured: 2019-02-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

- HTTP request
- Query parameters
- Request body
- Response body
- Authorization Scopes
- Try it!

Gets metadata about a Web Document. This method can only be used to query URLs that were previously seen in successful Indexing API notifications. Includes the latest UrlNotification received via this API.

### HTTP request

GET https://indexing.googleapis.com/v3/urlNotifications/metadata

The URL uses Google API HTTP annotation syntax.

### Query parameters

  | Parameters

  | url  |
string

 URL that is being queried.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of UrlNotificationMetadata.

### Authorization Scopes

Requires the following OAuth scope:

- https://www.googleapis.com/auth/indexing

## Try it!

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Method: urlNotifications.getMetadata (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata)*
