---
title: "Prerequisites for the Indexing API"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/apis/indexing-api/v3/prereqs
current_page: https://developers.google.com/search/apis/indexing-api/v3/prereqs
google_last_updated: not shown
captured: 2019-02-14
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

Before you can start using the Indexing API, there are a few things you need to do, if you haven't done them already:

- Create a project for your client
- Create a service account
- Verify site ownership in Search Console

## Create a project for your client

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Prerequisites for the Indexing API (https://developers.google.com/search/apis/indexing-api/v3/prereqs)*

Before you can send requests to the Indexing API, you need to tell Google about your client and activate access to the API. You do this by using the Google API Console to create a project, which is a named collection of settings and API access information, and register your application.

To get started using Indexing API, you need to first use the setup tool, which guides you through creating a project in the Google API Console, enabling the API, and creating credentials.

## Create a service account

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Prerequisites for the Indexing API (https://developers.google.com/search/apis/indexing-api/v3/prereqs)*

- Open the Service accounts page. If prompted, select a project.
- Click Create service account.
-  In the Create service account window, type a name for the service account, and select Furnish a new private key. If you want to grant G Suite domain-wide authority to the service account, also select Enable G Suite Domain-wide Delegation. Then click Save.

Your new public/private key pair is generated and downloaded to your machine; it serves as the only copy of this key. You are responsible for storing it securely.

## Verify site ownership in Search Console

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Prerequisites for the Indexing API (https://developers.google.com/search/apis/indexing-api/v3/prereqs)*

In this step, you'll verify that you have control over your web property.

To verify ownership of your site:

- Follow the recommended steps to verify ownership of your property.
- After your property has been verified, open Search Console.
- Click your verified property.
- Select Verification details from the Settings gear next to your verified property.
- Under Verified owners, click Add an owner.
- Add your service account email address as an owner to the property. You can find your service account email address in two places:

- The client_email field in the JSON private key that you downloaded when you created your project.
- The Service account ID column of the Service Accounts view in the Developer Console.

The email address has a format similar to the following:

```
my-service-account@project-name.google.com.iam.gserviceaccount.com
```

For example, "my-service-account@test-project-42.google.com.iam.gserviceaccount.com".

## Get an access token

*OLD VERSION Google guidance, captured 2019-02-14, not current. From: Prerequisites for the Indexing API (https://developers.google.com/search/apis/indexing-api/v3/prereqs)*

To call the Indexing API, the call must be authenticated with an OAuth token that you get in exchange for your private key. Google provides API client libraries to get OAuth tokens for a number of languages.

### Requirements

When submitting a request to the Indexing API, your request must:

- Use https://www.googleapis.com/auth/indexing as the scope.
- Use one of the endpoints described in Using the API.
- Include the service account access token.
- Define the body of the request as described in Using the API.

### Examples

The following examples show how to obtain an OAuth access token:

#### Python

Obtains an OAuth token using the Google API Client library for Python:

```
from oauth2client.service_account import ServiceAccountCredentials
import httplib2

SCOPES = [ "https://www.googleapis.com/auth/indexing" ]
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"

# service_account_file.json is the private key that you created for your service account.
JSON_KEY_FILE = "service_account_file.json"

credentials = ServiceAccountCredentials.from_json_keyfile_name(JSON_KEY_FILE, scopes=SCOPES)

http = credentials.authorize(httplib2.Http())

// Define contents here. This example shows a simple update request. Other types
// of requests are described in the next step.
content = "{
  \"url\": \"http://example.com/jobs/42\",
  \"type\": \"URL_UPDATED"
}"

response, content = http.request(ENDPOINT, method="POST", body=content)

```

#### Java

Obtains an OAuth token using the API Client Library for Java:

```
String scopes = "https://www.googleapis.com/auth/indexing";
String endPoint = "https://indexing.googleapis.com/v3/urlNotifications:publish";

JsonFactory jsonFactory = new JacksonFactory();

// service_account_file.json is the private key that you created for your service account.
InputStream in = IOUtils.toInputStream("service_account_file.json");

GoogleCredential credentials =
  GoogleCredential.fromStream(in, this.httpTransport, jsonFactory).createScoped(Collections.singleton(scopes));

GenericUrl genericUrl = new GenericUrl(endPoint);
HttpRequestFactory requestFactory = this.httpTransport.createRequestFactory();

// Define content here. The structure of the content is described in the next step.
String content = "{"
  + "\"url\": \"http://example.com/jobs/42\","
  + "\"type\": \"URL_UPDATED\","
  + "}";

HttpRequest request =
  requestFactory.buildPostRequest(genericUrl, ByteArrayContent.fromString("application/json", content));

credentials.initialize(request);
HttpResponse response = request.execute();
int statusCode = response.getStatusCode();

```

#### PHP

Obtains an OAuth token using the API Client Library for PHP:

```
require_once 'google-api-php-client/vendor/autoload.php';

$client = new Google_Client();

// service_account_file.json is the private key that you created for your service account.
$client->setAuthConfig('service_account_file.json');
$client->addScope('https://www.googleapis.com/auth/indexing');

// Get a Guzzle HTTP Client
$httpClient = $client->authorize();
$endpoint = 'https://indexing.googleapis.com/v3/urlNotifications:publish';

// Define contents here. The structure of the content is described in the next step.
$content = "{
  \"url\": \"http://example.com/jobs/42\",
  \"type\": \"URL_UPDATED"
}";

$response = $httpClient->post($endpoint, [ 'body' => $content ]);
$status_code = $response->getStatusCode();

```

#### Node.js

Obtains an OAuth token using the Node.js Client Library:

```
var request = require("request");
var google = require("googleapis");
var key = require("./service_account.json");

const jwtClient = new google.auth.JWT(
  key.client_email,
  null,
  key.private_key,
  ["https://www.googleapis.com/auth/indexing"],
  null
);

jwtClient.authorize(function(err, tokens) {
  if (err) {
    console.log(err);
    return;
  }
  let options = {
    url: "https://indexing.googleapis.com/v3/urlNotifications:publish",
    method: "POST",
    // Your options, which must include the Content-Type and auth headers
    headers: {
      "Content-Type": "application/json"
    },
    auth: { "bearer": tokens.access_token },
    // Define contents here. The structure of the content is described in the next step.
    json: {
      "url": "http://example.com/jobs/42",
      "type": "URL_UPDATED"
    };
  request(options, function (error, response, body) {
    // Handle the response
    console.log(body);
  });
});

```

In addition to showing how to obtain a token, these examples show where you can add the body of the request message. For information about the types of calls you can make, and the structure of the message bodies for those calls, see Using the API.

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 3.0 License, and code samples are licensed under the Apache 2.0 License. For details, see our Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

 Last updated February 7, 2019.
