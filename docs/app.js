"use strict";
/* cofflab catalog browser — pure filter/sort logic + DOM wiring.
   No third-party code, no tracking. Data: catalog.json from the repo. */

var REPO = "https://github.com/Coff0xc/cofflab";
var CATALOG_URL =
  "https://raw.githubusercontent.com/Coff0xc/cofflab/main/catalog.json";

function entryRelpath(id) {
  var m = /^CVE-(\d{4})-(\d+)$/.exec(id);
  if (m) {
    var bucket = String(Math.floor(parseInt(m[2], 10) / 10000) * 10000);
    while (bucket.length < 6) bucket = "0" + bucket;
    return "entries/" + m[1] + "/" + bucket + "/" + id;
  }
  if (id.indexOf("GHSA-") === 0) return "entries/ghsa/" + id;
  return "entries/misc/" + id;
}

function cvss31(item) {
  var best = null;
  (item.cvss || []).forEach(function (c) {
    if (c.version === "3.1" && (best === null || c.score > best)) best = c.score;
  });
  return best;
}

function productName(item, lang) {
  if (!item.product) return "";
  return item.product[lang] || item.product.en || "";
}

/* criteria: {q, category, minScore, maxScore, kev, wild, malware, code, repro, lang} */
function filterItems(items, criteria) {
  var q = (criteria.q || "").trim().toLowerCase();
  return items.filter(function (item) {
    if (criteria.category && item.category !== criteria.category) return false;
    if (criteria.kev && !item.kev) return false;
    if (criteria.wild && !item.in_the_wild) return false;
    if (criteria.malware && !item.malware) return false;
    if (criteria.code && !item.code_available) return false;
    if (criteria.repro && item.repro !== criteria.repro) return false;
    var s = cvss31(item);
    if (criteria.minScore !== null && criteria.minScore !== undefined) {
      if (s === null || s < criteria.minScore) return false;
    }
    if (criteria.maxScore !== null && criteria.maxScore !== undefined) {
      if (s === null || s > criteria.maxScore) return false;
    }
    if (q) {
      var hay = (
        item.id + " " +
        productName(item, "en") + " " +
        productName(item, "zh-TW") + " " +
        (item.affected || "")
      ).toLowerCase();
      if (hay.indexOf(q) === -1) return false;
    }
    return true;
  });
}

function sortItems(items, key) {
  var arr = items.slice();
  if (key === "score") {
    arr.sort(function (a, b) {
      var sa = cvss31(a), sb = cvss31(b);
      if (sa === null && sb === null) return a.id < b.id ? -1 : 1;
      if (sa === null) return 1;
      if (sb === null) return -1;
      return sb - sa || (a.id < b.id ? -1 : 1);
    });
  } else if (key === "collected") {
    arr.sort(function (a, b) {
      var ca = a.collected || "", cb = b.collected || "";
      return cb < ca ? -1 : cb > ca ? 1 : (a.id < b.id ? -1 : 1);
    });
  } else {
    arr.sort(function (a, b) { return a.id < b.id ? -1 : a.id > b.id ? 1 : 0; });
  }
  return arr;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    entryRelpath: entryRelpath,
    cvss31: cvss31,
    filterItems: filterItems,
    sortItems: sortItems
  };
}

