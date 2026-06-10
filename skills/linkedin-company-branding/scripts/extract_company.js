// LinkedIn company page extractor.
// A single arrow-function expression returning a JSON string.
// chrome-devtools MCP: pass this file's contents as `function` to evaluate_script.
// Raw JS eval tools (Claude in Chrome javascript_tool): evaluate `(<file contents>)()`.
//
// Run on https://www.linkedin.com/company/<slug>/ (member view — append
// ?viewAsMember=true if the user admins the page) and again on
// https://www.linkedin.com/company/<slug>/about/ for the `about` object.
// Selectors are best-effort with fallbacks; missing fields land in `warnings`
// and must be filled manually by reading the page text.
() => {
  const clean = (s) => (s || "").replace(/\s+/g, " ").trim();
  const txt = (el) => clean(el && (el.innerText || el.textContent));
  const q = (sel, root) => (root || document).querySelector(sel);
  const qa = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const warnings = [];

  const parseCount = (s) => {
    const m = String(s || "").replace(/,/g, "").match(/([\d.]+)\s*([KkMm]?)\+?/);
    if (!m) return null;
    let n = parseFloat(m[1]);
    if (/k/i.test(m[2])) n *= 1000;
    if (/m/i.test(m[2])) n *= 1000000;
    return Math.round(n);
  };

  const out = { warnings };

  // --- New React shell detection -------------------------------------------
  // Some accounts get a rebuilt page (main#workspace, hashed CSS classes).
  // Legacy selectors find nothing there; fall back to page text per the
  // collection guide.
  const workspace = document.getElementById("workspace");
  if (workspace && !q("h1")) {
    out.new_dom = true;
    warnings.push(
      "new React page DOM detected (main#workspace, no h1) — extract from page text instead"
    );
    return JSON.stringify(out);
  }

  // --- About tab mode --------------------------------------------------------
  if (location.pathname.includes("/about")) {
    const about = {};
    // Definition pairs: Website / Industry / Company size / Headquarters /
    // Founded / Specialties render as dt/dd on the about tab.
    qa("dl dt").forEach((dt) => {
      const key = txt(dt).toLowerCase();
      let dd = dt.nextElementSibling;
      while (dd && dd.tagName !== "DD") dd = dd.nextElementSibling;
      if (!dd) return;
      const value = txt(dd);
      if (!value) return;
      if (key.includes("website")) about.website = (q("a[href]", dd) || {}).href || value;
      else if (key.includes("industry")) about.industry = value;
      else if (key.includes("size")) about.company_size = value;
      else if (key.includes("headquarters")) about.headquarters = value;
      else if (key.includes("founded")) about.founded = value;
      else if (key.includes("specialt")) about.specialties = value;
    });
    // Overview paragraph: the long text block under the Overview heading.
    const overviewHeading = qa("h2, h3").find((h) => /overview/i.test(txt(h)));
    if (overviewHeading) {
      const section = overviewHeading.closest("section") || overviewHeading.parentElement;
      const para = qa("p, div", section)
        .map(txt)
        .filter((t) => t.length > 80)
        .sort((a, b) => b.length - a.length)[0];
      about.overview = para || null;
    } else {
      about.overview = null;
    }
    if (!about.overview) warnings.push("about.overview");
    if (!about.website) warnings.push("about.website");
    out.about = about;
    if (about.website && about.website.startsWith("http")) {
      out.about.website = about.website.split("?")[0];
    }
    return JSON.stringify(out);
  }

  // --- Top card --------------------------------------------------------------
  const h1 = q("h1");
  out.name = txt(h1) || null;
  if (!out.name) warnings.push("name");

  const topCard = (h1 && (h1.closest("section") || h1.closest("div.org-top-card"))) || document;
  out.tagline =
    txt(q(".org-top-card-summary__tagline, p.org-top-card-summary__tagline", topCard)) || null;
  if (!out.tagline) {
    // fallback: first medium-length text block after the h1
    const candidate = qa("p, div", topCard)
      .map(txt)
      .filter((t) => t.length > 20 && t.length < 220 && t !== out.name)[0];
    out.tagline = candidate || null;
  }
  if (!out.tagline) warnings.push("tagline");

  let followers = null;
  let employeesOnLinkedin = null;
  qa("div, p, span, a", topCard).forEach((el) => {
    const t = txt(el);
    if (!t || t.length > 120) return;
    if (followers === null && /follower/i.test(t)) followers = parseCount(t);
    if (employeesOnLinkedin === null && /employees on LinkedIn|associated members/i.test(t))
      employeesOnLinkedin = parseCount(t);
  });
  out.followers = followers;
  if (followers === null) warnings.push("followers");
  out.employees_on_linkedin = employeesOnLinkedin;

  // Info line: "Industry · Location · X followers · X employees"
  out.info_line =
    txt(q(".org-top-card-summary-info-list", topCard)) || null;

  // CTA button (Visit website / Contact us / Sign up …)
  const cta = qa("a, button", topCard)
    .map((el) => txt(el))
    .find((t) => /visit website|contact us|sign up|learn more|book|get started/i.test(t));
  out.cta_button = cta || null;

  const logo = q("img[class*='logo'], .org-top-card-primary-content__logo", topCard) || q("img[alt*='logo' i]");
  out.logo = logo ? logo.src : null;
  const banner = q(".org-top-card-module__hero img, div[class*='cover'] img, img[class*='cover']");
  out.banner_image = banner ? banner.src : null;

  out.company_url = location.href.split("?")[0];
  return JSON.stringify(out);
}
