---
title: "Discussion forum (DiscussionForumPosting) structured data"
status: OLD VERSION, from the Wayback Machine
source: https://developers.google.com/search/docs/appearance/structured-data/discussion-forum
current_page: https://developers.google.com/search/docs/appearance/structured-data/discussion-forum
google_last_updated: not shown
captured: 2023-12-30
---

> **OLD VERSION, from the Wayback Machine.** Historical copy. Do not follow as current guidance.

# Discussion forum (DiscussionForumPosting) structured data

Discussion forum markup is designed for any forum-style site where people collectively share first-hand perspectives. When forum sites add this markup, Google Search can better identify online discussions across the web and make use of this markup in features such as Discussions and Forums and Perspectives.

Does your forum follow a question and answer pattern? Use Q&A markup instead.

## How to use DiscussionForumPosting within a forum

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

In general, we recommend nesting comments under the post they relate to. If the forum has its own threading structure, use a tree of comments to represent its structure:

```
{
  "@context": "https://schema.org",
  "@type": "DiscussionForumPosting",
  "headline": "Very Popular Thread",
  ...
  "comment": [{
    "@type": "Comment",
    "text": "This should not be this popular",
    ...
    "comment": [{
      "@type": "Comment",
      "text": "Yes it should",
      ...
    }]
  }]
}
```

If it's more linear in nature (for example, an original post followed by a series of replies), nest them all under the original post as comments. Ideally, later pages of content in multi-page forums include the original post with the main page URL:

```
{
  // JSON-LD on non-threaded forum at https://example.com/post/very-popular-thread/14
  "@context": "https://schema.org",
  "@type": "DiscussionForumPosting",
  "headline": "Very Popular Thread", // Only the headline/topic is explicitly present
  "url": "https://example.com/post/very-popular-thread",
  ...
  "comment": [{
    "@type": "Comment",
    "text": "First Post on this Page",
    ...
  },{
    "@type": "Comment",
    "text": "Second Post on this Page",
    ...
  }]
}
```

If the URL is primarily about a single post, use mainEntity (or mainEntityOfPage) to identify the primary DiscussionForumPosting:

```
{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "url": "https://example.com/post/very-popular-thread",
  "mainEntity": {
    "@type": "DiscussionForumPosting"
    ...
  }
}
```

For web pages that have a list of posts (for example, on a profile, topic, or category page), it's common that they don't have all the information present on the same page and require the user to click to get the extra information (like replies). It's up to you whether you choose to include only the information that is present on the page (and include the URL to the discussion-specific posting).

Don't mark one post on the page as a main entity if it's not a discussion page for the post. To show that pages are a related set of posts, it might be useful to attach them all to a Collection or ItemList .

##  How to add structured data

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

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

## Examples

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

The following markup example shows a non-threaded, linear forum page:

  JSON-LD <html> <head> <title>I went to the concert!</title> <script type="application/ld+json"> { "@context": "https://schema.org", "@type": "DiscussionForumPosting", "mainEntityOfPage": "https://example.com/post/very-popular-thread", "headline": "I went to the concert!", "text": "Look at how cool this concert was!", "video": { "@type": "VideoObject", "contentUrl": "https://example.com/media/super-cool-concert.mp4", "name": "Video of concert", "uploadDate": "2023-03-01T06:34:34+02:00", "thumbnailUrl": "https://example.com/media/super-cool-concert-snap.jpg" }, "url": "https://example.com/post/very-popular-thread", "author": { "@type": "Person", "name": "Katie Pope", "url": "https://example.com/user/katie-pope", "agentInteractionStatistic": { "@type": "InteractionCounter", "interactionType": "https://schema.org/WriteAction", "userInteractionCount": 8 } }, "datePublished": "2023-03-01T08:34:34+02:00", "interactionStatistic": { "@type": "InteractionCounter", "interactionType": "https://schema.org/LikeAction", "userInteractionCount": 27 }, "comment": [{ "@type": "Comment", "text": "Who's the person you're with?", "author": { "@type": "Person", "name": "Saul Douglas", "url": "https://example.com/user/saul-douglas", "agentInteractionStatistic": { "@type": "InteractionCounter", "interactionType": "https://schema.org/WriteAction", "userInteractionCount": 167 } }, "datePublished": "2023-03-01T09:46:02+02:00" },{ "@type": "Comment", "text": "That's my mom, isn't she cool?", "author": { "@type": "Person", "name": "Katie Pope", "url": "https://example.com/user/katie-pope", "agentInteractionStatistic": { "@type": "InteractionCounter", "interactionType": "https://schema.org/WriteAction", "userInteractionCount": 8 } }, "datePublished": "2023-03-01T09:50:25+02:00", "interactionStatistic": { "@type": "InteractionCounter", "interactionType": "https://schema.org/LikeAction", "userInteractionCount": 7 } }] } </script> </head> <body> </body> </html>

