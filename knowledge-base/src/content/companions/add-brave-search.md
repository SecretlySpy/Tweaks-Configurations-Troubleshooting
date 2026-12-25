---
title: Add Brave Search to Chrome
description: Create an address-bar shortcut for Brave Search and verify that Chrome substitutes the query.
sources:
  - Setups/Softwares_Apps_Extensions Configurations/How to add Brave Search on other Browsers.txt
keywords: [Chrome, Brave Search, address bar, site search, browser]
category: application-setup
---

<ol class="visual-path"><li>Choose shortcut</li><li>Save URL</li><li>Test search</li></ol>


1. In Chrome, open **Settings → Search engine → Manage search engines and site search**.
2. Under **Site search**, choose **Add**. Enter `Brave Search` as the name and `search.brave.com` as the shortcut.
3. Enter `https://search.brave.com/search?q=%s` in the URL field and save. Chrome substitutes your search terms for `%s`.
4. In the address bar, type your shortcut, press **Tab** or **Space**, then enter a query. Confirm the results open on `search.brave.com` and contain your search terms.

If Chrome offers **Make default** for the entry, choose it only if you want every address-bar search to use Brave. The shortcut works independently of that choice. To remove it, delete or deactivate the entry from the same Site search list.

The source supplies the search name, shortcut, and URL template. Browser menus and support for custom default engines vary, so use your browser's own instructions for adding a search engine.

[Chrome search engine and shortcut settings](https://support.google.com/chrome/answer/95426) · [Brave Search setup](https://search.brave.com/default)
