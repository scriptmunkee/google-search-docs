---
title: "Indexing API"
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest
section: Indexing API and Trends API
google_last_updated: 2024-10-31
retrieved: 2026-12-23
---

# Indexing API

The Indexing API allows developers to share the life cycle of a Web Document with Google.

- [REST Resource: v3.urlNotifications](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest#v3.urlNotifications)

## Service: indexing.googleapis.com

*From: Indexing API (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest)*

All URIs below are relative to `https://indexing.googleapis.com`

This service provides the following [discovery document](https://developers.google.com/discovery/v1/reference/apis):

- <https://indexing.googleapis.com/$discovery/rest?version=v3>

## REST Resource: [v3.urlNotifications](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications)

*From: Indexing API (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest)*

| Methods ||
|---|---|
| `getMetadata` | `GET /v3/urlNotifications/metadata` Gets metadata about a Web Document. |
| `publish` | `POST /v3/urlNotifications:publish` Notifies that a URL has been updated or deleted. |
