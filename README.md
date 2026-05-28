# No to AI - Web Results Only

This is a deliberately small first Chrome extension. When you perform an
ordinary Google search, it opens Google's **Web** results view instead. Google
says this view shows text-based links without AI Overviews.

## What Is In The Extension?

- `manifest.json`: the extension's identity and permission to run on Google
  Search pages.
- `content.js`: the small program that adds `udm=14` to ordinary search URLs.

There is no build step, no npm install, and no data collection.

## Load It In Chrome

1. Open Chrome and go to `chrome://extensions`.
2. Turn on **Developer mode** using the switch in the top-right corner.
3. Click **Load unpacked**.
4. Select this folder: `C:\Users\zaksh\Documents\Remove Gemini Search`
5. Check that **No to AI - Web Results Only** appears and is enabled.

## Test It

1. Search Google for something that would usually show an AI Overview.
2. Look at the address bar. It should now contain `udm=14`.
3. The Google page should show the **Web** results filter, with regular links
   rather than an AI Overview.

The extension intentionally does not interfere after you choose a special
results tab such as Images, News, Videos, Shopping, or AI Mode.

## How The Code Works

Chrome reads `manifest.json` first. It sees that `content.js` should run at the
start of Google Search pages.

The script then:

1. Reads the current page URL.
2. Checks that the page is a normal Google `/search` page.
3. Leaves searches that already chose a special results mode untouched.
4. Adds `udm=14`, which opens Google's Web-only results view.
5. Replaces the current page with that updated URL.

## Make Changes Later

After changing a file:

1. Return to `chrome://extensions`.
2. Click the reload button on this extension card.
3. Refresh or perform a new Google search to see the change.

## Scope

The initial store-ready version supports Google Search on 30 common regional
domains, including the United States, United Kingdom, Canada, Australia, India,
Japan, South Korea, several European countries, Brazil, Mexico, Singapore,
Malaysia, Hong Kong, South Africa, and the UAE. More country domains can be
added later under `matches` in `manifest.json`.

## Publishing Files

- `PRIVACY.md`: plain-language privacy disclosure for a hosted privacy page.
- `STORE_LISTING.md`: draft text and submission checklist for the Chrome Web
  Store dashboard.
- `icons/`: the PNG extension icons plus the full-size source artwork.

## References

- Google Search Help: <https://support.google.com/websearch/answer/14901683>
- Chrome extension content scripts: <https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts>