```
<html>
  <head>
    <title>I went to the concert!</title>
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "DiscussionForumPosting",
      "mainEntityOfPage": "https://example.com/post/very-popular-thread",
      "headline": "I went to the concert!",
      "text": "Look at how cool this concert was!",
      "video": {
        "@type": "VideoObject",
        "contentUrl": "https://example.com/media/super-cool-concert.mp4",
        "name": "Video of concert",
        "uploadDate": "2023-03-01T06:34:34+02:00",
        "thumbnailUrl": "https://example.com/media/super-cool-concert-snap.jpg"
      },
      "url": "https://example.com/post/very-popular-thread",
      "author": {
        "@type": "Person",
        "name": "Katie Pope",
        "url": "https://example.com/user/katie-pope",
        "agentInteractionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/WriteAction",
          "userInteractionCount": 8
        }
      },
      "datePublished": "2023-03-01T08:34:34+02:00",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": "https://schema.org/LikeAction",
        "userInteractionCount": 27
      },
      "comment": [{
        "@type": "Comment",
        "text": "Who's the person you're with?",
        "author": {
          "@type": "Person",
          "name": "Saul Douglas",
          "url": "https://example.com/user/saul-douglas",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 167
          }
        },
        "datePublished": "2023-03-01T09:46:02+02:00"
      },{
        "@type": "Comment",
        "text": "That's my mom, isn't she cool?",
        "author": {
          "@type": "Person",
          "name": "Katie Pope",
          "url": "https://example.com/user/katie-pope",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 8
          }
        },
        "datePublished": "2023-03-01T09:50:25+02:00",
        "interactionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/LikeAction",
          "userInteractionCount": 7
        }
      }]
    }
  </script>
</head>
<body>
</body>
</html>
```
   Microdata <html> <body> <div id="main-post" itemtype="https://schema.org/DiscussionForumPosting" itemscope> <meta itemprop="mainEntityOfPage" content="https://example.com/post/very-popular-thread" /> <meta itemprop="url" content="https://example.com/post/very-popular-thread" /> <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope> <div><a href="https://example.com/user/katie-pope" itemprop="url"><span itemprop="name">Katie Pope</span></a></div> <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope> <span itemprop="userInteractionCount">8</span> <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span> </div> </div> <div itemprop="datePublished" content="2023-03-01T08:34:34+02:00">March 1</div> <div itemprop="headline">I went to the concert!</div> <div> <div itemprop="video" itemtype="https://schema.org/VideoObject" itemscope> <meta itemprop="name" content="Video of concert" /> <meta itemprop="contentUrl" content="https://example.com/media/super-cool-concert.mp4" /> <meta itemprop="uploadDate" content="2023-03-01T06:34:34+02:00" /> <meta itemprop="thumbnailUrl" content="https://example.com/media/super-cool-concert-snap.jpg" /> </div> <span itemprop="text">Look at how cool this concert was!</span> </div> <div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope> <span itemprop="userInteractionCount">27</span> <span itemprop="interactionType" content="https://schema.org/LikeAction">likes</span> </div> <div id="comment-1" itemprop="comment" itemtype="https://schema.org/Comment" itemscope> <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope> <div><a href="https://example.com/user/saul-douglas" itemprop="url"><span itemprop="name">Saul Douglas</span></a></div> <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope> <span itemprop="userInteractionCount">167</span> <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span> </div> </div> <div itemprop="datePublished" content="2023-03-01T09:46:02+02:00">March 1</div> <div> <span itemprop="text">Who's the person you're with?</span> </div> </div> <div id="comment-2" itemprop="comment" itemtype="https://schema.org/Comment" itemscope> <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope> <div><a href="https://example.com/user/katie-pope" itemprop="url"><span itemprop="name">Katie Pope</span></a></div> <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope> <span itemprop="userInteractionCount">8</span> <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span> </div> </div> <div itemprop="datePublished" content="2023-03-01T09:50:25+02:00">March 1</div> <div> <span itemprop="text">That's my mom, isn't she cool?</span> </div> <div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope> <span itemprop="userInteractionCount">7</span> <span itemprop="interactionType" content="https://schema.org/LikeAction">likes</span> </div> </div> </div> </body> </html>

