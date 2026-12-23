---
title: "Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences."
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3
google_last_updated: not shown
captured: 2025-10-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

## AI-generated Key Takeaways

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

-
The Indexing API's UrlService allows web developers to inform Google about changes to their website's URLs, such as updates or deletions.

-
Developers can use PublishUrlNotification to notify Google about URL updates or removals and GetUrlNotificationMetadata to retrieve the latest notification status for a specific URL.

-
UrlNotification details the type of change (update or deletion) and the affected URL, while UrlNotificationMetadata provides a summary of the latest successful notifications for a given URL.

-
The API utilizes specific notification types (URL_UPDATED, URL_DELETED) to categorize URL changes and requires the https://www.googleapis.com/auth/indexing OAuth scope for authorization.

## Index

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

- UrlService (interface)
- GetUrlNotificationMetadataRequest (message)
- PublishUrlNotificationRequest (message)
- PublishUrlNotificationResponse (message)
- UrlNotification (message)
- UrlNotificationMetadata (message)
- UrlNotificationType (enum)

## UrlService

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Allows web developers to notify Google about state changes in the URLs they own.

  | GetUrlNotificationMetadata

  |
 rpc GetUrlNotificationMetadata(GetUrlNotificationMetadataRequest) returns (UrlNotificationMetadata)

Gets metadata about a Web Document. This method can only be used to query URLs that were previously seen in successful Indexing API notifications. Includes the latest UrlNotification received via this API.

Authorization Scopes

Requires the following OAuth scope:

- https://www.googleapis.com/auth/indexing

  | PublishUrlNotification

  |
 rpc PublishUrlNotification(PublishUrlNotificationRequest) returns (PublishUrlNotificationResponse)

Notifies that a URL has been updated or deleted.

Authorization Scopes

Requires the following OAuth scope:

- https://www.googleapis.com/auth/indexing

## GetUrlNotificationMetadataRequest

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Input for GetUrlNotificationMetadata call.

  | Fields

  | url  |
string

 URL that is being queried.

## PublishUrlNotificationRequest

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Input for PublishUrlNotification

  | Fields

  | url_notification  |
UrlNotification

 Description of the URL event that is being notified.

## PublishUrlNotificationResponse

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Output for PublishUrlNotification

  | Fields

  | url_notification_metadata  |
UrlNotificationMetadata

 Description of the notification events received for this URL.

## UrlNotification

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

UrlNotification is the resource used in all Indexing API calls. It describes one event in the life cycle of a Web Document.

  | Fields

  | url  |
string

 The object of this notification. The URL must be owned by the publisher of this notification and, in case of URL_UPDATED notifications, it must be crawlable by Google.

  | type  |
UrlNotificationType

 The URL life cycle event that Google is being notified about.

  | notify_time  |
Timestamp

 Creation timestamp for this notification. Users should not specify it, the field is ignored at the request time.

## UrlNotificationMetadata

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Summary of the most recent Indexing API notifications successfully received, for a given URL.

  | Fields

  | url  |
string

 URL to which this metadata refers.

  | latest_update  |
UrlNotification

 Latest notification received with type URL_UPDATED.

  | latest_remove  |
UrlNotification

 Latest notification received with type URL_REMOVED.

## UrlNotificationType

*OLD VERSION Google guidance, captured 2025-10-14, not current. From: Package google.indexing.v3 Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.indexing.v3)*

Specifies the different events that can happen to a given URL.

  | Enums

  | URL_NOTIFICATION_TYPE_UNSPECIFIED  | Unspecified.

  | URL_UPDATED  | The given URL (Web document) has been updated.

  | URL_DELETED  | The given URL (Web document) has been deleted.
