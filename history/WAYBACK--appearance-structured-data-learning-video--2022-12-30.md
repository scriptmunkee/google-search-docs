---
title: "Learning video (LearningResource, VideoObject, Clip) structured data"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/learning-video
current_page: none
google_last_updated: not shown
captured: 2022-12-30
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Learning video (LearningResource, VideoObject, Clip) structured data

 Google Search is an entry point for students and teachers to discover and watch educational videos. When you explicitly provide learning-specific information with structured data, such as the educational level and concept and skills covered in the video, Google can better understand the content in your video, and provide an enhanced experience to help learners find the right content.

## Feature availability

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

 The Learning Video rich result is available in English in all regions where Google Search is available. The feature is only available when searching for academic learning content on desktop and mobile.

## Examples

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

### Single Learning Video

Here's an example of a single Learning Video.

```
<html>
  <head>
    <title>Learning video markup example</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": ["VideoObject", "LearningResource"],
      "name": "An introduction to Genetics",
      "description": "Explanation of the basics of Genetics for beginners.",
      "learningResourceType": "Concept Overview",
      "educationalLevel": "High school (US)",
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "uploadDate": "2016-03-31T08:00:00+08:00"
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

### Learning Video with multiple clips

Here's an example of a Learning Video that has three clips: two clips for walking through the problem, and one clip for an overview of the concept.

```
<html>
  <head>
    <title>Learning video and clips markup example</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": ["VideoObject", "LearningResource"],
      "name": "An introduction to XYZ",
      "description": "Solving equations using exponent properties",
      "educationalLevel": "High school (US)",
      "educationalAlignment": {
        "@type": "AlignmentObject",
        "educationalFramework": "Common Core",
        "targetName": "HSA-SSE.B.3",
        "targetUrl": "https://www.corestandards.org/Math/Content/HSA/SSE/#CCSS.Math.Content.HSA.SSE.B.3"
      },
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "hasPart": [{
        "@type": ["Clip", "LearningResource"],
        "learningResourceType": "Concept Overview",
        "name": "Understanding exponents",
        "startOffset": 40,
        "endOffset": 120,
        "url": "https://www.example.com/example?t=501"
      },{
        "@type": ["Clip", "LearningResource"],
        "learningResourceType": "Problem Walkthrough",
        "name": "Example problem 1: suspended wires",
        "text": "Consider a weight suspended from two wires as shown in Figure. Find the tension in each wire.",
        "startOffset": 150,
        "endOffset": 225,
        "url": "https://www.example.com/example?t=30"
      },{
        "@type": ["Clip", "LearningResource"],
        "learningResourceType": "Problem Walkthrough",
        "name": "Example problem 2: exponents",
        "text": "Consider a weight suspended from five wires as shown in Figure. Find the tension in one wire.",
        "startOffset": 275,
        "endOffset": 500,
        "url": "https://www.example.com/example?t=201"
      }],
      "uploadDate": "2018-03-31T08:00:00+08:00"
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

### Problem Walkthrough video

 This example shows all the properties that must be added to the Learning Videos markup to make it a valid Problem Walkthrough video.

```
<html>
  <head>
    <title>Problem Walkthrough Learning Video example</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": ["VideoObject", "LearningResource"],
      "name": "Mechanics problem for Grade 10",
      "description": "Video walks through solution for problems in mechanics.",
      "learningResourceType": "Problem Walkthrough",
      "text": "Three balls have a mass of 2kg, 4kg and 6kg each. Find the relative velocity after collision.",
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "uploadDate": "2016-03-31T08:00:00+08:00"
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

### Multiple Problem Walkthrough clips

Here's an example of webpage with multiple Problem Walkthrough clips. This example shows all the properties that must be added to the Learning Videos markup at video and clip level to make it a valid Problem Walkthrough clip markup.

```
<html>
  <head>
    <title>Problem Walkthrough in clips in Learning Videos markup</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": ["VideoObject", "LearningResource"],
      "name": "An introduction to XYZ",
      "description": "Solving equations using exponent properties",
      "learningResourceType": "Problem Walkthrough",
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "text": "Three balls have a mass of 2kg, 4kg and 6kg each. Find the relative velocity after collision.",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
      ],
      "hasPart": [{
        "@type": ["Clip", "LearningResource"],
        "learningResourceType": "Problem Walkthrough",
        "name": "Example problem 1: suspended wires",
        "text": "Consider a weight suspended from two wires. Find the tension in each wire.",
        "startOffset": 150,
        "endOffset": 225,
        "url": "https://www.example.com/example?t=150"
      },{
        "@type": ["Clip", "LearningResource"],
        "learningResourceType": "Problem Walkthrough",
        "name": "Example problem 2: exponents",
        "text": "Consider a weight suspended from five wires. Find the tension in one wire.",
        "startOffset": 275,
        "endOffset": 500,
        "url": "https://www.example.com/example?t=275"
      }],
      "uploadDate": "2018-03-31T08:00:00+08:00"
    }
    </script>
  </head>
  <body>
  </body>
