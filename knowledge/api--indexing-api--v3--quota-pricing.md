---
title: "Quota | Indexing API Documentation"
source: https://developers.google.com/search/apis/indexing-api/v3/quota-pricing
section: Indexing API and Trends API
google_last_updated: 2026-11-07
retrieved: 2026-12-28
---

# Quota | Indexing API Documentation | Google Search Central

# Quota and pricing information

The Indexing API provides the following quota:

| Default quota ||
|---|---|
| DefaultPublishRequestsPerDayPerProject | The default daily per project quota for how many `publish` requests that you can send to the `publish` endpoint. This includes both `URL_UPDATED` and `URL_DELETED` request types. The default value is set to 200. The daily quota resets at midnight Pacific Time, which means new quota can take up to 24 hours to become effective. |
| DefaultMetadataRequestsPerMinutePerProject | The default per minute per project quota for how many Read Only requests that you can send to the `getMetadata` endpoint. The default value is set to 180. |
| DefaultRequestsPerMinutePerProject | The default per minute per project quota for all endpoints. The default value is set to 380. |

## View your quota

*From: Quota | Indexing API Documentation (https://developers.google.com/search/apis/indexing-api/v3/quota-pricing)*

To view your quota, go to the
[Google API Console](https://console.cloud.google.com/apis/api/indexing.googleapis.com/quotas).

## Pricing

*From: Quota | Indexing API Documentation (https://developers.google.com/search/apis/indexing-api/v3/quota-pricing)*

All use of the Indexing API is available without payment.
