/* Google Analytics 4 for getframetv.com, loaded only after consent.
 *
 * Property: artframe-tv (properties/565574749), web stream "getframetv.com website".
 * Nothing is requested from Google and nothing is stored until the visitor presses Accept.
 * The choice lives in localStorage under CONSENT_KEY; privacy.html can reset it.
 * Runs only on the production hostname, so the Firebase mirror and local previews stay out
 * of the data. */
(function () {
  "use strict";

  var MEASUREMENT_ID = "G-D77M2K9DEJ";
  var CONSENT_KEY = "afv-analytics-consent"; // "granted" | "denied"
  var HOSTS = ["getframetv.com", "www.getframetv.com"];

  if (HOSTS.indexOf(location.hostname) === -1) return;

  // Visitors from an ad carry the campaign into the Play referrer, so Play Console can tell their
  // installs from other website installs. Only rewrites links: nothing is stored or sent, so it
  // does not wait for consent. The page slug moves from utm_campaign to utm_content.
  function tagAdVisit() {
    var page = new URLSearchParams(location.search);
    if (page.get("utm_medium") !== "cpc") return;
    Array.prototype.forEach.call(document.querySelectorAll("a[href]"), function (a) {
      if (a.getAttribute("href").charAt(0) === "#") return;
      var url = new URL(a.href);
      if (url.hostname === "play.google.com" && url.searchParams.get("id") === "team.dsa.artframetv") {
        var ref = new URLSearchParams(url.searchParams.get("referrer") || "");
        ref.set("utm_content", ref.get("utm_campaign") || "");
        ref.set("utm_source", "google");
        ref.set("utm_medium", "cpc");
        ref.set("utm_campaign", page.get("utm_campaign") || "ads");
        url.searchParams.set("referrer", ref.toString());
      } else if (url.origin === location.origin) {
        // Keep the campaign when the visitor moves on, e.g. to "Send it to your TV".
        ["utm_source", "utm_medium", "utm_campaign"].forEach(function (k) {
          if (page.get(k)) url.searchParams.set(k, page.get(k));
        });
      } else {
        return;
      }
      a.href = url.href;
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", tagAdVisit);
  else tagAdVisit();

  function readChoice() {
    try { return localStorage.getItem(CONSENT_KEY); } catch (e) { return null; }
  }
  function saveChoice(v) {
    try { localStorage.setItem(CONSENT_KEY, v); } catch (e) { /* private mode: ask again next visit */ }
  }

  var loaded = false;
  function loadGa() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag("consent", "default", {
      // Accepted visitors only (this runs after Accept): ad_storage and ad_user_data let Google
      // Ads measure whether a Google ad click led to a Play click. Personalised ads stay off.
      ad_storage: "granted",
      ad_user_data: "granted",
      ad_personalization: "denied",
      analytics_storage: "granted"
    });
    gtag("js", new Date());
    gtag("config", MEASUREMENT_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + MEASUREMENT_ID;
    document.head.appendChild(s);
  }

  // Clicks through to Google Play, as their own event so they can be marked as a key event.
  document.addEventListener("click", function (e) {
    if (!loaded) return;
    var a = e.target.closest && e.target.closest('a[href*="play.google.com/store/apps"]');
    if (!a) return;
    gtag("event", "play_store_click", {
      link_url: a.href,
      link_text: (a.textContent || "").trim().slice(0, 100),
      page_path: location.pathname
    });
  }, true);

  function removeBanner() {
    var b = document.getElementById("consent-banner");
    if (b) b.remove();
  }

  function showBanner() {
    if (document.getElementById("consent-banner")) return;
    var b = document.createElement("div");
    b.id = "consent-banner";
    b.className = "consent";
    b.setAttribute("role", "region");
    b.setAttribute("aria-label", "Analytics and ad measurement consent");
    b.innerHTML =
      '<p>May we count visits with Google Analytics, and tell Google Ads if a click on our ad led to Google Play? ' +
      'No personalised ads, no cross-site profiles. <a href="/privacy#website">Details</a></p>' +
      '<div class="consent-actions">' +
      '<button type="button" class="btn btn-ghost btn-sm" data-consent="denied">No thanks</button>' +
      '<button type="button" class="btn btn-primary btn-sm" data-consent="granted">Accept</button>' +
      '</div>';
    b.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-consent");
      if (!v) return;
      saveChoice(v);
      removeBanner();
      if (v !== "granted") return;
      if (loaded) window.gtag("consent", "update", { analytics_storage: "granted", ad_storage: "granted", ad_user_data: "granted" });
      else loadGa();
    });
    document.body.appendChild(b);
  }

  // Lets privacy.html offer "change my choice".
  window.afvResetConsent = function () {
    try { localStorage.removeItem(CONSENT_KEY); } catch (e) { /* ignore */ }
    if (loaded) {
      // gtag cannot be unloaded from a running page; stop storage now, reload finishes the job.
      window.gtag("consent", "update", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied" });
    }
    showBanner();
  };

  var choice = readChoice();
  if (choice === "granted") {
    loadGa();
  } else if (choice !== "denied") {
    if (document.body) showBanner();
    else document.addEventListener("DOMContentLoaded", showBanner);
  }
})();