</html>
```

##  How to add structured data

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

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

## Guidelines

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

 For your page to be eligible for Learning Video rich results, you must follow these guidelines:

 Warning: If your site violates one or more of these guidelines, then Google may take manual action against it. Once you have remedied the problem, you can submit your site for reconsideration.

- General structured data guidelines
- Search Essentials
- Video best practices
- Video sitemap guidelines
- Technical guidelines

## Technical guidelines

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

- In addition to Learning Video markup, you must add the VideoObject required and recommended properties.
- The video must be publicly available to watch without a subscription.
- The total video duration must be a minimum of 30 seconds.
- Learning Video markup must be added to a page where users can watch the video. It's a bad user experience to point users to a page where they can't watch the video.

## Structured data type definitions

*OLD VERSION Google guidance, captured 2022-12-30, not current. From: Learning video (LearningResource, VideoObject, Clip) structured data (https://developers.google.com/search/docs/appearance/structured-data/learning-video)*

 The full definition of VideoObject and LearningResource is available on schema.org VideoObject and LearningResource.

 You must include the required properties for your content to be eligible for display as a Learning Video rich results. You can also include the recommended properties to add more information about your content, which could provide a better user experience.

### Learning Video [VideoObject, LearningResource]

 Learning Video markup is intended to give more visibility into the educational contents of the video. The markup can hold information about the various concepts and skills taught in the video.

 Use the [VideoObject, LearningResource] type for Learning Videos. In addition to the VideoObject required and recommended properties, add the following properties for Learning Videos.

  | Required properties

  | educationalAlignment   |
 AlignmentObject

You must provide at least one of the following properties: educationalLevel, educationalAlignment, or learningResourceType.

 The official standard code, class, or exam associated with the content. Only use this property if your content is aligned with a specific standard or exam. If not, only use the educationalLevel property. If you include the educationalAlignment property, add the following properties (as applicable):

- educationalAlignment.educationalFramework
- educationalAlignment.targetName
- educationalAlignment.targetUrl

Examples:

```
"educationalAlignment":
            {
              "@type": "AlignmentObject",
              "educationalFramework": "Common Core",
              "targetName": "CCSS.MATH.CONTENT.7.SP.B.4",
              "targetUrl": "https://www.corestandards.org/Math/Content/7/SP/B/4/"
            }
```

```
"educationalAlignment":
            {
              "@type": "AlignmentObject",
              "educationalFramework": "NCERT",
              "targetUrl": "https://ncert.nic.in/"
            }
