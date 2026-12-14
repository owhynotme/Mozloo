/* Shared header and footer: one copy each in partials/, put into every page with jQuery, then site.js runs. */
(function () {
  const tag = document.currentScript, root = tag.dataset.root || '', site = tag.dataset.site, v = (site.split('?v=')[1] || '');
  const fix = html => html.split('~/').join(root); // partial links are written from the site root
  // page scripts marked type="text/site" use site.js helpers, so they run once it is in
  const run = () => jQuery.ajax({ url: site, dataType: 'script', cache: true }).done(() => jQuery('script[type="text/site"]').each((_, s) => jQuery.globalEval(s.textContent)));
  jQuery(function ($) {
    $.when($.get(root + 'partials/header.html?v=' + v), $.get(root + 'partials/footer.html?v=' + v))
      .done((h, f) => { $('#site-header').replaceWith(fix(h[0])); $('#site-footer').replaceWith(fix(f[0])); })
      .always(run); // the page still works if a partial fails to load
  });
})();
