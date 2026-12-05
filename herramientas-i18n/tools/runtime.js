/* ---------- Dr. Grandel · idiomas: ES (por defecto, en el HTML) · CA · EU ----------
   - El castellano vive en el HTML. Aquí solo van CA y EU, por clave data-i18n.
   - Idioma: ?lang=ca|eu|es  >  el último elegido en este navegador  >  ES.
   - Los enlaces a otras webs *.dr-grandel.es llevan ?lang=xx para no perder el idioma.
   - Si una clave no existe en CA/EU, se queda el texto en castellano. */
(function(){
  var D = window.DRG_I18N || {}, LANGS = ["es","ca","eu"], KEY = "drg_lang";
  var html = document.documentElement;
  var ATTRS = [["alt","alt"],["aria","aria-label"],["title","title"],["ph","placeholder"]];
  function $$(s){ return Array.prototype.slice.call(document.querySelectorAll(s)); }

  /* guardar el castellano original */
  var ORIG = {}, ORIG_ATTR = {};
  $$("[data-i18n]").forEach(function(el){ ORIG[el.getAttribute("data-i18n")] = el.innerHTML; });
  ATTRS.forEach(function(a){
    $$("[data-i18n-"+a[0]+"]").forEach(function(el){ ORIG_ATTR[a[0]+":"+el.getAttribute("data-i18n-"+a[0])] = el.getAttribute(a[1]); });
  });
  var META = document.querySelector('meta[name="description"]');
  var CANON = document.querySelector('link[rel="canonical"]'), CANON_BASE = CANON ? CANON.getAttribute("href").split("?")[0] : "";
  var ORIG_TITLE = document.title, ORIG_DESC = META ? META.getAttribute("content") : "";
  var LINKS = $$("a[href]").map(function(a){ return {el:a, href:a.getAttribute("href")}; });

  function tr(l, k){ return (l !== "es" && D[l] && D[l][k] != null) ? D[l][k] : null; }

  function fixLink(o, l){
    var h = o.href, u;
    try { u = new URL(h, location.href); } catch(e){ return; }
    /* WhatsApp y email: texto ya escrito según idioma (si existe), si no el original */
    if (u.hostname === "wa.me" && D.wa){
      var t = l !== "es" && D.wa[l];
      if (t){ o.el.setAttribute("href", h.split("?")[0] + "?text=" + encodeURIComponent(t)); }
      else o.el.setAttribute("href", h);
      return;
    }
    if (u.protocol === "mailto:" && D.mail){
      var s = l !== "es" && D.mail[l];
      if (s){ var base = h.split("?")[0]; o.el.setAttribute("href", base + "?subject=" + encodeURIComponent(s)); }
      else o.el.setAttribute("href", h);
      return;
    }
    /* otras webs de Dr. Grandel: conservar el idioma */
    if (/(^|\.)dr-grandel\.es$/.test(u.hostname) && u.hostname !== location.hostname){
      if (l === "es") u.searchParams.delete("lang"); else u.searchParams.set("lang", l);
      o.el.setAttribute("href", u.toString());
    }
  }

  function apply(l){
    if (LANGS.indexOf(l) < 0) l = "es";
    html.lang = l;
    if (CANON) CANON.setAttribute("href", CANON_BASE + (l === "es" ? "" : "?lang=" + l));
    $$("[data-i18n]").forEach(function(el){
      var k = el.getAttribute("data-i18n"), v = tr(l, k);
      el.innerHTML = v != null ? v : ORIG[k];
    });
    ATTRS.forEach(function(a){
      $$("[data-i18n-"+a[0]+"]").forEach(function(el){
        var k = el.getAttribute("data-i18n-"+a[0]), v = tr(l, "@"+a[0]+":"+k);
        el.setAttribute(a[1], v != null ? v : ORIG_ATTR[a[0]+":"+k]);
      });
    });
    var m = D.meta || {};
    document.title = (l !== "es" && m.title && m.title[l]) || ORIG_TITLE;
    if (META) META.setAttribute("content", (l !== "es" && m.description && m.description[l]) || ORIG_DESC);
    if (D.vars) Object.keys(D.vars).forEach(function(v){
      var val = D.vars[v][l] || D.vars[v].es; html.style.setProperty(v, JSON.stringify(val));
    });
    LINKS.forEach(function(o){ fixLink(o, l); });
    $$(".lang-sel button").forEach(function(b){ b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === l)); });
    try { localStorage.setItem(KEY, l); } catch(e){}
    try {
      var u = new URL(location.href);
      if (l === "es") u.searchParams.delete("lang"); else u.searchParams.set("lang", l);
      history.replaceState(null, "", u.pathname + u.search + u.hash);
    } catch(e){}
    current = l;
  }

  /* selector: tres botones; en móvil, uno que despliega los otros dos */
  var current = "es", sel = document.querySelector(".lang-sel");
  function mobile(){ return window.matchMedia("(max-width:600px)").matches; }
  function openSel(){ var n = 0; sel.classList.add("open");
    sel.querySelectorAll("button").forEach(function(b){ if (b.getAttribute("data-lang") !== current){ n++; b.style.top = (n*42)+"px"; } }); }
  function closeSel(){ sel.classList.remove("open"); sel.querySelectorAll("button").forEach(function(b){ b.style.top = ""; }); }
  if (sel){
    sel.addEventListener("click", function(e){
      var b = e.target.closest("button[data-lang]"); if (!b) return;
      var l = b.getAttribute("data-lang");
      if (mobile() && !sel.classList.contains("open") && l === current){ openSel(); e.stopPropagation(); return; }
      closeSel(); apply(l);
    });
    document.addEventListener("click", function(e){ if (!sel.contains(e.target)) closeSel(); });
    document.addEventListener("keydown", function(e){ if (e.key === "Escape") closeSel(); });
  }

  /* arranque */
  var start = "es";
  var q = null;
  try { q = new URLSearchParams(location.search).get("lang"); if (q) q = q.toLowerCase(); } catch(e){}
  if (q && LANGS.indexOf(q) >= 0) start = q;
  else { try { var sv = localStorage.getItem(KEY); if (LANGS.indexOf(sv) >= 0) start = sv; } catch(e){} }
  apply(start);
})();
