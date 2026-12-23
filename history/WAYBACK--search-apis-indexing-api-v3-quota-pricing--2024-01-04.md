---
title: "Quota and pricing information"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/quota-pricing
current_page: https://developers.google.com/search/apis/indexing-api/v3/quota-pricing
google_last_updated: not shown
captured: 2024-01-04
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Quota and pricing information

## Quota

*OLD VERSION Google guidance, captured 2024-01-04, not current. From: Quota and pricing information (https://developers.google.com/search/apis/indexing-api/v3/quota-pricing)*

Here is the default quota for a project. The quota may increase or decrease based on the document quality.

  | Default quota

  | DefaultPublishRequestsPerDayPerProject  |  The default daily per project quota for how many publish requests that you can send to the publish endpoint. This includes both URL_UPDATED and URL_DELETED request types. The default value is set to 200.

  | DefaultMetadataRequestsPerMinutePerProject  |  The default per minute per project quota for how many Read Only requests that you can send to the getMetadata endpoint. The default value is set to 180.

  | DefaultRequestsPerMinutePerProject  |  The default per minute per project quota for all endpoints. The default value is set to 600.

### View your quota

 To view your quota, go to the Google API Console.

### Request more quota

 Currently, the Indexing API can only be used to crawl pages with either JobPosting or BroadcastEvent embedded in a VideoObject. To request more quota for pages with JobPosting or BroadcastEvent markup, you can fill out this form. You'll need to know the details of your project in the Google API Console.

## Pricing

*OLD VERSION Google guidance, captured 2024-01-04, not current. From: Quota and pricing information (https://developers.google.com/search/apis/indexing-api/v3/quota-pricing)*

All use of the Indexing API is available without payment. You may need to create a billing account in order to request additional quota, but the usage of the API is still available without payment.
