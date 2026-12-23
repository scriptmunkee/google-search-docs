---
title: "REST Resource: urlNotifications"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications
google_last_updated: not shown
captured: 2019-02-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

- Resource: UrlNotification

- JSON representation

- UrlNotificationType
- Methods

## Resource: UrlNotification

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: REST Resource: urlNotifications (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications)*

UrlNotification is the resource used in all Indexing API calls. It describes one event in the life cycle of a Web Document.

  | JSON representation

  |

```

{
  "url": string,
  "type": enum(UrlNotificationType),
  "notifyTime": string
}
```

  | Fields

  | url  |
string

 The object of this notification. The URL must be owned by the publisher of this notification and, in case of URL_UPDATED notifications, it must be crawlable by Google.

  | type  |
enum(UrlNotificationType)

 The URL life cycle event that Google is being notified about.

  | notifyTime  |
string (Timestamp format)

Creation timestamp for this notification. Users should not specify it, the field is ignored at the request time.

A timestamp in RFC3339 UTC "Zulu" format, accurate to nanoseconds. Example: "2014-10-02T15:01:23.045123456Z".

## UrlNotificationType

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: REST Resource: urlNotifications (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications)*

Specifies the different events that can happen to a given URL.

  | Enums

  | URL_NOTIFICATION_TYPE_UNSPECIFIED  | Unspecified.

  | URL_UPDATED  | The given URL (Web document) has been updated.

  | URL_DELETED  | The given URL (Web document) has been deleted.

  |

## Methods

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: REST Resource: urlNotifications (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications)*

  |

### getMetadata
  |  Gets metadata about a Web Document.

  |

### publish
  |  Notifies that a URL has been updated or deleted.
