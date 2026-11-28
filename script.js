/* Haryana Road Link — site behaviour
   -------------------------------------------------------------------------
   1. Mobile navigation
   2. Form validation (inline, accessible)
   3. Submission to the Google Sheet endpoint
   4. Email fallback built from whatever the visitor has typed
   ------------------------------------------------------------------------- */

/* ---- CONFIGURATION -------------------------------------------------------
   Paste the Google Apps Script Web App URL here after deploying.
   Until then forms tell the visitor to use the email button or call.
   -------------------------------------------------------------------------- */
var HRL = {
  sheetEndpoint: "https://script.google.com/macros/s/AKfycbyry8z3Pbln-y7keLGuzCrL4M7sbhT4pKqNNiODM259CzLa81OAvFuXlUIQX2EUfBVy3A/exec",
  phonePrimary:  "+919253637020",
  phoneAlt:      "+919733446629",
  email:         "haryanaroadlink@gmail.com"
};

(function () {
  "use strict";

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------------------------- preloader */
  /* A truck crosses the road, then the page takes over. It never blocks:
     whatever happens, it is gone within 1.6s. */
  var loader = document.getElementById("loader");
  if (loader) {
    var dismiss = function () {
      if (loader.classList.contains("is-gone")) return;
      loader.classList.add("is-gone");
      document.body.classList.remove("is-loading");
      window.setTimeout(function () { loader.remove(); }, 600);
    };
    if (reduced) {
      dismiss();
    } else {
      window.setTimeout(dismiss, 1600);
      window.addEventListener("load", function () { window.setTimeout(dismiss, 650); });
    }
  }

  /* --------------------------------------------- reveal on first view */
  /* Safety net: whatever happens, nothing stays hidden past 2.5 seconds. */
  window.setTimeout(function () {
    document.querySelectorAll("[data-reveal]:not(.is-in)").forEach(function (el) {
      el.classList.add("is-in");
    });
  }, 2500);

  if (!reduced && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        io.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    document.querySelectorAll("[data-reveal]").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll("[data-reveal]").forEach(function (el) { el.classList.add("is-in"); });
  }

  /* -------------------------------------------------------- light / dark */
  var modeBtn = document.querySelector(".mode-toggle");
  if (modeBtn) {
    var setMode = function (mode, remember) {
      document.documentElement.setAttribute("data-mode", mode);
      modeBtn.setAttribute("aria-pressed", mode === "dark" ? "true" : "false");
      modeBtn.setAttribute("aria-label",
        mode === "dark" ? "Switch to light mode" : "Switch to dark mode");
      if (remember) {
        try { localStorage.setItem("hrl-mode", mode); } catch (e) {}
      }
    };
    setMode(document.documentElement.getAttribute("data-mode") || "light", false);
    modeBtn.addEventListener("click", function () {
      var next = document.documentElement.getAttribute("data-mode") === "dark" ? "light" : "dark";
      setMode(next, true);
    });
    /* follow the device if the visitor has never chosen for themselves */
    var mq = window.matchMedia("(prefers-color-scheme: dark)");
    var onSystem = function (e) {
      var saved = null;
      try { saved = localStorage.getItem("hrl-mode"); } catch (err) {}
      if (!saved) setMode(e.matches ? "dark" : "light", false);
    };
    if (mq.addEventListener) mq.addEventListener("change", onSystem);
  }

  /* ---------------------------------------------------------- navigation */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("primary-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ------------------------------------------------- one FAQ open at a time */
  var faqs = document.querySelectorAll(".faq details");
  faqs.forEach(function (d) {
    d.addEventListener("toggle", function () {
      if (!d.open || window.innerWidth > 760) return;
      faqs.forEach(function (other) { if (other !== d) other.open = false; });
    });
  });

  /* ------------------------------------------------------- client filter */
  var tabs = document.querySelectorAll(".tab[data-sector]");
  if (tabs.length) {
    var items = document.querySelectorAll(".clients li");
    var count = document.querySelector("[data-client-count]");
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var sector = tab.dataset.sector;
        var shown = 0;
        tabs.forEach(function (t) { t.setAttribute("aria-selected", t === tab ? "true" : "false"); });
        items.forEach(function (li) {
          var show = sector === "all" || li.dataset.sector === sector;
          li.hidden = !show;
          if (show) { shown++; li.style.animationDelay = (shown * 28) + "ms"; }
        });
        if (count) {
          count.textContent = sector === "all"
            ? "Showing all 22 clients"
            : "Showing " + shown + (shown === 1 ? " client" : " clients");
        }
      });
    });
  }

  /* ------------------------------------------------------------ forms */
  var LABELS = {};
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    var status = form.querySelector(".form-status");

    /* --- collect readable "Label: value" pairs from the current state --- */
    function readValues() {
      var out = [];
      form.querySelectorAll("input, select, textarea").forEach(function (el) {
        if (!el.name || el.type === "hidden" || el.classList.contains("hp-input")) return;
        var value = (el.value || "").trim();
        if (!value) return;
        var label = form.querySelector('label[for="' + el.id + '"]');
        var text = label ? label.textContent.replace("*", "").trim() : el.name;
        out.push({ label: text, value: value, name: el.name });
      });
      return out;
    }

    function asMessage() {
      var lines = readValues().map(function (f) { return f.label + ": " + f.value; });
      var head = "Enquiry from the Haryana Road Link website — " + form.dataset.label + ".";
      return lines.length ? head + "\n\n" + lines.join("\n") : head;
    }

    /* --- validation --- */
    function validateField(el) {
      var wrap = el.closest(".field");
      if (!wrap) return true;
      var err = wrap.querySelector(".error");
      var value = (el.value || "").trim();
      var message = "";

      if (el.required && !value) {
        message = "Please fill this in.";
      } else if (value && el.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) {
        message = "Please check the email address.";
      } else if (value && el.type === "tel" && value.replace(/\D/g, "").length < 10) {
        message = "Please enter a 10-digit mobile number.";
      }

      el.setAttribute("aria-invalid", message ? "true" : "false");
      if (err) err.textContent = message;
      return !message;
    }

    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      el.addEventListener("blur", function () { validateField(el); });
      el.addEventListener("input", function () {
        if (el.getAttribute("aria-invalid") === "true") validateField(el);
      });
    });

    /* --- email fallback, kept in sync with whatever has been typed --- */
    var mailLink = form.querySelector("[data-mail]");
    function refreshFallbacks() {
      var body = asMessage();
      if (mailLink) {
        mailLink.href = "mailto:" + HRL.email +
          "?subject=" + encodeURIComponent("[" + form.dataset.label + "] Website enquiry") +
          "&body=" + encodeURIComponent(body);
      }
    }
    refreshFallbacks();
    form.addEventListener("input", refreshFallbacks);
    form.addEventListener("change", refreshFallbacks);

    /* --- submit --- */
    form.addEventListener("submit", function (e) {
      e.preventDefault();

      var fields = Array.prototype.slice.call(form.querySelectorAll("input, select, textarea"));
      var ok = true;
      var firstBad = null;
      fields.forEach(function (el) {
        if (el.classList.contains("hp-input")) return;
        if (!validateField(el)) { ok = false; if (!firstBad) firstBad = el; }
      });
      if (!ok) {
        status.innerHTML = '<span class="bad">Some details are missing. Please check the highlighted fields.</span>';
        if (firstBad) firstBad.focus();
        return;
      }

      /* honeypot — bots fill hidden fields, people do not */
      var hp = form.querySelector(".hp-input");
      if (hp && hp.value) return;

      var button = form.querySelector('button[type="submit"]');
      var originalLabel = button.textContent;

      if (!HRL.sheetEndpoint) {
        status.innerHTML = '<span class="bad">The enquiry desk is not connected yet. Please use the email button below — it already contains your details — or call us.</span>';
        return;
      }

      button.disabled = true;
      button.textContent = "Sending…";
      status.innerHTML = "";

      var payload = { formType: form.dataset.form, formLabel: form.dataset.label, page: location.pathname };
      readValues().forEach(function (f) { payload[f.name] = f.value; });

      fetch(HRL.sheetEndpoint, {
        method: "POST",
        mode: "no-cors",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(payload)
      }).then(function () {
        status.innerHTML = '<span class="ok">' + form.dataset.thanks + '</span>';
        form.reset();
        refreshFallbacks();
        status.scrollIntoView({ block: "center", behavior: "smooth" });
      }).catch(function () {
        status.innerHTML = '<span class="bad">We could not send that just now. Please use the email button below, or call +91 92536 37020.</span>';
      }).finally(function () {
        button.disabled = false;
        button.textContent = originalLabel;
      });
    });
  });
})();
