from courses.content.base import chapter as C, course

COURSE = course(
    "css", "CSS", "web", "Beginner", "CSS", "#264DE4", 16,
    "Style the web with layout, colour and motion.",
    "CSS turns structure into design. This course covers selectors, the box model, typography, "
    "flexbox, grid, responsive breakpoints and animation — the same tools used to build the "
    "Needs Of Nerds interface you are looking at.",
    [
        C(
            "CSS Basics and Selectors", "b",
            "Attach a stylesheet to a page; Target elements by tag, class and id; Understand specificity",
            "CSS rules pair a selector with declarations. Styles can live in an external file, linked from the head, which keeps markup clean and allows caching. Specificity decides which rule wins when several match the same element.",
            '<!-- index.html -->\n<link rel="stylesheet" href="styles.css">\n\n/* styles.css */\nbody { background: #070817; color: #ffffff; }\n.card { border: 1px solid #762EFF; padding: 16px; }\n#hero { padding: 64px; }',
            "A dark page with a purple-bordered card and a roomy hero section.",
            syntax='selector { property: value; }\n.tag { }\n.class { }\n#id { }\n.parent .child { }',
            real="A design system keeps colours and spacing in one stylesheet that every page links to.",
            mistakes="Saving the file with a .txt extension so the browser ignores it; Relying on !important instead of fixing specificity",
            notes="Class selectors are reusable and preferred for styling; ids are unique and hard to override.",
            terms="Selector: the pattern that chooses elements; Specificity: the weight that resolves competing rules",
            quiz="""
Which selector is reusable across many elements?|A class;An id;A tag only;An attribute only|0|Classes can repeat.|Selectors
Which file extension does a stylesheet use?|.css;.style;.cs;.txt|0|Browsers expect .css.|Files
""",
        ),
        C(
            "Colour, Typography and Spacing", "b",
            "Use hex, rgb and hsl colours; Build a readable type scale; Apply consistent spacing",
            "Good interfaces come from a small palette and a consistent scale. Colour can be written as hex (#762EFF), rgb() or hsl(), and typography uses font-size, line-height and letter-spacing. Spacing should follow a rhythm, usually multiples of 4 or 8 pixels.",
            ':root {\n  --bg: #070817;\n  --purple: #762EFF;\n  --text: #FFFFFF;\n  --muted: #A9B0CC;\n}\n\nbody {\n  background: var(--bg);\n  color: var(--text);\n  font-size: 16px;\n  line-height: 1.6;\n}\n\n.card {\n  padding: 24px;\n  border-radius: 18px;\n  color: var(--muted);\n}',
            "A dark page with white body text and a padded, rounded card using muted secondary text.",
            syntax=':root { --brand: #762EFF; }\ncolor: var(--brand);\nfont-size: 1rem;\nline-height: 1.6;\npadding: 16px 24px;',
            real="Design systems expose CSS custom properties so a rebrand is a handful of variable changes.",
            mistakes="Using too many accent colours; Setting line-height below 1.4 for body copy",
            notes="Use rem for scalable typography and px for fine borders.",
            terms="Custom property: a reusable CSS variable; Type scale: a consistent set of font sizes",
            quiz="""
Which syntax reads a CSS variable?|var(--name);$name;{{ name }};@name|0|var() resolves custom properties.|Variables
Why does line-height matter?|It improves readability;It changes colour;It adds borders;It loads fonts|0|Comfortable line spacing helps reading.|Typography
""",
        ),
        C(
            "The Box Model and Layout Flow", "b",
            "Understand content, padding, border and margin; Use box-sizing: border-box; Control display and overflow",
            "Every element is a box with content, padding, border and margin. By default width applies to content only, so borders and padding add to the total; box-sizing: border-box changes that to include them. The display property decides whether an element behaves inline or block.",
            '* { box-sizing: border-box; }\n\n.card {\n  width: 320px;\n  padding: 24px;\n  border: 1px solid #262B4D;\n  margin-bottom: 16px;\n  border-radius: 16px;\n  overflow: hidden;\n}\n\n.badge { display: inline-block; padding: 4px 10px; }',
            "A 320px card whose padding and border fit inside that width, plus an inline badge.",
            syntax='* { box-sizing: border-box; }\nwidth, height\npadding: 16px\nborder: 1px solid #333\nmargin: 0 auto\ndisplay: block | inline | inline-block | none',
            real="A card grid misaligns when one card has extra padding — border-box prevents the overflow.",
            mistakes="Fighting unexpected widths because box-sizing was not set; Using margin to create inner spacing",
            notes="Vertical margins between siblings can collapse; use padding or gap instead.",
            terms="Box model: content plus padding, border and margin; Margin collapse: adjacent vertical margins merging",
            quiz="""
What does border-box include in the width?|Padding and border;Margin only;Nothing extra;Only the border|0|Padding and border count inside the width.|Box model
Which property hides an element completely?|display: none;visibility: hidden;opacity: 0;overflow: hidden|0|display none removes it from layout.|Display
""",
        ),
        C(
            "Flexbox and Grid", "i",
            "Build one-dimensional layouts with flexbox; Build two-dimensional layouts with grid; Use gap and alignment",
            "Flexbox distributes items along one axis and excels at nav bars, button rows and centring. Grid defines rows and columns at once and suits page shells and card galleries. Both support gap, which replaces margin hacks between items.",
            '.nav {\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 12px;\n}\n\n.gallery {\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));\n  gap: 18px;\n}\n\n.hero { display: flex; align-items: center; min-height: 60vh; }',
            "A spaced navigation bar, a responsive card gallery and a vertically centred hero.",
            syntax='display: flex;\nflex-direction: row | column;\njustify-content: center | space-between;\nalign-items: center;\nflex: 1;\n\ndisplay: grid;\ngrid-template-columns: repeat(3, 1fr);\ngap: 16px;',
            real="The Needs Of Nerds dashboard uses a grid shell with a sidebar column and flex inside cards.",
            mistakes="Using float for layout; Forgetting gap and adding margins that break wrapping",
            notes="Use grid when you know both axes, flex when content should distribute along one axis.",
            terms="Main axis: the direction flex items flow; Grid track: a row or column defined by grid-template",
            quiz="""
Which property sets space between grid items?|gap;margin;padding;spacing|0|gap adds space between tracks.|Grid
Which layout is one-dimensional?|Flexbox;Grid;Table;Float|0|Flex distributes along one axis.|Flexbox
""",
        ),
        C(
            "Responsive Design and Animation", "a",
            "Write mobile-first media queries; Use relative units; Animate with transitions and keyframes",
            "Responsive design adapts layout to available space using media queries, flexible units and content that reflows. CSS animations run on the compositor when you animate transform and opacity, so they stay smooth without JavaScript. Respect prefers-reduced-motion for accessibility.",
            '.grid { display: grid; gap: 16px; grid-template-columns: 1fr; }\n\n@media (min-width: 760px) {\n  .grid { grid-template-columns: repeat(3, 1fr); }\n}\n\n.card { transition: transform .3s ease, box-shadow .3s ease; }\n.card:hover { transform: translateY(-4px); }\n\n@keyframes float {\n  50% { transform: translateY(-10px); }\n}\n.hero-art { animation: float 6s ease-in-out infinite; }\n\n@media (prefers-reduced-motion: reduce) {\n  .hero-art { animation: none; }\n}',
            "A single-column grid on phones, three columns on wider screens, and a gently floating element.",
            syntax='@media (min-width: 760px) { ... }\nclamp(1rem, 2vw, 1.4rem)\ntransition: transform .3s ease;\n@keyframes name { 50% { ... } }',
            real="The landing page hero floats with CSS keyframes and collapses to one column on a phone.",
            mistakes="Animating width or top instead of transform, causing layout jank; Forgetting reduced-motion support",
            notes="Mobile-first means base styles target small screens and min-width queries add complexity.",
            terms="Media query: conditionally applied CSS based on viewport; Keyframe: a named animation step",
            quiz="""
Which property makes animations smooth?|transform;width;top;left|0|Transform is composited.|Performance
What is a mobile-first strategy?|Base styles for small screens, then enhance;Desktop first;No media queries;Fluid only|0|Small screens get the simple layout.|Responsive
""",
        ),
    ],
    comment="/* ",
)
