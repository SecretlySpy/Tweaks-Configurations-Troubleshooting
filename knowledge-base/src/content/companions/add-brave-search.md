---
title: Add Brave Search to Chrome
description: Create an address-bar shortcut for Brave Search and verify that Chrome substitutes the query.
sources:
  - Setups/Softwares_Apps_Extensions Configurations/How to add Brave Search on other Browsers.txt
keywords: [Chrome, Brave Search, address bar, site search, browser]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Pick a unique shortcut</strong><span>In Chrome’s Site search list, choose Add and enter a short unused keyword such as <code>br</code>.</span></li>
  <li><strong>Keep <code>%s</code> intact</strong><span>Enter <code>Brave Search</code> and the URL template below so Chrome enables the blue Add button.</span></li>
  <li><strong>Test substitution</strong><span>Type <code>br</code>, press Tab, enter two words, and confirm both words appear in Brave Search results.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If Chrome marks <code>search.brave.com</code> as <em>Not valid</em>, Chrome already includes a built-in entry with that shortcut—use a unique keyword like <code>br</code> or activate the existing entry instead.</p>

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/chrome-search.png" alt="Chrome Add site search dialog with Name set to Brave Search, Shortcut set to br, URL set to https://search.brave.com/search?q=%s, and the blue Add button enabled" width="512" height="356" loading="lazy" />
  <figcaption>Valid Chrome <strong>Add site search</strong> dialog: all three fields pass validation and the blue <strong>Add</strong> button is enabled. The <code>%s</code> placeholder marks where Chrome inserts your search query.</figcaption>
</figure>

## Field values and live query test

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Dialog fields</span>
    <h4>Exact values to enter</h4>
    <p><strong>Name:</strong> <code>Brave Search</code></p>
    <p><strong>Shortcut:</strong> <code>br</code> <em>(or <code>search.brave.com</code> only if not already registered)</em></p>
    <p><strong>URL with <code>%s</code>:</strong> <code>https://search.brave.com/search?q=%s</code></p>
  </div>
  <div class="compare-card">
    <span class="status-tag">Observable test</span>
    <h4>Example query verification</h4>
    <p>1. Click the address bar, type <code>br</code>, and press <strong>Tab</strong> (the badge changes to <strong>Search Brave Search</strong>).</p>
    <p>2. Type <code>astro docs</code> and press <strong>Enter</strong>.</p>
    <p>3. Expected destination URL: <code>https://search.brave.com/search?q=astro+docs</code></p>
  </div>
</div>

## Step-by-step setup

1. In Chrome, open **Settings → Search engine → Manage search engines and site search** (or navigate directly to `chrome://settings/searchEngines`).
2. Under **Site search**, select **Add**. Enter `Brave Search` as the **Name** and a unique **Shortcut** such as `br`.
3. Enter `https://search.brave.com/search?q=%s` in **URL with `%s` in place of query**, confirm no red validation message appears, and select **Add**.
4. In a new tab’s address bar, type your shortcut, press **Tab** or **Space**, enter two test words, and press **Enter**. Confirm the page loads on `search.brave.com` with both words in the search box.

If Chrome offers **Make default** in the entry’s menu, choose it only if you want every address-bar search to use Brave. The shortcut works independently of your default engine. To undo the change, open the same Site search list and delete or deactivate the entry.

The source note supplies the original search name, shortcut, and URL template. Because modern Chrome versions already ship a built-in Brave entry on some locales, pick a unique shortcut whenever Chrome flags a duplicate keyword.

## Official reference

- [Set your default search engine and site search shortcuts (Google Chrome Help)](https://support.google.com/chrome/answer/95426)
