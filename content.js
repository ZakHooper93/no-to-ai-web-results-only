(() => {
  const searchUrl = new URL(window.location.href);

  if (searchUrl.pathname !== "/search") {
    return;
  }

  // Leave explicit result modes such as Images, News, or AI Mode alone.
  if (searchUrl.searchParams.has("tbm") || searchUrl.searchParams.has("udm")) {
    return;
  }

  // Google's Web filter uses udm=14 and does not display AI Overviews.
  searchUrl.searchParams.set("udm", "14");
  window.location.replace(searchUrl.toString());
})();
