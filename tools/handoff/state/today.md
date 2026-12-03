# Today (H5) + cream: UI helper state (3 Dec 2026)

## DONE (all tested in Chromium under /tmp/browser.lock, 390x844 and 1300x900, light and night, no console errors)
- Today page, design "H5 · A home page: the day, the box, four tiles":
  - The day: date in small caps; the Latin title as the Mass page shows it, with the English under it; colour dot · rank.
    It is for today in the reader's calendar (1939 or 1960, from localStorage, read by app.js itself).
  - The question box: typing opens the site search with the words (js/shell.js `OPSearch.open(text)`).
  - Suggestions: Vespers tonight (Compline tonight after 20:00) · Next Sunday · the next feast of I/II class within 14 days ·
    Holy Week (Ash Wednesday to Holy Saturday; links to the day itself in Holy Week) · Print the choir booklet (`&view=choir`) · This week.
  - Tiles: The Mass ("Pews · Sung" etc. from localStorage role/mform; in Holy Week it goes to holyweek.html#key) · the Hour now
    (the same clock as office.js hourNow) · Booklets · Rubrics.
  - The week: 7 cards, today first and dark. A weekday that takes the Sunday's Mass reads "Feria". Each card links to that day's Mass.
  - Phone: day, box, tiles 2x2, suggestions, the week as a list.
  - Tested with faked dates: Holy Week (23 Mar 2027) and Lent (3 Mar 2027).
- Today as home:
  - NAV is Today · Mass · Office · Holy Week · Booklets · Library. The phone tab bar shows 5: Holy Week is hidden except on its
    own page, where Booklets is hidden instead.
  - The brand links to today.html. Holy Week is added to the Library's row of links.
  - index.html guard: no hash, no ?m, and a referrer that is not this site → today.html. Tested: the root URL lands on Today;
    the menu's Mass link, ?m and #key all stay on the Mass.
- sw.js: 'today.html' and 'js/today.js' added to SHELL. VERSION NOT bumped (main bumps it at push).
- Cream everywhere:
  - style.css :root: --paper #FBF8F2 (the page), new --card #FFFDF9, new --shadow, ink #1B1A18, muted #6B645A, line #E3DCD0, soft #F4F0E8.
  - Night: --card #1a1917, --shadow none.
  - Print: every variable back to white/black; html and body white. (Checked with print emulation: white.)
  - shell.css "cream everywhere" block: panels, menus and boxes use --card.
  - Booklet builder: the page is cream, and now dark in night mode (it was white before). The printed booklet pages (.b-page) stay white.

## DONE, round 2: cream bars and the folding rail (tested at 390, 768, 1024 and 1300; rail open and closed; light and night; no errors, no overflow)
- Bars:
  - The top bar, the phone tab bar and the computer rail are --bar #F1EADD (night: #1a1917) with a hairline in --line.
  - The brand is red. Links are muted ink #655E54 (5.35:1, passes WCAG AA); in night mode #a09c94 (6.4:1).
  - The active link is ink with a red indicator (rail: a thin bar at the left; phone: a bar at the top).
  - Search and Settings pills are --card with a --line border.
  - How it works: shell.css maps --cappa* onto --bar* inside .top only, so the date popover and the other cappa uses are untouched.
- Rail fold (computer only, at 1000px and wider):
  - A ☰ <button id="railBtn"> on its own row above the cross and the name, with aria-expanded, aria-controls="siteMenu" and a focus outline.
  - Folded: 56px with icons and tooltips. A .18s transition, turned off under prefers-reduced-motion.
  - Remembered in localStorage 'railCollapsed', in try/catch.
  - On the Mass page the chants are redrawn when the column width changes (ProprOP.redraw).
  - Phones and 768: no rail, and no ☰.
- Not changed (the brief said CSS only): `<meta name="theme-color" content="#111111">` in each page still paints the phone's
  browser bar black. Suggest #F1EADD.

## FILES FOR THE BIG PUSH
(round 2 adds: style.css `--bar*` variables in :root and in the dark line; shell.css block "the bars in cream" at the end;
 js/ui.js the ICON list, 'railCollapsed', and the rail button in wire())
- today.html (new)
- js/today.js (new)
- shell.css: two blocks appended at the end, "/* ===== Today (H5) */" and "/* cream everywhere ... */"
- style.css: :root variables (top of the file), the dark-mode variables line (--card, --shadow added), .chant-select background,
  and a print block at the end
- js/app.js: refactor only, results unchanged:
  - new function rankLabelOf(key, rr) just before drawPills; drawPills now calls it (2 lines instead of 5)
  - new function titlesOf(key, d) just before drawMass (the title code moved out of drawMass);
    drawMass calls it: `var tt = titlesOf(state.key, state.date), latin = tt.la, english = tt.en;`
  - new window.ProprOP.dayInfo(d) just before `window.OPNamesDate`
- js/shell.js: open(q) takes optional text (3 lines); `window.OPSearch = {open, close}`; the search button calls open() with
  no arguments; Holy Week added to the Library's row of links
- js/ui.js: the NAV list (Today first; classes nav-hw / nav-bk), the link class, the brand link to today.html
- index.html: the redirect guard script at the top of <head>
- sw.js: SHELL + 'today.html', 'js/today.js'

## Screenshots (/tmp/today/)
- today-phone-light.png, today-phone-dark.png, today-computer-light.png, today-computer-dark.png, today-search.png, today-phone-holyweek.png
- cream-<page>-<390|1300>-<light|dark>.png for today, index (Mass), office, holyweek, booklet, rubrics, prayers, processions, about
- cream-settings-390-light.png / -dark.png (the Mass's Settings panel)
- bar-{today,index,office}-{390,1300}-{light,dark}.png
- rail-{today,index,office}-1300-{open,closed}-light.png, rail-index-1024-{open,closed}-light.png

## QUESTIONS for Joseph
- Today has no Settings: the calendar and night mode are changed in the Mass's Settings (a small line at the foot of Today links there). Is that enough?
- The H5 phone tab bar had "Ask"; the brief asked for "Booklets", which I followed.
