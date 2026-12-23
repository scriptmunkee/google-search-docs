---
title: "Merchant shipping policy (ShippingService) structured data"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/shipping-policy
current_page: https://developers.google.com/search/docs/appearance/structured-data/shipping-policy
google_last_updated: not shown
captured: 2026-01-01
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Merchant shipping policy (ShippingService) structured data

 Many merchants have shipping policies that outline the process of shipping purchased products for customers. When you add ShippingService structured data to your site, Google Search can use this information to display shipping information alongside your products and in knowledge panels in Search results. ShippingService lets you specify details such as shipping costs and delivery times depending on product characteristics such as product weight, dimensions, or delivery location.

 A standard shipping policy for your business that applies to most or all products you sell can be specified using the ShippingService structured data type nested under the Organization structured data type using the hasShippingService property.

 If you need to override your standard shipping policy for a specific product, specify one or more instances of the OfferShippingDetails type, which is nested under the Offer type using the shippingDetails property. For more information on shipping policies for individual products, refer to the Merchant listing documentation. Shipping policies for individual products specified under Offer support a more limited set of properties than those described here for shipping policies specified under Organization.

##  How to add structured data

*OLD VERSION Google guidance, captured 2026-01-01, not current. From: Merchant shipping policy (ShippingService) structured data (https://developers.google.com/search/docs/appearance/structured-data/shipping-policy)*

 Structured data is a standardized format for providing information about a page and classifying the page content. If you're new to structured data, you can learn more about how structured data works.

 Here's an overview of how to build, test, and release structured data.

- Add the required properties. Based on the format you're using, learn where to insert structured data on the page.
 Using a CMS? It may be easier to use a plugin that's integrated into your CMS.
 Using JavaScript? Learn how to generate structured data with JavaScript.

- Follow the guidelines.
- Validate your code using the Rich Results Test and fix any critical errors. Consider also fixing any non-critical issues that may be flagged in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results).
- Deploy a few pages that include your structured data and use the URL Inspection tool to test how Google sees the page. Be sure that your page is accessible to Google and not blocked by a robots.txt file, the noindex tag, or login requirements. If the page looks okay, you can ask Google to recrawl your URLs.
Note: Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it.

- To keep Google informed of future changes, we recommend that you submit a sitemap. You can automate this with the Search Console Sitemap API.

## Examples

