---
title: "Package google.api Stay organized with collections Save and categorize content based on your preferences."
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.api
current_page: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.api
google_last_updated: not shown
captured: 2026-05-11
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

## Page Summary

*OLD VERSION Google guidance, captured 2026-05-11, not current. From: Package google.api Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.api)*

-
HttpBody is a message type used to represent arbitrary HTTP request or response bodies, especially for non-JSON formats like raw binary or HTML.

-
It can be utilized in both streaming and non-streaming API methods, enabling flexible data transfer.

-
HttpBody allows access to the raw HTTP body while also extracting parameters from URLs or HTTP templates.

-
The fields within HttpBody include content_type for specifying the content type, data for holding the binary data, and extensions for application-specific metadata.

## Index

*OLD VERSION Google guidance, captured 2026-05-11, not current. From: Package google.api Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.api)*

- HttpBody (message)

## HttpBody

*OLD VERSION Google guidance, captured 2026-05-11, not current. From: Package google.api Stay organized with collections Save and categorize content based on your preferences. (https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rpc/google.api)*

Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page.

This message can be used both in streaming and non-streaming API methods in the request as well as the response.

It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body.

Example:

```
message GetResourceRequest {
  // A unique request id.
  string request_id = 1;

  // The raw HTTP body is bound to this field.
  google.api.HttpBody http_body = 2;
}

service ResourceService {
  rpc GetResource(GetResourceRequest) returns (google.api.HttpBody);
  rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty);
}

```

Example with streaming methods:

```
service CaldavService {
  rpc GetCalendar(stream google.api.HttpBody)
    returns (stream google.api.HttpBody);
  rpc UpdateCalendar(stream google.api.HttpBody)
    returns (stream google.api.HttpBody);
}

```

Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.

  | Fields

  | content_type  |
string

 The HTTP Content-Type string representing the content type of the body.

  | data  |
bytes

 HTTP body binary data.

  | extensions[]  |
Any

 Application specific response metadata. Must be set in the first response for streaming APIs.
