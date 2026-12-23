---
title: "UrlNotificationMetadata  |  Indexing API"
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata
section: Indexing API and Trends API
google_last_updated: 2024-10-31
retrieved: 2026-12-23
---

# UrlNotificationMetadata

- [JSON representation](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata#SCHEMA_REPRESENTATION)

Summary of the most recent Indexing API notifications successfully received, for a given URL.

| JSON representation ||
|---|---|
| ``` { "url": string, "latestUpdate": { object(`UrlNotification`) }, "latestRemove": { object(`UrlNotification`) } } ``` |

| Fields ||
|---|---|
| `url` | `string` URL to which this metadata refers. |
| `latestUpdate` | ``object(`UrlNotification`)`` Latest notification received with type `URL_UPDATED`. |
| `latestRemove` | ``object(`UrlNotification`)`` Latest notification received with type `URL_REMOVED`. |
