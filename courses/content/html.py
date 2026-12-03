from courses.content.base import chapter as C, course

COURSE = course(
    "html", "HTML", "web", "Beginner", "H5", "#E44D26", 14,
    "Structure the web with semantic markup.",
    "HTML is the skeleton of every page: headings, paragraphs, links, images, forms and the "
    "landmarks screen readers rely on. Learn the elements properly and every stylesheet and "
    "framework afterwards becomes easier.",
    [
        C(
            "Structure of an HTML Page", "b",
            "Write a valid document skeleton; Use head and body correctly; Set the viewport for mobile",
            "Every HTML document starts with a doctype and an html element containing head and body. The head holds metadata such as the title and character encoding, while the body holds everything the visitor sees. The viewport meta tag tells mobile browsers to use the device width.",
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>Needs Of Nerds</title>\n</head>\n<body>\n  <h1>Your Coding Journey Starts Here</h1>\n</body>\n</html>',
            "A browser tab titled Needs Of Nerds and a page with one large heading.",
            syntax='<!DOCTYPE html>\n<html lang="en">\n<head> ... </head>\n<body> ... </body>\n</html>',
            real="Every website you visit, from a blog to a bank dashboard, begins with this skeleton.",
            mistakes="Putting visible content inside head; Forgetting the lang attribute, which harms accessibility",
            notes="Save files as .html and open them directly in a browser to test.",
            terms="Element: a tag plus its content; Attribute: a name-value setting on an element",
            tasks="""
basic|Page skeleton|Create a complete HTML document with a title and one h1.||Works in browser|doctype, head, body|Include charset and viewport.
basic|Two headings|Create a page with an h1 and an h2 describing your favourite language.||Two headings|h1, h2|Only one h1 per page.
intermediate|Document metadata|Add a description meta tag and a page title about your portfolio.||Title shows|meta|Use name="description".
intermediate|Nested structure|Build a page with header, main and footer containers.||Three sections|semantic tags|Use the landmark elements.
advanced|Valid checklist|Write a page that includes doctype, lang, charset, viewport, title and one h1, then list each requirement as a comment.||valid page|structure|HTML comments use <!-- -->.
""",
            quiz="""
Which element contains visible page content?|body;head;meta;title|0|The body holds rendered content.|Structure
What does the viewport meta tag do?|Fits the page to mobile width;Sets the language;Adds a favicon;Loads CSS|0|It controls mobile layout scaling.|Responsive
""",
        ),
        C(
            "Text and Lists", "b",
            "Use headings in order; Mark up paragraphs and emphasis; Build ordered and unordered lists",
            "Text markup carries meaning, not just appearance. Headings form an outline, strong marks importance, and em marks emphasis. Lists group related items, and the browser supplies numbering or bullets automatically.",
            '<h1>Course Outline</h1>\n<p>This chapter covers <strong>text</strong> and <em>lists</em>.</p>\n<h2>Topics</h2>\n<ul>\n  <li>Headings</li>\n  <li>Paragraphs</li>\n</ul>\n<ol>\n  <li>Open your editor</li>\n  <li>Write the markup</li>\n</ol>',
            "A heading, a paragraph, a bulleted list of two topics and a numbered list of two steps.",
            syntax='<h1>Title</h1>\n<p>Paragraph with <strong>importance</strong> and <em>emphasis</em>.</p>\n<ul><li>Item</li></ul>\n<ol><li>Step</li></ol>',
            real="Documentation sites rely on heading order so readers and screen readers can navigate quickly.",
            mistakes="Using headings to make text bigger instead of choosing the right level; Placing list items outside a list",
            notes="Never skip heading levels: h1 then h2 then h3 keeps the outline logical.",
            terms="Semantic element: a tag that describes meaning; Nesting: placing an element inside another",
            tasks="""
basic|Heading outline|Create an h1, two h2 sections and a paragraph under each.||Outline|h2|Keep levels in order.
basic|Bulleted list|Create a list of three languages as bullets.||3 items|ul, li|One li per item.
intermediate|Numbered steps|Write a four-step setup guide as an ordered list.||4 steps|ol, li|Use ol for order.
intermediate|Emphasis|Write a paragraph where one word is strong and another is emphasised.||Marked text|strong, em|Do not use b and i for meaning.
advanced|Nested lists|Create a course outline with a numbered list containing a nested bulleted list.||Nested|nesting|Place the ul inside an li.
""",
            quiz="""
Which list is numbered automatically?|ol;ul;dl;li|0|An ordered list numbers its items.|Lists
What does strong mean?|Important content;Bigger text;A link;An image|0|It conveys importance.|Semantics
""",
        ),
        C(
            "Links, Images and Media", "b",
            "Create internal and external links; Embed images with alt text; Use figure and figcaption",
            "The anchor element links to another page, a section or a file, and the href decides the destination. Images use src for the file path and alt for a text alternative, which is essential for accessibility. figure groups media with a caption.",
            '<nav>\n  <a href="/courses/">Courses</a>\n  <a href="https://developer.mozilla.org/" rel="noopener">MDN</a>\n</nav>\n<figure>\n  <img src="/static/img/python.png" alt="Python logo" width="120">\n  <figcaption>The Python language logo</figcaption>\n</figure>\n<a href="#top">Back to top</a>',
            "Two links, an image with a caption, and a jump link.",
            syntax='<a href="url">text</a>\n<img src="path" alt="description">\n<figure>\n  <img src="path" alt="description">\n  <figcaption>Caption</figcaption>\n</figure>',
            real="Navigation menus, documentation cross-references and image galleries are all built from links and images.",
            mistakes="Leaving alt empty for meaningful images; Linking to an external site without rel=\"noopener\" alongside target=_blank",
            notes="Decorative images may use alt=\"\", but informative images always need a description.",
            terms="href: the destination of a link; Alt text: the textual alternative for an image",
            tasks="""
basic|Two links|Create one internal link to /courses/ and one external link to a documentation site.||Two links|a, href|Use descriptive link text.
basic|Image with alt|Embed an image with a meaningful alt description.||Image renders|img, alt|Do not write "image of" in alt.
intermediate|Figure caption|Wrap an image in figure with a figcaption.||Caption visible|figure, figcaption|Caption describes the image.
intermediate|Jump link|Add an id to a section and link to it from the top of the page.||Scrolls down|id, href="#id"|Targets need matching ids.
advanced|Accessible gallery|Build three figures, each with its own caption and alt text, inside a section.||Gallery|figure, alt|Keep captions short.
""",
            quiz="""
Which attribute holds an image's text alternative?|alt;title;src;desc|0|alt describes the image for assistive tech.|Accessibility
What does href define?|The link destination;The link colour;The target window only;The link text|0|href points at a URL or file.|Links
""",
        ),
        C(
            "Forms and Inputs", "i",
            "Build a form with labelled inputs; Choose correct input types; Use required and other validation attributes",
            "Forms collect data and send it to a server with GET or POST. Every input needs an associated label, and the type attribute selects the right keyboard and validation. Native attributes such as required and minlength validate submissions before they leave the browser.",
            '<form method="post" action="/subscribe/">\n  <label for="email">Email address</label>\n  <input id="email" name="email" type="email" required>\n\n  <label for="level">Level</label>\n  <select id="level" name="level">\n    <option value="beginner">Beginner</option>\n    <option value="advanced">Advanced</option>\n  </select>\n\n  <button type="submit">Join</button>\n</form>',
            "A labelled email field, a level selector and a Join button.",
            syntax='<form method="post" action="/path/">\n  <label for="id">Label</label>\n  <input id="id" name="id" type="text" required>\n  <button type="submit">Send</button>\n</form>',
            real="Registration, login, search and checkout are all forms submitting data to a server.",
            mistakes="Using a placeholder instead of a label; Forgetting the name attribute, so the field is not submitted",
            notes="match label's for attribute to the input's id exactly.",
            terms="Form control: an input, select or textarea; name attribute: the key sent to the server",
            tasks="""
basic|Email form|Create a form with a labelled email input and a submit button.||Renders|form, label, input|Match for and id.
basic|Textarea|Add a labelled textarea for a short bio.||Renders|textarea|Give it an id and name.
intermediate|Select menu|Build a select with three language options and a submit button.||Options|select, option|Each option needs a value.
intermediate|Required validation|Add required and minlength=8 to a password input.||Validation blocks|required|Use native attributes.
advanced|Complete signup|Build a signup form with name, email, password, a checkbox for terms and a submit button.||Full form|form|Label every control.
""",
            quiz="""
What links a label to its input?|The for attribute matching the input id;The name attribute;The class attribute;Placement only|0|for must match id.|Forms
Which method sends data in the request body?|post;get;put;query|0|POST puts data in the body.|Methods
""",
        ),
        C(
            "Semantic Layout and Accessibility", "a",
            "Use header, nav, main, section, article and footer; Add ARIA only when needed; Check keyboard and screen-reader structure",
            "Semantic landmarks tell browsers and assistive technology what each region is. A page should have one main element, a header and footer, and sections named by headings. Native elements provide keyboard behaviour for free, so use them before reaching for ARIA.",
            '<body>\n  <header>\n    <nav aria-label="Main navigation">\n      <a href="/">Home</a>\n      <a href="/courses/">Courses</a>\n    </nav>\n  </header>\n  <main>\n    <h1>Courses</h1>\n    <article>\n      <h2>Python</h2>\n      <p>From beginner to advanced.</p>\n    </article>\n  </main>\n  <footer><p>Needs Of Nerds</p></footer>\n</body>',
            "A navigable landmark structure: header with nav, main with an article, and a footer.",
            syntax='<header> ... </header>\n<nav aria-label="Main"> ... </nav>\n<main> ... </main>\n<footer> ... </footer>',
            real="Screen-reader users jump between landmarks instead of reading every link on every page.",
            mistakes="Using div for everything and losing landmarks; Adding role=\"button\" to a div instead of using button",
            notes="If you need ARIA to make a div behave like a native element, use the native element instead.",
            terms="Landmark: a semantic region assistive tech can jump to; Focus order: the sequence keyboard users tab through",
            tasks="""
basic|Landmark page|Create a header, main and footer around your content.||Renders|header, main, footer|One main per page.
basic|Labelled nav|Add a nav with aria-label describing its purpose.||Labelled|nav|Use a short label.
intermediate|Article cards|Create two article elements, each with an h2 and a paragraph.||Two cards|article|Headings introduce articles.
intermediate|Skip link|Add a skip-to-content link that targets the main element.||Focusable link|href="#main"|Give main an id.
advanced|Accessible audit|Rebuild a page using only semantic elements and list three accessibility improvements you made.||Improved page|semantics, a11y|Include headings in order.
""",
            quiz="""
Why prefer native elements over ARIA?|They include behaviour and keyboard support;They look better;They load faster;They need no CSS|0|Native semantics are free and reliable.|Accessibility
How many main elements should a page have?|One;Two;Any number;None|0|A single main landmark is expected.|Landmarks
""",
        ),
    ],
    comment="<!-- ",
)