```

  | educationalLevel  |
Text

You must provide at least one of the following properties: educationalLevel, educationalAlignment, or learningResourceType.

The target education level for the video. Set the target education level to either an academic or non-academic value.

Academic values:

 Each country has its own academic system. Set the educationalLevel to one of the supported academic level values, based on the applicable country for the video.

   View all Algeria Argentina Australia Austria Azerbaijan Bahrain Bangladesh Belarus Belgium Bolivia Bosnia and Herzegovina Brazil Bulgaria Canada Chile Colombia Costa Rica Croatia Cyprus Czechia Denmark Dominican Republic Ecuador Egypt El Salvador Estonia Finland France Georgia Germany Ghana Greece Guatemala Honduras Hong Kong Hungary Iceland India Indonesia Iraq Ireland Israel Italy Jamaica Japan Jordan Kazakhstan Kenya Kuwait Latvia Lebanon Libya Liechtenstein Lithuania Luxembourg Malaysia Malta Mexico Montenegro Morocco Nepal Netherlands New Zealand Nicaragua Nigeria North Macedonia Norway Oman Pakistan Panama Papua New Guinea Paraguay Peru Philippines Poland Portugal Puerto Rico Qatar Romania Russia Saudi Arabia Senegal Serbia Singapore Slovakia Slovenia South Africa South Korea Spain Sri Lanka Sweden Switzerland Taiwan Tanzania Thailand Tunisia Turkey Uganda Ukraine United Arab Emirates United States Venezuela Vietnam Yemen Zimbabwe

  | Country  | Supported values

  | Algeria  |

- Upper Secondary School (DZ)
- Grade 10 (DZ)
- Grade 11 (DZ)
- Grade 12 (DZ)
- Higher Education (DZ)

  | Argentina  |

- Higher Education (AR)

  | Australia  |

- Senior Secondary School (AU)
- Year 11 (AU)
- Year 12 (AU)
- University (AU)

  | Austria  |

- Upper Secondary Level (AT)
- 9th Grade (AT)
- 10th Grade (AT)
- 11th Grade (AT)
- 12th Grade (AT)
- Tertiary Level (AT)

  | Azerbaijan  |

- Full Secondary Education (AZ)
- 10th Grade (AZ)
- 11th Grade (AZ)
- Higher Education (AZ)

  | Bahrain  |

- Secondary Stage (BH)
- Grade 10 (BH)
- Grade 11 (BH)
- Grade 12 (BH)
- Higher Education (BH)

  | Bangladesh  |

- Secondary Education (BD)
- Grade IX (BD)
- Grade X (BD)
- Higher Secondary Education (BD)
- Grade XI (BD)
- Grade XII (BD)
- Tertiary Education (BD)

  | Belarus  |

- General Upper Secondary Education (BY)
- Grade 10 (BY)
- Grade 11 (BY)
- 12th Grade (BY)
- Higher Education (BY)

  | Belgium  |

- Higher Education (BE)

  | Bolivia  |

- Upper Secondary Education (BO)
- 9th Grade (BO)
- 10th Grade (BO)
- 11th Grade (BO)
- 12th Grade (BO)
- Higher Education (BO)

  | Bosnia and Herzegovina  |

- Secondary Education (BA)
- Grade 10 (BA)
- Grade 11 (BA)
- Grade 12 (BA)
- Grade 13 (BA)
- Tertiary Education (BA)

  | Brazil  |

- High School (BR)
- 1st grade (High School) (BR)
- 2nd grade (High School) (BR)
- 3rd grade (High School) (BR)
- Higher Education (BR)

  | Bulgaria  |

- Secondary Education (BG)
- 8th Grade (BG)
- 9th Grade (BG)
- 10th Grade (BG)
- 11th Grade (BG)
- 12th Grade (BG)
- Higher Education (BG)

  | Canada  |

- Secondary Education (CA)
- Grade 10 (CA)
- Grade 11 (CA)
- Grade 12 (CA)
- Tertiary Education (CA)

  | Chile  |

- Secondary Education (CL)
- 9th Grade (CL)
- 10th Grade (CL)
- 11th Grade (CL)
- 12th Grade (CL)
- Higher Education (CL)

  | Colombia  |

- High School Education (CO)
- 10th Grade (CO)
- 11th Grade (CO)
- Tertiary (CO)

  | Costa Rica  |

- Higher Education (CR)

  | Croatia  |

- Secondary education (HR)
- 9th Grade (HR)
- 10th Grade (HR)
- 11th Grade (HR)
- 12th Grade (HR)
- Higher Education (HR)

  | Cyprus  |

- Higher Education (CY)

  | Czechia  |

- Upper Secondary Education (CZ)
- Grade 10 (CZ)
- Grade 11 (CZ)
- Grade 12 (CZ)
- Higher Education (CZ)

  | Denmark  |

- Upper Secondary Education (DK)
- 11th Grade (DK)
- 12th Grade (DK)
- Higher Education (DK)

  | Dominican Republic  |

- Secondary School (DO)
- Grade 1 (Secondary School) (DO)
- Grade 2 (Secondary School) (DO)
- Grade 3 (Secondary School) (DO)
- Grade 4 (Secondary School) (DO)
- Higher Education (DO)
- Doctorate (DO)

  | Ecuador  |

- Tertiary Education (EC)

  | Egypt  |

- Secondary Education (EG)
- Grade 10 (EG)
- Grade 11 (EG)
- Grade 12 (EG)
- Higher Education (EG)

  | El Salvador  |

- 3rd Cycle (SV)
- 7th Grade (SV)
- 8th Grade (SV)
- 9th Grade (SV)
- Middle Education (SV)
- 10th Grade (SV)
- 11th Grade (SV)
- Higher Education (SV)

  | Estonia  |

- Secondary Education (EE)
- 10th Grade (EE)
- 11th Grade (EE)
- 12th Grade (EE)
- Higher Education (EE)

  | Finland  |

- Upper Secondary Education (FI)
- 10th Grade (FI)
- 11th Grade (FI)
- 12th Grade (FI)
- Higher Education (FI)

  | France  |

- Lycée (FR)
- Seconde (FR)
- Première (FR)
- Terminale (FR)

  | Georgia  |

- Secondary Education (GE)
- Grade 10 (GE)
- Grade 11 (GE)
- Grade 12 (GE)
- Tertiary Education (GE)

  | Germany  |

- University (DE)

  | Ghana  |

- Senior Secondary School (GH)
- Grade 10 (GH)
- Grade 11 (GH)
- Grade 12 (GH)
- Higher Education (GH)

  | Greece  |

- Upper Secondary School (GR)
- 1st Grade (Lyceum) (GR)
- 2nd Grade (Lyceum) (GR)
- 3rd Grade (Lyceum) (GR)
- Tertiary Education (GR)

  | Guatemala  |

- Lower Secondary (GT)
- Grade 7 (GT)
- Grade 8 (GT)
- Grade 9 (GT)
- Upper Secondary (GT)
- Grade 10 (GT)
- Grade 11 (GT)
- Grade 12 (GT)
- Higher Education (GT)

  | Honduras  |

- Upper Secondary Education (HN)
- 10th Grade (HN)
- 11th Grade (HN)
- 12th Grade (HN)
- Tertiary Education (HN)

  | Hong Kong  |

- Senior Secondary (HK)
- Secondary 4 (HK)
- Secondary 5 (HK)
- Secondary 6 (HK)
- University (HK)

  | Hungary  |

- Upper Secondary Education (HU)
- 9th Grade (HU)
- 10th Grade (HU)
- 11th Grade (HU)
- 12th Grade (HU)
- 13th Grade (HU)
- Higher Education (HU)

  | Iceland  |

- Upper Secondary Education (IS)
- 11th Grade (IS)
- 12th Grade (IS)
- 13th Grade (IS)
- Higher Education (IS)

  | India  |

- Secondary School (IN)
- Class 9 (IN)
- Class 10 (IN)
- Senior Secondary School (IN)
- Class 11 (IN)
- Class 12 (IN)
- Undergraduate college (IN)
- Post-graduate college (IN)

  | Indonesia  |

- High School (ID)
- 10th Grade (ID)
- 11th Grade (ID)
- 12th Grade (ID)
- Tertiary Education (ID)

  | Iraq  |

- Preparatory Education (IQ)
- Tenth Grade (IQ)
- Eleventh Grade (IQ)
- Twelfth Grade (IQ)
- Higher Education (IQ)

  | Ireland  |

- Junior Cycle (IE)
- First Year (IE)
- Second Year (IE)
- Third Year (IE)
- Senior Cycle (IE)
- Transition Year (IE)
- Fifth Year (IE)
- Sixth Year (IE)
- University (IE)

  | Israel  |

- Secondary School (IL)
- Grade 10 (IL)
- Grade 11 (IL)
- Grade 12 (IL)
- University (IL)
- Doctorate (IL)

  | Italy  |

- Upper Secondary Education (IT)
- 1st upper (IT)
- 2nd upper (IT)
- 3rd upper (IT)
- 4th upper (IT)
- 5th upper (IT)
- Higher Education (IT)

  | Jamaica  |

- Tertiary Education (JM)

  | Japan  |

- Upper Secondary School (JP)
- Grade 1 (upper secondary) (JP)
- Grade 2 (upper secondary) (JP)
- Grade 3 (upper secondary) (JP)
- Higher Education (JP)

  | Jordan  |

- Secondary Education (JO)
- Grade 11 (JO)
- Grade 12 (JO)
- Higher Education (JO)
- Doctorate (JO)

  | Kazakhstan  |

- Upper Secondary School (KZ)
- Grade 10 (KZ)
- Grade 11 (KZ)
- Tertiary Institutions (KZ)

  | Kenya  |

- High School (KE)
- Standard 9 (KE)
- Standard 10 (KE)
- Standard 11 (KE)
- Standard 12 (KE)
- Higher Education (KE)

  | Kuwait  |

- Secondary Education (KW)
- Grade 10 (KW)
- Grade 11 (KW)
- Grade 12 (KW)
- Higher Education (KW)

  | Latvia  |

- Senior Secondary Education (LV)
- Grade 10 (LV)
- Grade 11 (LV)
- Grade 12 (LV)
- Higher Education (LV)

  | Lebanon  |

- Secondary Education (LB)
- Grade 10 (LB)
- Grade 11 (LB)
- Grade 12 (LB)
- Tertiary Education (LB)

  | Libya  |

- Secondary Education (LY)
- Grade 10 (LY)
- Grade 11 (LY)
- Grade 12 (LY)
- Tertiary Education (LY)

  | Liechtenstein  |

- High School (LI)
- 10th Grade (LI)
- 11th Grade (LI)
- 12th Grade (LI)
- Tertiary Education (LI)

  | Lithuania  |

- Upper Secondary Education (LT)
- Grade 11 (LT)
- Grade 12 (LT)
- Higher Education (LT)

  | Luxembourg  |

- Upper Secondary Education (LU)
- 4 G (LU)
- 3 G (LU)
- 2 G (LU)
- 1 G (LU)
- Higher Education (LU)

  | Malaysia  |

- Pre-university (MY)
- Lower Form 6 (MY)
- Upper Form 6 (MY)
- Post-secondary Education (MY)

  | Malta  |

- Post-Secondary Education (MT)
- Tertiary Education (MT)
- Postgraduate Education (MT)

  | Mexico  |

- Upper Secondary Education (MX)
- Grade 10 (MX)
- Grade 11 (MX)
- Grade 12 (MX)
- Tertiary Education (MX)

  | Montenegro  |

- Secondary Education (ME)
- Grade 10 (ME)
- Grade 11 (ME)
- Grade 12 (ME)
- Grade 13 (ME)
- Higher Education (ME)

  | Morocco  |

- Upper Secondary (MA)
- Grade 10 (MA)
- Grade 11 (MA)
- Grade 12 (MA)
- Tertiary (MA)

  | Nepal  |

- Secondary (NP)
- Year 9 (NP)
- Year 10 (NP)
- Senior Higher Secondary (NP)
- Year 11 (NP)
- Year 12 (NP)

  | Netherlands  |

- Higher Education (NL)

  | New Zealand  |

- Year 9-13 Secondary School (NZ)
- Year 9 (NZ)
- Year 10 (NZ)
- Year 11 (NZ)
- Year 12 (NZ)
- Year 13 (NZ)
- University (NZ)
- Doctorate (NZ)

  | Nicaragua  |

- Higher Secondary Education (NI)
- Grade 10 (NI)
- Grade 11 (NI)
- Tertiary Education (NI)

  | Nigeria  |

- Senior Secondary Education (NG)
- Grade 10 (NG)
- Grade 11 (NG)
- Grade 12 (NG)
- University (NG)
- Doctorate (NG)

  | North Macedonia  |

- Secondary Education (MK)
- Grade 9 (MK)
- Grade 10 (MK)
- Grade 11 (MK)
- Grade 12 (MK)
- Higher Education (MK)

  | Norway  |

- Lower Secondary School (NO)
- 8th Grade (NO)
- 9th Grade (NO)
- 10th Grade (NO)
- Upper Secondary School (NO)
- VG1 (NO)
- VG2 (NO)
- VG3 (NO)
- Higher Education (NO)

  | Oman  |

- Secondary Education (OM)
- Grade 11 (OM)
- Grade 12 (OM)
- Higher Education (OM)
- Doctorate (OM)

  | Pakistan  |

- High School (PK)
- Class 9 (PK)
- Class 10 (PK)
- Higher Secondary School (PK)
- Class 11 (PK)
- Class 12 (PK)
- University (PK)

  | Panama  |

- Second Step of Secondary Level (PA)
- Grade Ten (PA)
- Grade Eleven (PA)
- Grade Twelve (PA)
- Higher Education (PA)

  | Papua New Guinea  |

- Middle (PG)
- Grade 7 (PG)
- Grade 8 (PG)
- Grade 9 (PG)
- Grade 10 (PG)
- Secondary (PG)
- Grade 11 (PG)
- Grade 12 (PG)
- Tertiary (PG)

  | Paraguay  |

- Upper Secondary Education (PY)
- 10th Grade (PY)
- 11th Grade (PY)
- 12th Grade (PY)
- Tertiary Education (PY)

  | Peru  |

- Higher Education (PE)

  | Philippines  |

- Senior High School (PH)
- Grade 11 (PH)
- Grade 12 (PH)
- Tertiary Education (PH)

  | Poland  |

- Upper Secondary Education (PL)
- Grade 1 (high school) (PL)
- Grade 2 (high school) (PL)
- Grade 3 (high school) (PL)
- Grade 4 (high school) (PL)
- Higher Education (PL)

  | Portugal  |

- Secondary Education (PT)
- 10th Year (PT)
- 11th Year (PT)
- 12th Year (PT)
- Tertiary Education (PT)

  | Puerto Rico  |

- High School (PR)
- Tenth Grade (PR)
- Eleventh Grade (PR)
- Twelfth Grade (PR)
- Higher Education (PR)

  | Qatar  |

- Secondary Education (QA)
- Grade 10 (QA)
- Grade 11 (QA)
- Grade 12 (QA)
- University (QA)
- Doctorate (QA)

  | Romania  |

- Secondary School (RO)
- Class IX (RO)
- Class X (RO)
- Class XI (RO)
- Class XII (RO)
- Higher Education (RO)

  | Russia  |

- Secondary General Education (RU)
- Tenth Grade (RU)
- Eleventh Grade (RU)
- Postsecondary and Tertiary Education (RU)

  | Saudi Arabia  |

- Secondary Education (SA)
- Grade 10 (SA)
- Grade 11 (SA)
- Grade 12 (SA)
- Tertiary Education (SA)

  | Senegal  |

- Upper Secondary Education (SN)
- Grade 11 (SN)
- Grade 12 (SN)
- Grade 13 (SN)
- Tertiary Education (SN)

  | Serbia  |

- Secondary-High School (RS)
- Year 1 (RS)
- Year 2 (RS)
- Year 3 (RS)
- Year 4 (RS)
- Higher Education (RS)

  | Singapore  |

- Secondary Education (SG)
- Secondary 1 (SG)
- Secondary 2 (SG)
- Secondary 3 (SG)
- Secondary 4 (SG)
- Secondary 5 (SG)
- Post-secondary Education (SG)

  | Slovakia  |

- High School (SK)
- 1st Grade (High School) (SK)
- 2nd Grade (High School) (SK)
- 3rd Grade (High School) (SK)
- 4th Grade (High School) (SK)
- Post-Secondary Education (SK)

  | Slovenia  |

- Upper Secondary Education (SI)
- Grade 10 (SI)
- Grade 11 (SI)
- Grade 12 (SI)
- Grade 13 (SI)
- Tertiary Education (SI)

  | South Africa  |

- Further Education and Training (ZA)
- Grade 10 (ZA)
- Grade 11 (ZA)
- Grade 12 (ZA)
- Higher Education and Training (ZA)

  | South Korea  |

- High School (KR)
- 1st Grade (KR)
- 2nd Grade (KR)
- 3rd Grade (KR)
- Higher Education (KR)

  | Spain  |

- Upper Secondary Education (ES)
- Grade 11 (ES)
- Grade 12 (ES)
- Tertiary education (ES)

  | Sri Lanka  |

- Senior Secondary (LK)
- Grade 10 (LK)
- Grade 11 (LK)
- Collegiate (LK)
- Grade 12 (LK)
- Grade 13 (LK)
- Tertiary Education (LK)

  | Sweden  |

- Upper Secondary Education (SE)
- 1st Grade (SE)
- 2nd Grade (SE)
- 3rd Grade (SE)
- University (SE)

  | Switzerland  |

- Upper Secondary Level (CH)
- Grade-1 (CH)
- Grade-2 (CH)
- Grade-3 (CH)
- Tertiary Level (CH)

  | Taiwan  |

- Senior High School (TW)
- 10th Grade (TW)
- 11th Grade (TW)
- 12th Grade (TW)
- Tertiary Education (TW)

  | Tanzania  |

- Lower Secondary (TZ)
- Grade 8 (TZ)
- Grade 9 (TZ)
- Grade 10 (TZ)
- Grade 11 (TZ)
- Grade 12 (TZ)
- Upper Secondary (TZ)
- University (TZ)
- Doctorate (TZ)

  | Thailand  |

- Upper Secondary (TH)
- Tenth Grade (TH)
- Eleventh Grade (TH)
- Twelfth Grade (TH)
- Higher Education (TH)

  | Tunisia  |

- Secondary Education (TN)
- Tenth Grade (TN)
- Eleventh Grade (TN)
- Twelfth Grade (TN)
- Tertiary Education (TN)

  | Turkey  |

- High School (TR)
- 9th Grade (TR)
- 10th Grade (TR)
- 11th Grade (TR)
- 12th Grade (TR)
- Higher Education (TR)

  | Uganda  |

- Lower Secondary Education (UG)
- Eighth Grade (UG)
- Ninth Grade (UG)
- Tenth Grade (UG)
- Eleventh Grade (UG)
- Upper Secondary Education (UG)
- Twelfth Grade (UG)
- Thirteenth Grade (UG)
- Post-Secondary Education (UG)

  | Ukraine  |

- Secondary Last School (UA)
- 10th Grade (UA)
- 11th Grade (UA)
- 12th Grade (UA)
- Higher Education (UA)

  | United Arab Emirates  |

- Secondary Level (AE)
- Grade 9 (AE)
- Grade 10 (AE)
- Grade 11 (AE)
- Grade 12 (AE)
- Higher Education (AE)

  | United States  |

- High School (US)
- Ninth Grade (US)
- Tenth Grade (US)
- Eleventh Grade (US)
- Twelfth Grade (US)
- College (US)
- Graduate School (US)

  | Venezuela  |

- Diversified Education (VE)
- Grade 10 (VE)
- Grade 11 (VE)
- Grade 12 (VE)
- Higher Education School (VE)

  | Vietnam  |

- Upper Secondary Education (VN)
- Tenth Grade (VN)
- Eleventh Grade (VN)
- Twelfth Grade (VN)
- Higher Education (VN)

  | Yemen  |

- Secondary Education (YE)
- Grade 10 (YE)
- Grade 11 (YE)
- Grade 12 (YE)
- University Education (YE)

  | Zimbabwe  |

- Secondary Education (ZW)
- Grade 8 (ZW)
- Grade 9 (ZW)
- Grade 10 (ZW)
- Grade 11 (ZW)
- Grade 12 (ZW)
- Grade 13 (ZW)
- Tertiary Education (ZW)

Example:

```
"educationalLevel": "10th Grade (AR)"
```

Nonacademic values:

 Only one of these nonacademic values may be specified as educationalLevel.

- Beginner: No prior knowledge is needed to understand the content
- Intermediate: Some knowledge might be needed to understand the content
- Advanced: This content is targeted towards advanced learners that have prior knowledge in the topic

```
"educationalLevel": "Beginner"
```

  | learningResourceType  |
Text

You must provide at least one of the following properties: educationalLevel, educationalAlignment, or learningResourceType.

 The type of contents in the video based on what the video tries to accomplish. This property can be used at the video level (if the video has only one content type) or at the clip level (if the video has more than one content type). The list below gives some examples of acceptable values. If your video doesn't fit in any of these values, you can create a new one, as we are considering new values to support. Note that if the value is not set to one listed below, the learning type information may not be used in any search features.

- Concept overview: The video is explaining a topic or concept.
- Problem walkthrough: The video shows the method or steps to solve an academic problem, such as a math or science word problem.
- Real life application: The video shows how a concept is applied or used in real life.
-  Activity: The video shows a demonstration or application of a learning activity, such as an example, an improv game, a concept map, a peer review, or a forced debate.
- Science experiment: The video shows a science experiment.
- Lecture: The video shows a class, lecture, or webinar.
-  How-to: The video provides a method or series of steps to do something. For video that are solving procedural STEM problems, use the Problem walkthrough type.
- Tips: The video is sharing tips and tricks.

```
"learningResourceType": "Problem walkthrough"
```

  | Recommended properties

  |  educationalAlignment.educationalFramework   |
Text

The name of the official standard associated with the content.

```
"educationalFramework": "Common Core"
```

  | educationalAlignment.targetName  |
Text

 The standard code or node (for example, CCSS.MATH.CONTENT.7.SP.B.4, AP physics A, CCSS.MATH).

```
"targetName": "CCSS.MATH.CONTENT.7.SP.B.4"
```

  | educationalAlignment.targetUrl  |
Url

The URL to the standard description.

```
"targetUrl": "https://www.corestandards.org/Math/Content/8/EE/A/2/"
```

  | hasPart  |
Clip

 A list of clips in the video. Each clip must focus on a specific topic or problem.

 The list of required and recommended properties for the educational Clip object are listed in a separate table.

Here's an example of a problem walkthrough clip:

```
{
  "@type": ["Clip","LearningResource"],
  "learningResourceType": "Problem Walkthrough",
  "name": "Example 1",
  "text": "Consider a weight suspended from five wires as shown in Figure. Find the tension in one wire.",
  "startOffset": 201,
  "url": "https://www.example.com/example?t=201"
}
```

here's an example of a clip that gives an overview of a concept:

```
{
  "@type": ["Clip","LearningResource"],
  "learningResourceType": "Concept Overview",
  "name": "ABC Law",
  "startOffset": 501,
  "url": "https://www.example.com/example?t=501"
}
```

  | text  |
Text

 The text of the question that's being solved in the video. This property must include the complete question, not just the title of the question.

 If your video solves more than one problem, you can use the same property but at the Clip level.

```
"text": "Consider a weight suspended from two wires as shown in Figure. Find the tension in each wire."
```

### Learning Clip [Clip, LearningResource]

 Learning clips can be specified as part of the hasPart property in Learning Videos. Here is a list of recommended properties for clips.

 Tag the learning clips with the [Clip, LearningResource] type. In addition to the Clip required and recommended properties, add the following properties for Learning Clips.

  | Recommended properties

  | learningResourceType  |
Text

 The type of contents in the clip based on what the clip tries to accomplish. If the clip has a step-by-step solution of a problem, the value can be set to "Problem walkthrough". If the clip has explanation of some concept, the value can be set to "Concept overview".

 The list below gives some examples of acceptable values. If your clip doesn't fit in any of these values, you can create a new one, as we are considering new values to support. Note that if the value is not set to one listed below, the information may not be used in any search features.

Acceptable values:

- Concept overview: The clip is explaining a topic or concept.
-  Problem walkthrough: The clip shows the method or steps to solve an academic problem, such as a math or science word problem.
-  Real life application: The clip shows how a concept is applied or used in real life.
- Activity: The clip shows a demonstration or application of a learning activity, such as an example, an improv game, a concept map, a peer review, or a forced debate.
- Science experiment: The clip shows a science experiment.
- Lecture: The clip shows a class, lecture, or webinar.
-  How-to: The clip provides a method or series of steps to do something. For clips that are solving procedural STEM problems, use the Problem walkthrough type.
- Tips: The clip is sharing tips and tricks.

```
"learningResourceType": "Problem walkthrough"
```

### Problem Walkthrough Video [VideoObject, LearningResource]

 Problem Walkthrough Video is a sub-type of Learning Video that provides a step-by-step solution of a problem.

 Use the [VideoObject, LearningResource] type for problem walkthrough videos.  In addition to the VideoObject required and recommended properties, add the following properties for problem walkthrough videos.

  | Required properties

  | learningResourceType  |
Text

 The type of contents in the video based on what the video tries to accomplish. For Problem Walkthrough videos, this must be set to "Problem walkthrough".

```
"learningResourceType": "Problem walkthrough"
```

  | Recommended properties

  | hasPart  |
Clip

A list of clips in the video. Each clip must focus on a specific problem.

 The list of required and recommended properties for the educational Clip object are listed in a separate table.

Here's an example of a clip with a problem walkthrough:

```
[
  {
    "@type": ["Clip","LearningResource"],
    "learningResourceType": "Problem Walkthrough",
    "name": "Example 1",
    "text": "Consider a weight suspended from five wires as shown in Figure. Find the tension in one wire.",
    "startOffset": 201,
    "url": "https://www.example.com/example?t=201"
  },
  {
    "@type": ["Clip","LearningResource"],
    "learningResourceType": "Problem Walkthrough",
    "name": "Example 2",
    "text": "Consider two weights suspended from five wires as shown in Figure. Find the tension in all wires.",
    "startOffset": 501,
    "url": "https://www.example.com/example?t=501"
  }
]
```

  | text  |
Text

The text of the question that's being solved in the video.

 If your video solves more than one problem, you can use the same property in the Clip level.

```
"text": "Consider a weight suspended from two wires as shown in Figure. Find the tension in each wire."
```

### Problem Walkthrough Clip [Clip, LearningResource]

 Problem Walkthrough clips can be specified as part of the hasPart property in Learning Videos. Problem Walkthrough clip is a sub-type of Learning clip which has a step-by-step solution of a problem. Here is a list of required properties for Problem Walkthrough clips.

 Use the [Clip, LearningResource] type for learning clips. In addition to the Clip required and recommended properties, add the following properties for problem walkthrough clips.

  | Required properties

  | learningResourceType  |
Text

 If the clip has a step-by-step solution of a problem, the value must be set to "Problem walkthrough".

```
"learningResourceType": "Problem walkthrough"
```

  | Recommended properties
  | text  |
Text

The text of the question that's being solved in the clip.

```
"text": "Consider a weight suspended from two wires as shown in Figure. Find the tension in each wire."
```