*OLD VERSION Google guidance, captured 2026-01-01, not current. From: Merchant shipping policy (ShippingService) structured data (https://developers.google.com/search/docs/appearance/structured-data/shipping-policy)*

This example shows for the US and Canada there is free 2-day shipping for orders over $29.99, otherwise 3-day shipping for $3.49. For Mexico, there is no shipping for orders under $50, otherwise there is 4-day shipping with a 10% shipping cost.

```
  <html>
  <head>
    <title>Our shipping policy</title>
    <script type="application/ld+json">
      {
        "@context": "https://schema.org",
        "@type": "https://schema.org/Organization",
        "hasShippingService": {
            "@type": "ShippingService",
            "@id": "#us_ca_mx_standard_shipping",
            "name": "Standard shipping policies for US, Canada and Mexico",
            "description": "US and Canada: Free 2-day shipping for orders over $29.99,
                            otherwise 3-day shipping for $3.49.
                            Mexico: No shipping to Mexico for orders under $50,
                            otherwise 10% shipping cost and 4-day shipping.",
            "fulfillmentType": "FulfillmentTypeDelivery",
            "handlingTime": {
              "@type": "ServicePeriod",
              "cutoffTime": "14:30:00-07:00",
              "duration": {
                "@type": "QuantitativeValue",
                "minValue": "0",
                "maxValue": "1",
                "unitCode": "DAY"
              },
              "businessDays": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
              ]
            },
            "shippingConditions": [
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": "0",
                  "maxValue": "29.99",
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "3.49",
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": "1",
                    "maxValue": "2",
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": [
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "US"
                  },
                  {
                    "@type": "DefinedRegion",
                    "addressCountry": "CA"
                  }
                ],
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": "30",
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "MonetaryAmount",
                  "value": "0",
                  "currency": "USD"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": "1",
                    "maxValue": "1",
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": "0",
                  "maxValue": "49.99",
                  "currency": "USD"
                },
                "doesNotShip": true
              },
              {
                "@type": "ShippingConditions",
                "shippingDestination": {
                  "@type": "DefinedRegion",
                  "addressCountry": "MX"
                },
                "orderValue": {
                  "@type": "MonetaryAmount",
                  "minValue": "50",
                  "currency": "USD"
                },
                "shippingRate": {
                  "@type": "ShippingRateSettings",
                  "orderPercentage": "0.10"
                },
                "transitTime": {
                  "@type": "ServicePeriod",
                  "duration": {
                    "@type": "QuantitativeValue",
                    "minValue": "2",
                    "maxValue": "3",
                    "unitCode": "DAY"
                  },
                  "businessDays": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday"
                  ]
                }
              }
           ]
        }
        // Other Organization-level properties
        // ...
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

## Guidelines

*OLD VERSION Google guidance, captured 2026-01-01, not current. From: Merchant shipping policy (ShippingService) structured data (https://developers.google.com/search/docs/appearance/structured-data/shipping-policy)*

For your shipping policy markup to be eligible for usage in Google Search, you must follow these guidelines:

- General structured data guidelines
- Search Essentials
- Technical guidelines

### Technical guidelines

-  We recommend placing shipping policy information on a single page on your site that describes the shipping policy of your business. You don't need to include it on every page of your site. Include the ShippingService structured data type under the Organization structured data type. For more information, see Organization markup.
-  If you have a non-standard shipping policy for a specific product, specify the OfferShippingDetails structured data type directly under the Offer structured data type. Note that the properties supported for offer-level shipping policies are a subset of the properties supported for organization-level shipping policies. See merchant listing markup for the subset of properties that are supported for product-level shipping policies.

## Structured data type definitions

*OLD VERSION Google guidance, captured 2026-01-01, not current. From: Merchant shipping policy (ShippingService) structured data (https://developers.google.com/search/docs/appearance/structured-data/shipping-policy)*

You must include the required properties for your structured data to be eligible for usage in Google Search. You can also include recommended properties to add more information about your shipping policies, which could provide a better user experience.

### ShippingService (nested under Organization using the hasShippingService property)

Use the following properties to describe the standard shipping services for your business.

 | Required properties

  | shippingConditions  |
ShippingConditions

 Specify the shipping cost and/or delivery times that apply for a particular set of conditions, for example, a product weight range, product dimensions, order value, or delivery location. A ShippingService can have multiple shippingConditions. If more than one ShippingConditions applies to a product, we'll use the lowest shipping cost for the product for the given situation and display that rate and the associated shipping speed to customers. If the shipping cost is the same, we'll use the shipping information with the fastest shipping speed.

 | Recommended properties

  | name  |
 Text

A unique name for your shipping service, if applicable. For example, "Standard Shipping".

  | description  |
 Text

A description of your shipping service, if applicable. This is typically more comprehensive than the name.

  | fulfillmentType  |
FulfillmentTypeEnumeration

How the product is delivered to the customer for this shipping service, if applicable.

- https://schema.org/FulfillmentTypeDelivery: This service ships the product to the customer's address (this is the default if this property is not specified).
- https://schema.org/FulfillmentTypeCollectionPoint: The product is shipped to a collection point for customer pickup.

  | handlingTime  |
ServicePeriod

Optional information about handling times (for example, in a warehouse) after receiving an order, if applicable.
 See also the list of ServicePeriod properties under the ShippingService type supported by Google.

  | validForMemberTier  |
 MemberProgramTier

 The loyalty program and tier that this shipping service is valid for, if applicable. You can specify multiple member tiers if the shipping settings are the same for all of the tiers.

 If you use the validForMemberTier property to designate member shipping benefits, you must also provide at least one regular (non-member) shipping service.

 The loyalty programs and tiers that you offer for your business can either be defined in your Merchant Center account or using the MemberProgram structured data type nested under Organization structured data on a separate page that defines your organization's administrative details and policies. See loyalty program markup for information on how to define the member programs and tiers for your organization.

Here's an example of the validForMemberTier property referencing a member program (member-plus) and tier (silver) defined in Merchant Center:

```
"validForMemberTier": {
  "@type": "MemberProgramTier",
  "name": "silver",
  "isTierOf": {
    "@type": "MemberProgram",
    "name": "member-plus"
  }
}
```

Here's an example of the validForMemberTier property referencing MemberProgramTier structured data nested under MemberProgram structured data, which is in turn nested under a Organization structured data type on a separate page. The MemberProgramTier instance is identified by the @id property specifying the unique resource identifier (URI) of its definition: https://www.example.com/com/member-plus#tier_silver:

```
"validForMemberTier": {
  "@id": "https://www.example.com/com/member-plus#tier_silver"
}
```

 This property is still in beta. Off-page MemberProgramTier structured data might not show up in Google Search right away.

#### ServicePeriod (for handling times)

 The ServicePeriod type is also used to specify transit times. When specifying transit times, the cutoffTime property is not used. For more information, see ServicePeriod for transit times.

 To specify shipping handling times, use the ServicePeriod type.

Here's an example of a ServicePeriod type where orders are processed Monday through Friday, with a cutoff time of 10:30 PM Eastern Standard Time. The duration of the handling time is between 0 and 2 days (where a handling time of 0 means orders are processed the same day if received before the cutoff time).

```
"handlingTime": {
  "@type": "ServicePeriod",
  "businessDays": [
    "https://schema.org/Monday",
    "https://schema.org/Tuesday",
    "https://schema.org/Wednesday",
    "https://schema.org/Thursday",
    "https://schema.org/Friday"
  ],
  "cutoffTime": "22:30:00-05:00",
  "duration": {
    "@type": "QuantitativeValue",
    "minValue": 0,
    "maxValue": 2,
    "unitCode": "DAY"
  }
}
```

 | Recommended properties

  | businessDays  |
DayOfWeek

The days of the week when received orders are processed, if applicable.

  | cutoffTime  |
Time

The time after which orders received on a day are not processed that same day, if applicable. For orders processed after cutoff time, one day gets added to the delivery time estimate. The time is indicated using the ISO-8601 time format, for example "23:30:00-05:00" represents 6:30 pm Eastern Standard Time (EST) which is 5 hours behind Coordinated Universal Time (UTC).

  | duration  |
QuantitativeValue

The delay between the receipt of an order and the goods leaving the warehouse, if applicable.

#### QuantitativeValue (for shipping handling times)

 Use the QuantitativeValue type to represent minimum and maximum order handling times. You must provide either value (for a fixed handling time) or maxValue (for an upper bound for handling time) together with the unitCode. minValue can optionally be provided to specify a lower bound for handling time.

 | Recommended properties

  | maxValue  |
Number

The maximum number of days. The value must be a non-negative, whole number.

  | minValue  |
Number

The minimum number of days, if applicable. The value must be a non-negative, whole number.

  | unitCode  |
Text

The units of the minimum/maximum values. The value must be DAY or d.

  | value  |
Number

The exact number of handling days, if known. The value must be a non-negative, whole number. If provided, minValue and maxValue must not be specified.

### ShippingConditions (nested under ShippingService using the shippingConditions property)

Use the following properties to describe the conditions and associated costs and transit times for a shipping service.

If no shipping destination is specified, the shipping conditions are applicable to all shipping destinations worldwide.

 | Recommended properties

  | doesNotShip  |
Boolean

If applicable, set this to true if shipping from a location in the specified shippingOrigin to a location in the specified shippingDestination isn't available for orders with the specified combination of weight, numItems, and orderValue conditions.

  | numItems  |
QuantitativeValue

The range of the number of products in the order for this shipping conditions object, if applicable. See also the list of QuantitativeValue properties related to the ShippingConditions type supported by Google.

  | orderValue  |
MonetaryAmount

The range of the cost of the order for this shipping conditions object, if applicable. See also the list of MonetaryAmount properties related to the ShippingConditions type supported by Google.

  | shippingDestination  |
 DefinedRegion

Indicates shipping destination, if applicable. See the list of DefinedRegion properties under the shippingDestination property supported by Google.

  | shippingOrigin  |
 DefinedRegion

Indicates shipping origin, if applicable. See the list of DefinedRegion properties under the shippingOrigin property supported by Google.

  | seasonalOverride  |
OpeningHoursSpecification

If applicable, use this property to specify a limited time period for which this shipping conditions object is valid. See also the list of OpeningHoursSpecification properties supported for the ShippingConditions type by Google.

  | shippingRate  |
ShippingRateSettings or MonetaryAmount

If applicable, use this property to specify the shipping cost for shipments from a location in the specified shippingOrigin to a location in the specified shippingDestination for orders with the specified combination of weight, numItems, and orderValue conditions. See also the list of ShippingRateSettings  properties and MonetaryAmount  properties supported for the ShippingConditions type by Google. This property should only be specified if doesNotShip is absent or set to false.

  | transitTime  |
ServicePeriod

If applicable, use to specify the expected transit time between leaving the shipping origin (typically a warehouse) and arriving at the shipping destination (typically the customer). Applies to shipments from a location in the specified shippingOrigin property to a location in the specified shippingDestination property for orders with the specified combination of weight, numItems, and orderValue conditions. See also the list of ServicePeriod properties supported by Google. This property should only be specified if the doesNotShip property is absent or set to false.
