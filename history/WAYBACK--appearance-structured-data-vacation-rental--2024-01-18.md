---
title: "Vacation rental (VacationRental) structured data"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/vacation-rental
current_page: https://developers.google.com/search/docs/appearance/structured-data/vacation-rental
google_last_updated: not shown
captured: 2024-01-18
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Vacation rental (VacationRental) structured data

 When you add structured data to your vacation rental listing pages, Google Search can show your listing in richer ways. Users can see listing information, such as the name, description, images, location, rating, reviews and more right in search results.

##  Before You Begin

*OLD VERSION Google guidance, captured 2024-01-18, not current. From: Vacation rental (VacationRental) structured data (https://developers.google.com/search/docs/appearance/structured-data/vacation-rental)*

 These instructions are intended for sites that have already connected with a Google Technical Account Manager and have access to the Hotel Center. If you are interested in integrating your vacation rental listings but have not yet been contacted by Google, please reach out using the vacation rental interest form.

 This feature is limited to sites that meet certain eligibility criteria and additional steps are required to complete the integration. To learn more about how to list your vacation rentals on Google, visit the integration starter guide.

##  How to add structured data

*OLD VERSION Google guidance, captured 2024-01-18, not current. From: Vacation rental (VacationRental) structured data (https://developers.google.com/search/docs/appearance/structured-data/vacation-rental)*

 Structured data is a standardized format for providing information about a page and classifying the page content. If you're new to structured data, you can learn more about how structured data works.

 Here's an overview of how to build, test, and release structured data. For a step-by-step guide on how to add structured data to a web page, check out the structured data codelab.

- Add the required properties. Based on the format you're using, learn where to insert structured data on the page.
 Using a CMS? It may be easier to use a plugin that's integrated into your CMS.
 Using JavaScript? Learn how to generate structured data with JavaScript.

- Follow the guidelines.
- Validate your code using the Rich Results Test and fix any critical errors. Consider also fixing any non-critical issues that may be flagged in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results).
- Deploy a few pages that include your structured data and use the URL Inspection tool to test how Google sees the page. Be sure that your page is accessible to Google and not blocked by a robots.txt file, the noindex tag, or login requirements. If the page looks okay, you can ask Google to recrawl your URLs.
Note: Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it.

- To keep Google informed of future changes, we recommend that you submit a sitemap. You can automate this with the Search Console Sitemap API.

##  Example

*OLD VERSION Google guidance, captured 2024-01-18, not current. From: Vacation rental (VacationRental) structured data (https://developers.google.com/search/docs/appearance/structured-data/vacation-rental)*

Here's an example of a simple vacation rental listing using JSON-LD.

```
<html>
  <head>
    <title>My Beautiful Vacation Rental</title>
    <script type="application/ld+json">
      {
        "@context": "https://schema.org",
        "@type": "VacationRental",
        "additionalType": "HolidayVillageRental",
        "brand": "my_brand_id",
        "containsPlace": {
          "@type": "Accommodation",
          "additionalType": "EntirePlace",
          "bed": [{
            "@type": "BedDetails",
            "numberOfBeds" : 1,
            "typeOfBed": "Queen"
          },
          {
            "@type": "BedDetails",
            "numberOfBeds" : 2,
            "typeOfBed": "Single"
          }],
         "occupancy": {
            "@type": "QuantitativeValue",
            "value" : 2
          },
          "amenityFeature": [
            {
              "@type": "LocationFeatureSpecification",
              "name": "ac",
              "value": true
            },
            {
              "@type": "LocationFeatureSpecification",
              "name": "airportShuttle",
              "value": true
            },
            {
             "@type": "LocationFeatureSpecification",
              "name": "balcony",
              "value": true
            },
            {
              "@type": "LocationFeatureSpecification",
              "name": "beachAccess",
              "value": true
            },
            {
              "@type": "LocationFeatureSpecification",
              "name": "childFriendly",
              "value": true
            }
          ],
          "floorSize": {
            "@type": "QuantitativeValue",
            "value" : 75,
            "unitCode": "MTK"
          },
          "numberOfBathroomsTotal": 1,
          "numberOfBedrooms": 3,
          "numberOfRooms": 5
        },
        "identifier": "abc123",
        "latitude": "42.12345",
        "longitude": "101.12345",
        "name": "My Beautiful Vacation Rental",
        "address": {
          "addressCountry": "US",
          "addressLocality": "Mountain View",
          "addressRegion": "California",
          "postalCode": "94043",
          "streetAddress": "1600 Amphitheatre Pkwy."
        },
        "aggregateRating": {
          "ratingValue": 4.5,
          "ratingCount": 10,
          "reviewCount": 3,
          "bestRating": 5
        },
        "image": [
          "https://example.com/mylisting/unit_image1.png",
          "https://example.com/mylisting/unit_image2.png",
          "https://example.com/mylisting/unit_image3.png",
          "https://example.com/mylisting/unit_image4.png",
          "https://example.com/mylisting/unit_image5.png",
          "https://example.com/mylisting/unit_image6.png",
          "https://example.com/mylisting/unit_image7.png",
          "https://example.com/mylisting/unit_image8.png"
        ],
        "checkinTime": "18:00:00+08:00",
        "checkoutTime": "11:00:00+08:00",
        "description": "A great Vacation Rental in the perfect neighborhood.",
        "knowsLanguage": ["en-US", "fr-FR"],
        "review": [{
          "@type": "Review",
          "reviewRating": {
            "@type": "Rating",
            "ratingValue": 4,
            "bestRating": 5
          },
          "author": {
            "@type": "Person",
            "name": "Lillian Ruiz"
          },
          "datePublished": "2022-12-01",
          "contentReferenceTime": "2022-11-17"
        },
        {
          "@type": "Review",
          "reviewRating": {
            "@type": "Rating",
            "ratingValue": "5",
            "bestRating": "5"
          },
          "author": {
            "@type": "Person",
            "name": "John S."
          },
          "datePublished": "2022-10-01",
          "contentReferenceTime": "2022-09-28"
        }
      ]
      }
    </script>
  </head>
  <body></body>
  </html>
```

## Eligibility guidelines

*OLD VERSION Google guidance, captured 2024-01-18, not current. From: Vacation rental (VacationRental) structured data (https://developers.google.com/search/docs/appearance/structured-data/vacation-rental)*

 You must follow these guidelines for your vacation rental structured data to be eligible for use in Google Search.

-  Vacation Rental Policies
-  Search Essentials
-  General structured data guidelines

 Warning: If your site violates one or more of these guidelines, then Google may take manual action against it. Once you have remedied the problem, you can submit your site for reconsideration.

##  Structured data type definitions

*OLD VERSION Google guidance, captured 2024-01-18, not current. From: Vacation rental (VacationRental) structured data (https://developers.google.com/search/docs/appearance/structured-data/vacation-rental)*

 The following tables list properties and usage for marking up vacation rental listings using schema.org/VacationRental. You must include the required properties for your structured data to be eligible for display. You can also include the recommended properties to add more information about your content, which will provide a better user experience.

###  VacationRental

 The full definition of VacationRental is available at schema.org/VacationRental.

  | Required properties

  |  containsPlace   |
  Accommodation

 A vacation rental listing must contain one Accommodation to markup additional details such as beds, occupancy, number of rooms, and amenityFeature properties.

  |  containsPlace.occupancy   |
  QuantitativeValue

Information about the maximum number of guests allowed to stay at the vacation rental listing.

```
"occupancy": {
  "@type": "QuantitativeValue",
  "value" : 5
  }
```

  |  containsPlace.occupancy.value   |
  Integer

The numerical value of guests allowed to stay at the vacation rental listing.

  |  identifier   |
  Text

A unique identifier for the property.

 Additional guidelines:

-  The identifier must be independent of the listing content; for example, it won't change when the property owner updates the listing name or number of bedrooms.
- The same identifier must be used for the same listing in different languages.

  |  image   |
 Repeated URL

One or more images of the listing. The listing must have a minimum of 8 photos (at least 1 image of each of the following: bedroom, bathroom, and common area).

 Additionally, follow the Property listing image requirements.

  |  latitude  (or geo.latitude)   |
  Number

 The latitude of the listing's location. Precision must be at least 5 decimal places.

  |  longitude  (or geo.longitude)   |
  Number

 The longitude of the listing's location. Precision must be at least 5 decimal places.

  |  name   |
  Text

The name of the vacation rental listing.

  | Recommended properties

  |  additionalType   |
  Text

 The type of vacation rental listing. Here are some suggested values:

- Apartment
- Bungalow
- Cabin
- Chalet
- Cottage
- Gite
- HolidayVillageRental
- House
- Villa
- VacationRental

 The full definitions of these values are in Categories for lodging businesses.

  |  address   |
  PostalAddress

Information about the street address of the listing. Include all properties that apply to your country.

```
"address": {
  "addressCountry": "US",
  "addressLocality": "Mountain View",
  "addressRegion": "California",
  "postalCode": "94043",
  "streetAddress": "1600 Amphitheatre Pkwy."
}
```

  |  address.addressCountry   |
  Text

The country of your vacation listing, using the two-letter ISO 3166-1 alpha-2 country code.

  |  address.addressLocality   |
  Text

The city of your vacation listing.

  |  address.addressRegion   |
  Text

The region of your vacation listing. For example, a state.

  |  address.postalCode   |
  Text

The postal code for your vacation listing.

  |  address.streetAddress   |
  Text

The full street address of your vacation listing.

  |  aggregateRating   |
  AggregateRating

 The average vacation rental rating is based on multiple ratings or reviews. Follow the review snippet guidelines and the list of required and recommended aggregate rating properties.

  |  brand   |
  Text

 The brand ID associated with this property. Read more about how to to associate your properties to brands and how link your brand icons and display names to respective brand IDs in the Hotel Center documentation.

  |  checkinTime   |
  Time

 The earliest time someone may check into a lodging establishment in ISO 8601 format.

Example: 14:30:00+08:00

  |  checkoutTime   |
  Time

The latest time someone may check into a lodging establishment in ISO 8601 format.

Example: 14:30:00+08:00

  |  containsPlace.additionalType   |
  Text

 The type of room for this accommodation. Use one of the following values:

- EntirePlace
- PrivateRoom
- SharedRoom

  |  containsPlace.amenityFeature   |
 Repeated amenityFeature

Whether the property has a certain feature or amenity. Boolean examples follow this pattern:

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "featureName",
  "value": true
}
```
 Boolean values
Use one of the following values for the amenityFeature.name property. The values must be in English, even for non-English listings.

  |  ac   |
Whether the property has air conditioning.

  |  airportShuttle   |
Whether the host provides transportation to and from airport or other terminals.

  |  balcony   |
Whether the property has a balcony.

  |  beachAccess   |
Whether the property has access to a public beach close to the property.

  |  kidsFriendly   |
Whether the property is suitable for children.

  |  crib   |
Whether the property provides a crib.

  |  elevator   |
Whether the property has an elevator.

  |  fireplace   |
Whether the property has a fireplace.

  |  freeBreakfast   |
Whether the property has breakfast included.

  |  gymFitnessEquipment   |
Whether the property has a gym or fitness equipment.

  |  heating   |
Whether the property has heating.

  |  hotTub   |
Whether the property has a hot tub.

  |  instantBookable   |
 Whether the property is instantly bookable through the checkout process. The alternative is waiting for approval.

  |  ironingBoard   |
Whether the property has ironing boards available.

  |  kitchen   |
Whether the property has a kitchen.

  |  microwave   |
Whether the property has a microwave available.

  |  outdoorGrill   |
Whether the property has a grill.

  |  ovenStove   |
Whether the property has an oven or a stove.

  |  patio   |
Whether the property has a patio.

  |  petsAllowed   |
Whether the guest is allowed to bring a pet to the property.

You can use the containsPlace.petsAllowed property instead of this field.

  |  pool   |
Whether the property has a pool.

  |  privateBeachAccess   |
Whether the property has dedicated access to a non-public beach.

  |  selfCheckinCheckout   |
Whether the property supports self checkin and checkout.

  |  smokingAllowed   |
Whether smoking is allowed in the unit.

You can use the containsPlace.smokingAllowed property instead of this field.

  |  tv   |
Whether the property has a TV.

  |  washerDryer   |
Whether the property has laundry appliances.

  |  wheelchairAccessible   |
Whether the property is wheelchair accessible.

  |  wifi   |
Whether the property has wifi.

Non-boolean values

We also support the following non-boolean name and value pairs for amenityFeature. Both values must be in English, even for non-English listings.

Non-boolean values follow this pattern:

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "featureName",
  "value": "detail"
  }
```

  |

internetType

   |
 The type of internet available on the property. Here are some suggested values:

- Free
- Paid
- None

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "internetType",
  "value": "Free"
}
```

  |
parkingType
    |
 The type of parking available on the property. Here are some suggested values:

- Free
- Paid
- None

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "parkingType",
  "value": "Free"
}
```

  |   poolType    |
 The type of pool available on the property. Here are some suggested values:

- Indoor
- Outdoor
- None

Only English strings are supported.

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "poolType",
  "value": "Outdoor"
}
```

  |
licenseNum
    |
 The license number (tourist or business) required to be shown for properties in certain regions of the world. It could be repeated and, if multiple licenses exist, we suggest adding the authority of the license as context (for example: Paris: 123456ABC).

```
"amenityFeature": {
  "@type": "LocationFeatureSpecification",
  "name" : "licenseNum",
  "value": "Paris: 123456ABC"
}
```

  |  containsPlace.bed   |
 Repeated BedDetails

 Information about the type and number of beds in the listing.

```
"bed": [{
  "@type": "BedDetails",
  "numberOfBeds" : 1,
  "typeOfBed": "Queen"
  },
  {
  "@type": "BedDetails",
  "numberOfBeds" : 2,
  "typeOfBed": "Single"
  }]
```

  |  containsPlace.bed.numberOfBeds   |
 Integer

 The number of beds in the listing.

  |  containsPlace.bed.typeOfBed   |
 Text

 The type of beds in the listing. Here are some suggested values:

- CaliforniaKing
- King
- Queen
- Full
- Double
- SemiDouble
- Single

  |  containsPlace.floorSize   |
  QuantitativeValue

Size of the accommodation. It must be specified using unitCode property values:

- For square feet: FTK or SQFT
- For square meters: MTK or SQM

```
"floorSize": {
  "@type": "QuantitativeValue",
  "value" : 75,
  "unitCode": "MTK"
  }

```

  |  containsPlace.numberOfBathroomsTotal   |
  Integer

 The total bathrooms in the listing. Follow real estate conventions as documented in RESO and use the simple sum of the number of bathrooms. For example, for a property with two full bathrooms and one half bathroom, the total number of bathrooms is 2.5.

  |  containsPlace.numberOfBedrooms   |
  Integer

The total number of bedrooms in the listing.

  |  containsPlace.numberOfRooms   |
  Integer

The total number of rooms in the listing.

  |  description   |
  Text

A description of the property.

  |  knowsLanguage   |
  Repeated Text

 The languages the host can speak. Use language codes from the IETF BCP 47 standard, such as en-US or fr-FR.

  |  review   |
  Repeated Review

 One or more user reviews of the listing. Follow the review snippet guidelines and the list of required and recommended review properties.

Note: For vacation rentals, the review.datePublished is a required field.

```
"review": {
  "@type": "Review",
  "reviewRating": {
    "@type": "Rating",
    "ratingValue": "4",
    "bestRating": "5"
  },
  "datePublished": "2023-02-09"
  "author": {
    "@type": "Person",
    "name": "Lillian R"
  }
}
```

  |  review.contentReferenceTime   |
  DateTime

This property is required for vacation listings located in France.

The start date of the author's stay.