```
<html>
    <body>
      <div id="main-post" itemtype="https://schema.org/DiscussionForumPosting" itemscope>
        <meta itemprop="mainEntityOfPage" content="https://example.com/post/very-popular-thread" />
        <meta itemprop="url" content="https://example.com/post/very-popular-thread" />
        <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope>
          <div><a href="https://example.com/user/katie-pope" itemprop="url"><span itemprop="name">Katie Pope</span></a></div>
          <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope>
            <span itemprop="userInteractionCount">8</span>
            <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span>
          </div>
        </div>
        <div itemprop="datePublished" content="2023-03-01T08:34:34+02:00">March 1</div>
        <div itemprop="headline">I went to the concert!</div>
        <div>
          <div itemprop="video" itemtype="https://schema.org/VideoObject" itemscope>
            <meta itemprop="name" content="Video of concert" />
            <meta itemprop="contentUrl" content="https://example.com/media/super-cool-concert.mp4" />
            <meta itemprop="uploadDate" content="2023-03-01T06:34:34+02:00" />
            <meta itemprop="thumbnailUrl" content="https://example.com/media/super-cool-concert-snap.jpg" />
          </div>
          <span itemprop="text">Look at how cool this concert was!</span>
        </div>
        <div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope>
          <span itemprop="userInteractionCount">27</span>
          <span itemprop="interactionType" content="https://schema.org/LikeAction">likes</span>
        </div>
        <div id="comment-1" itemprop="comment" itemtype="https://schema.org/Comment" itemscope>
          <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope>
            <div><a href="https://example.com/user/saul-douglas" itemprop="url"><span itemprop="name">Saul Douglas</span></a></div>
            <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope>
              <span itemprop="userInteractionCount">167</span>
              <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span>
            </div>
          </div>
          <div itemprop="datePublished" content="2023-03-01T09:46:02+02:00">March 1</div>
          <div>
            <span itemprop="text">Who's the person you're with?</span>
          </div>
        </div>
        <div id="comment-2" itemprop="comment" itemtype="https://schema.org/Comment" itemscope>
          <div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope>
            <div><a href="https://example.com/user/katie-pope" itemprop="url"><span itemprop="name">Katie Pope</span></a></div>
            <div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope>
              <span itemprop="userInteractionCount">8</span>
              <span itemprop="interactionType" content="https://schema.org/WriteAction">posts</span>
            </div>
          </div>
          <div itemprop="datePublished" content="2023-03-01T09:50:25+02:00">March 1</div>
          <div>
            <span itemprop="text">That's my mom, isn't she cool?</span>
          </div>
          <div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope>
            <span itemprop="userInteractionCount">7</span>
            <span itemprop="interactionType" content="https://schema.org/LikeAction">likes</span>
          </div>
        </div>
      </div>
    </body>
</html>
```