/* ---------------- DOM wiring (browser only) ---------------- */
if (typeof document !== "undefined") {
  var STRINGS = {
    en: {
      title: "cofflab — vulnerability & threat tracking",
      sub: "Curated public PoCs for high-threat vulnerabilities. Filter the full catalog; every row links to its entry with sources, scores, and mitigation guidance.",
      search: "Search ID, product, vendor…",
      allCategories: "All categories",
      min: "CVSS 3.1 ≥", max: "≤",
      kev: "CISA KEV", wild: "🔥 In the wild", malware: "🦠 Malicious package", code: "Has PoC code",
      allRepro: "Any repro status",
      sortScore: "Sort: CVSS score", sortDate: "Sort: collected date", sortId: "Sort: ID",
      showing: function (n, total) { return n + " of " + total + " entries"; },
      capped: function (cap) { return "Showing first " + cap + " — narrow the filters to see the rest."; },
      loading: "Loading catalog…",
      failed: "Could not load catalog.json. The raw data is in the repository: ",
      colId: "ID", colProduct: "Product", colScore: "CVSS 3.1", colCat: "Category",
      colRepro: "Repro", colDate: "Collected",
      footer: "Only publicly available material is collected. For authorized security research and defense only."
    },
    "zh-TW": {
      title: "cofflab — 漏洞追蹤與威脅追蹤",
      sub: "高威脅漏洞公開 PoC 策展庫。篩選完整目錄；每列連到條目頁，含來源、評分與緩解方案。",
      search: "搜尋編號、產品、廠商…",
      allCategories: "全部分類",
      min: "CVSS 3.1 ≥", max: "≤",
      kev: "CISA KEV", wild: "🔥 在野利用", malware: "🦠 惡意包", code: "有 PoC 代碼",
      allRepro: "全部復現狀態",
      sortScore: "排序：CVSS 分數", sortDate: "排序：收錄日期", sortId: "排序：編號",
      showing: function (n, total) { return total + " 條中顯示 " + n + " 條"; },
      capped: function (cap) { return "只顯示前 " + cap + " 條——縮小篩選範圍看其餘。"; },
      loading: "目錄載入中…",
      failed: "catalog.json 載入失敗。原始資料在倉庫：",
      colId: "編號", colProduct: "產品", colScore: "CVSS 3.1", colCat: "分類",
      colRepro: "復現", colDate: "收錄",
      footer: "只收已經公開的材料。僅供授權安全研究與防禦。"
    }
  };
  var CATEGORIES = ["web", "ai", "net", "runtime", "db", "os"];
  var REPRO = ["Full", "Partial", "No target", "Pending"];
  var RENDER_CAP = 500;
  var lang = "en";
  var items = [];

  function el(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function criteria() {
    var min = parseFloat(el("minScore").value);
    var max = parseFloat(el("maxScore").value);
    return {
      q: el("q").value,
      category: el("category").value || null,
      minScore: isNaN(min) ? null : min,
      maxScore: isNaN(max) ? null : max,
      kev: el("kev").checked,
      wild: el("wild").checked,
      malware: el("malware").checked,
      code: el("code").checked,
      repro: el("repro").value || null
    };
  }

  function render() {
    var t = STRINGS[lang];
    var rows = sortItems(filterItems(items, criteria()), el("sort").value);
    el("count").textContent = t.showing(rows.length, items.length) +
      (rows.length > RENDER_CAP ? " " + t.capped(RENDER_CAP) : "");
    var html = "";
    rows.slice(0, RENDER_CAP).forEach(function (item) {
      var s = cvss31(item);
      var marks = (item.in_the_wild ? " 🔥" : "") + (item.malware ? " 🦠" : "") +
        (item.code_available === false ? " 📄" : "") +
        (item.kev ? ' <span class="kev">KEV</span>' : "");
      html += "<tr><td><a href=\"" + REPO + "/tree/main/" + entryRelpath(item.id) +
        "\">" + esc(item.id) + "</a>" + marks + "</td><td>" +
        esc(productName(item, lang)) + "</td><td>" +
        (s === null ? "—" : s.toFixed(1)) + "</td><td>" + esc(item.category) +
        "</td><td>" + esc(item.repro) + "</td><td>" + esc(item.collected || "") +
        "</td></tr>";
    });
    el("rows").innerHTML = html;
  }

  function applyLang() {
    var t = STRINGS[lang];
    document.title = t.title;
    el("title").textContent = t.title;
    el("sub").textContent = t.sub;
    el("q").placeholder = t.search;
    el("minLabel").textContent = t.min;
    el("maxLabel").textContent = t.max;
    el("kevLabel").textContent = t.kev;
    el("wildLabel").textContent = t.wild;
    el("malwareLabel").textContent = t.malware;
    el("codeLabel").textContent = t.code;
    el("footer").textContent = t.footer;
    el("colId").textContent = t.colId;
    el("colProduct").textContent = t.colProduct;
    el("colScore").textContent = t.colScore;
    el("colCat").textContent = t.colCat;
    el("colRepro").textContent = t.colRepro;
    el("colDate").textContent = t.colDate;
    var cat = el("category");
    cat.options[0].textContent = t.allCategories;
    var repro = el("repro");
    repro.options[0].textContent = t.allRepro;
    var sort = el("sort");
    sort.options[0].textContent = t.sortScore;
    sort.options[1].textContent = t.sortDate;
    sort.options[2].textContent = t.sortId;
    el("langToggle").textContent = lang === "en" ? "繁體中文" : "English";
    if (items.length) render();
  }

  document.addEventListener("DOMContentLoaded", function () {
    var cat = el("category");
    CATEGORIES.forEach(function (c) {
      var o = document.createElement("option"); o.value = c; o.textContent = c;
      cat.appendChild(o);
    });
    var repro = el("repro");
    REPRO.forEach(function (r) {
      var o = document.createElement("option"); o.value = r; o.textContent = r;
      repro.appendChild(o);
    });
    ["q", "category", "minScore", "maxScore", "kev", "wild", "malware", "code", "repro", "sort"]
      .forEach(function (id) {
        el(id).addEventListener("input", render);
        el(id).addEventListener("change", render);
      });
    el("langToggle").addEventListener("click", function () {
      lang = lang === "en" ? "zh-TW" : "en";
      applyLang();
    });
    applyLang();
    el("count").textContent = STRINGS[lang].loading;
    fetch(CATALOG_URL)
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) { items = data.items || []; render(); })
      .catch(function () {
        el("count").innerHTML = esc(STRINGS[lang].failed) +
          '<a href="' + REPO + '">github.com/Coff0xc/cofflab</a>';
      });
  });
}
