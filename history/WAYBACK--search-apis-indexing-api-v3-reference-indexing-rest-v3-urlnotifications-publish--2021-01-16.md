---
title: "Method: urlNotifications.publish"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish
google_last_updated: not shown
captured: 2021-01-16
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

*OLD VERSION Google guidance, captured 2021-01-16, not current. From: Method: urlNotifications.publish (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish)*

   [{ "type": "thumb-down", "id": "missingTheInformationINeed", "label":"Missing the information I need" },{ "type": "thumb-down", "id": "tooComplicatedTooManySteps", "label":"Too complicated / too many steps" },{ "type": "thumb-down", "id": "outOfDate", "label":"Out of date" },{ "type": "thumb-down", "id": "samplesCodeIssue", "label":"Samples/Code issue" },{ "type": "thumb-down", "id": "otherDown", "label":"Other" }]   [{ "type": "thumb-up", "id": "easyToUnderstand", "label":"Easy to understand" },{ "type": "thumb-up", "id": "solvedMyProblem", "label":"Solved my problem" },{ "type": "thumb-up", "id": "otherUp", "label":"Other" }]