## Guidelines

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

For your discussion forum structured data to be eligible for usage in Google Search, you must follow these guidelines:

- General structured data guidelines
- Search Essentials
- Content Guidelines
- Technical Guidelines

### Content guidelines

- Only use DiscussionForumPosting markup to describe a user-generated post on a website forum. Don't use this markup for content that's primarily authored by the publishers of the website or their agents.
- While we encourage valid markup of other types (Article, SocialMediaPosting, VideoObject) that can use very similar markup with comments, author information, interaction statistics, those should not use DiscussionForumPosting markup. Here are some examples:
Valid use cases:

- A community forum page where users can talk about a certain game
- A generic forum platform hosting a wide variety of subforum content

Invalid use cases:

- An article or blog written directly by an agent for the website (even with comments)
- User reviews about a product

- Note that for most of Google's use cases, a Q&A page is considered a special case of a discussion forum page. If the structure of the forum website is primarily questions with answers, we recommend that you use Q&A markup instead. If the structure is more general and isn't usually question and answer content, DiscussionForumPosting would be a better choice.
- Make sure each DiscussionForumPosting includes the entire text of the post and make sure each Comment includes the entire text of the response if it's found on that page.

### Technical guidelines

- Unlike our general structured data preference, we recommend providing the DiscussionForumPosting markup in Microdata (or RDFa) if possible. This prevents you from needing to duplicate large text blocks inside markup. However, this is just a recommendation, and JSON-LD is still fully supported.

## Structured data type definitions

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

This section describes the structured data types related to DiscussionForumPosting.

 You must include the required properties for your content to be eligible for usage in Google Search. You can also include the recommended properties to add more information about your discussion forum pages, which could provide a better user experience.

### DiscussionForumPosting

The DiscussionForumPosting type defines an original posting that is the topic of discussion. While this type is generally composed of text, it's possible to have a forum posting that only consists of media content.

 | Required properties

  |

### author
  | Person or Organization
Information about the author of the post. To help Google best understand authors across various features, we recommend following the author markup best practices.

Include as many properties that make sense for the author, using the supported properties from article and profile page structured data as a guide.

  |

### author.name
  | Text
The name of the author of the post.

  |

### datePublished
  |
DateTime

The date and time the post was made in ISO 8601 format.

  | Either text or image or video  |
To represent the content of the post, you must include one of the following properties:

- text
- image
- video

This is not required if you are representing a post on another page (with an external url) as in later pages of forums or forum category pages.

 | Recommended properties

  |

### author.url
  |
URL

A link to a web page that uniquely identifies the author of the post, most likely a profile page of the forum. We recommend marking up that page using profile page structured data.

  | comment  |
Comment

A comment about or response to the post, if applicable. Mark up comments in the order in which they appear on the page.

  | creativeWorkStatus  |
Text

If the post has been deleted but remains for context or threading, set this property to Deleted.

  | dateModified  |
DateTime

The date and time the post was edited in ISO 8601 format, if applicable. If no changes have happened, it's not necessary to duplicate the publish date.

  |

### headline
  | Text
The title of the post. If there isn't a separate title, don't duplicate or truncate the text into a headline.

  | image  |
ImageObject or URL

Any inline images within the post, if applicable. If there are no images, don't include default, icon, or placeholder images in this field.

  | interactionStatistic  |
InteractionCounter

User statistics applied to the main post, if applicable.

Google supports the following interactionTypes:

- https://schema.org/LikeAction: The number of likes or upvotes.
- https://schema.org/DislikeAction: The number of dislikes or downvotes.
- https://schema.org/ViewAction: The number of views.
- https://schema.org/CommentAction or https://schema.org/ReplyAction: The number of comments.
- https://schema.org/ShareAction: The number of reshares.

  | isPartOf  |
CreativeWork or URL

The primary source of the post if the post occurs on a particular part of the overall website. For example, a subforum or group within the broader website. If a CreativeWork (like WebPage) is used, use the url property to specify its URL.

  |

### sharedContent
  | CreativeWork
The primary shared content in the post. The most common way this can be used is to share WebPages (with URLs) as a topical discussion, but images or videos can also be used with this property, particularly if they are the primary content of the comment.

Here's an example of how to add that there's a link shared in the post:

```

  ...
  "sharedContent": { "@type": "WebPage", url: "https://example.com/external-url" }
  ...
```

  | text  |
Text

Any text in the post, if applicable. This is very common, but in some cases can be left out if there is other media in the post.

  |

### url
  | URL
The canonical URL of the discussion. In multi-page threads, set this property to th first page URL. For a single discussion, this is usually the current URL.

  | video  |
VideoObject

Any inline videos within the post, if applicable.

### Comment

The Comment type defines a comment on a original CreativeWork. In this case, this is a DiscussionForumPosting. It shares many of the same properties with our guidelines for DiscussionForumPosting.

 | Required properties

  |

### author
  | Person or Organization
Information about the author of the comment. To help Google best understand authors across various features, we recommend following the author markup best practices.

Include as many properties that make sense for the author, using the supported properties from article and profile page structured data as a guide.

  |

### datePublished
  |
DateTime

The date and time the comment was made in ISO 8601 format. If no changes have happened, it's not necessary to duplicate the publish date.

  |

### text
  | Text
The main text of the comment. Ideally, this field matches the text that's present on the page in the comment.

 | Recommended properties

  |

### author.url
  |
URL

A link to a web page that uniquely identifies the author of the comment, most likely a profile page of the forum. We recommend marking up that page using profile page structured data.

  | comment  |
Comment

Another comment about or in response to the comment, if applicable. Mark up the comments in the order in which they appear on the page.

  | creativeWorkStatus  |
Text

If the comment has been deleted but remains for context or threading, set this property to Deleted.

  | dateModified  |
DateTime

The date and time the comment was last edited in ISO 8601 format, if applicable.

  | image  |
ImageObject or URL

Any inline images within the comment, if applicable. If there aren't any images, don't include default, icon, or placeholder images in this field.

  | interactionStatistic  |
InteractionCounter

User statistics applied to the comment, if applicable.

Google supports the following interactionTypes:

- https://schema.org/LikeAction: The number of likes or upvotes.
- https://schema.org/DislikeAction: The number of dislikes or downvotes.
- https://schema.org/ViewAction: The number of views.
- https://schema.org/CommentAction or https://schema.org/ReplyAction: The number of comments.
- https://schema.org/ShareAction: The number of reshares.

  |

### sharedContent
  | CreativeWork
The primary shared content in the comment. The most common way this can be used is to share WebPages (with URLs) as a topical discussion, but images or videos can also be used with this property particularly if they are the primary content of the comment.

Here's an example of how to add that there's a link shared in the comment:

```

  ...
  "sharedContent": { "@type": "WebPage", url: "https://example.com/external-url" }
  ...
```

  |

### url
  | URL
The URL to this specific comment on the page. Don't include this property if it's just the URL of the original post.

  | video  |
VideoObject

Any inline videos within the comment, if applicable.

### InteractionCounter

The InteractionCounter allows a count to be associated with a certain type of interaction. This can be used on both content (DiscussionForumPosting and Comment) properties as well as author properties.

 | Required properties

  |

### userInteractionCount
  | Integer
The number of times this interaction was performed.

  |

### interactionType
  |
Subtype of Action

For a list of valid Action subtypes for this property, check the property that's using InteractionCounter (for example, interactionStatistic).

## Monitor rich results with Search Console

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

 Search Console is a tool that helps you monitor how your pages perform in Google Search. You don't have to sign up for Search Console to be included in Google Search results, but it can help you understand and improve how Google sees your site. We recommend checking Search Console in the following cases:

- After deploying structured data for the first time
- After releasing new templates or updating your code
- Analyzing traffic periodically

###  After deploying structured data for the first time

 After Google has indexed your pages, look for issues using the relevant Rich result status report. Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues in your structured data:

- Fix the invalid items.
- Inspect a live URL to check if the issue persists.
- Request validation using the status report.

###  After releasing new templates or updating your code
 When you make significant changes to your website, monitor for increases in structured data invalid items.

- If you see an increase in invalid items, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing template in a new and bad way.
- If you see a decrease in valid items (not matched by an increase in invalid items), perhaps you are no longer embedding structured data in your pages. Use the  URL Inspection tool to learn what is causing the issue.

Warning: Don't use cached links to debug your pages. Instead, use the URL Inspection Tool because it has the most up-to-date version of your pages.

###  Analyzing traffic periodically
 Analyze your Google Search traffic using the Performance Report. The data will show you how often your page appears as a rich result in Search, how often users click on it and what is the average position you appear on search results. You can also automatically pull these results with the Search Console API.

## Troubleshooting

*OLD VERSION Google guidance, captured 2023-12-30, not current. From: Discussion forum (DiscussionForumPosting) structured data (https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)*

 If you're having trouble implementing or debugging structured data, here are some resources that may help you.

- If you're using a content management system (CMS) or someone else is taking care of your site, ask them to help you. Make sure to forward any Search Console message that details the issue to them.
- Google does not guarantee that features that consume structured data will show up in search results. For a list of common reasons why Google may not show your content in a rich result, see the General Structured Data Guidelines.
- You might have an error in your structured data. Check the list of structured data errors.
- If you received a structured data manual action against your page, the structured data on the page will be ignored (although the page can still appear in Google Search results). To fix structured data issues, use the Manual Actions report.
- Review the guidelines again to identify if your content isn't compliant with the guidelines. The problem can be caused by either spammy content or spammy markup usage. However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to identify these issues.
- Troubleshoot missing rich results / drop in total rich results.
- Allow time for re-crawling and re-indexing. Remember that it may take several days after publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the Google Search crawling and indexing FAQ.
- Post a question in the Google Search Central forum.

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License, and code samples are licensed under the Apache 2.0 License. For details, see the Google Developers Site Policies. Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2023-12-28 UTC.

  [{ "type": "thumb-down", "id": "missingTheInformationINeed", "label":"Missing the information I need" },{ "type": "thumb-down", "id": "tooComplicatedTooManySteps", "label":"Too complicated / too many steps" },{ "type": "thumb-down", "id": "outOfDate", "label":"Out of date" },{ "type": "thumb-down", "id": "samplesCodeIssue", "label":"Samples / code issue" },{ "type": "thumb-down", "id": "otherDown", "label":"Other" }]   [{ "type": "thumb-up", "id": "easyToUnderstand", "label":"Easy to understand" },{ "type": "thumb-up", "id": "solvedMyProblem", "label":"Solved my problem" },{ "type": "thumb-up", "id": "otherUp", "label":"Other" }]

-    Podcast
Listen to our Search Off the Record podcast

-    Blog
Subscribe to our RSS feed

-    X
Follow @googlesearchc for announcements

-

### Get support

-   Go to the help forum
-   Submit a question for office hours
-   More support resources

-

### Get updates

-   Blog
-   X
-   YouTube

-

### Resources

-   Do you need an SEO?
-   SEO Starter Guide
-   Status of Search systems
-   Search Console documentation
-   Case Studies

-

### Tools

-   Search Console
-   Rich Results Test
-   PageSpeed Insights
-   AMP Test

-   Android
-   Chrome
-   Firebase
-   Google Cloud Platform
-   All products

-   Terms
-   Privacy
-  Sign up for the Google for Developers newsletter  Subscribe

-  English
-  Deutsch
-  Español
-  Español – América Latina
-  Français
-  Indonesia
-  Italiano
-  Polski
-  Português – Brasil
-  Tiếng Việt
-  Türkçe
-  Русский
-  العربيّة
-  हिंदी
-  ภาษาไทย
-  中文 – 简体
-  中文 – 繁體
-  日本語
-  한국어
