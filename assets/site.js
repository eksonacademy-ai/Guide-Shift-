(function () {
  'use strict';

  /* Optional LinkedIn advertising measurement. */
  var cookieBanner = document.getElementById('cookie-preferences');
  if (cookieBanner) {
    var preferenceKey = 'gs-marketing-consent';
    var insightStarted = false;
    var settingsTrigger = null;

    function loadLinkedInInsight() {
      if (insightStarted) return;
      insightStarted = true;
      var partnerId = '11471225';
      window._linkedin_partner_id = partnerId;
      window._linkedin_data_partner_ids = window._linkedin_data_partner_ids || [];
      window._linkedin_data_partner_ids.push(partnerId);
      if (!window.lintrk) {
        window.lintrk = function (action, detail) { window.lintrk.q.push([action, detail]); };
        window.lintrk.q = [];
      }
      var insight = document.createElement('script');
      insight.async = true;
      insight.src = 'https://snap.licdn.com/li.lms-analytics/insight.min.js';
      document.head.appendChild(insight);
    }

    function savedMarketingChoice() {
      try { return localStorage.getItem(preferenceKey); } catch (error) { return null; }
    }

    function applyMarketingChoice(choice) {
      var accepted = choice === 'accepted';
      // A fresh document stops the loaded third-party script after withdrawal.
      if (!accepted && insightStarted) {
        window.location.reload();
        return;
      }
      cookieBanner.hidden = accepted || choice === 'declined';
      if (accepted) loadLinkedInInsight();
    }

    document.querySelectorAll('[data-cookie-settings]').forEach(function (control) {
      control.hidden = false;
      control.addEventListener('click', function () {
        settingsTrigger = control;
        cookieBanner.hidden = false;
        document.getElementById('cookie-title').focus({ preventScroll: true });
      });
    });
    cookieBanner.querySelectorAll('[data-marketing-choice]').forEach(function (control) {
      control.addEventListener('click', function () {
        var choice = control.dataset.marketingChoice;
        try { localStorage.setItem(preferenceKey, choice); } catch (error) { /* Choice applies to this page. */ }
        applyMarketingChoice(choice);
        if (settingsTrigger) settingsTrigger.focus({ preventScroll: true });
        settingsTrigger = null;
      });
    });
    cookieBanner.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && settingsTrigger) {
        cookieBanner.hidden = true;
        settingsTrigger.focus({ preventScroll: true });
        settingsTrigger = null;
      }
    });
    window.addEventListener('storage', function (event) {
      if (event.key === preferenceKey || event.key === null) applyMarketingChoice(savedMarketingChoice());
    });
    window.addEventListener('pageshow', function (event) {
      if (event.persisted) applyMarketingChoice(savedMarketingChoice());
    });
    applyMarketingChoice(savedMarketingChoice());
  }

  /* Preloader: once per session, never shorter than 700 ms, never longer than 3 s. */
  var pl = document.getElementById('preloader');
  if (pl) {
    var plDone = false, plStart = window.__plStart || Date.now();
    var plHide = function () {
      if (plDone) return; plDone = true;
      setTimeout(function () {
        pl.classList.add('pl-done');
        setTimeout(function () { if (pl.parentNode) pl.parentNode.removeChild(pl); }, 700);
      }, Math.max(0, 700 - (Date.now() - plStart)));
    };
    if (document.readyState === 'complete') plHide(); else window.addEventListener('load', plHide);
    setTimeout(plHide, 3000);
  }

  /* Days until Dynamics 365 Guides end of support (31 Dec 2026). */
  var days = document.getElementById('days'), ntext = document.getElementById('ntext');
  if (days) {
    var left = Math.ceil((new Date(2027, 0, 1) - new Date()) / 864e5);
    if (left > 1) days.textContent = left + ' days left';
    else if (left === 1) days.textContent = '1 day left';
    else if (ntext) ntext.textContent = 'Dynamics 365 Guides and Remote Assist reached end of support on 31 December 2026';
  }

  /* Header shadow and reading progress bar. */
  var header = document.querySelector('header.site');
  var bar = document.createElement('div');
  bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  function onScroll() {
    var y = window.pageYOffset || document.documentElement.scrollTop;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(y / max, 1) : 0) + ')';
    if (header) header.classList.toggle('scrolled', y > 8);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Main navigation and disclosure groups. */
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('mainnav');
  if (btn && nav) {
    var groups = Array.from(nav.querySelectorAll('.nav-dropdown'));
    var closeGroups = function () { groups.forEach(function (group) { group.open = false; }); };
    var setMenu = function (open) {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
      if (!open) closeGroups();
    };
    btn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    groups.forEach(function (group) {
      group.querySelector('summary').addEventListener('click', function () {
        groups.forEach(function (other) { if (other !== group) other.open = false; });
      });
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('click', function (event) {
      if (!nav.contains(event.target) && !btn.contains(event.target)) closeGroups();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      var group = groups.find(function (item) { return item.open; });
      if (group) {
        group.open = false;
        group.querySelector('summary').focus();
      } else if (nav.classList.contains('open')) {
        setMenu(false);
        btn.focus();
      }
    });
  }

  /* Images: show a branded placeholder until the file exists, then show the picture.
     If the exact file name is not found, the same name with another common extension is tried. */
  var EXTS = ['webp', 'jpg', 'png', 'jpeg'];
  Array.prototype.forEach.call(document.querySelectorAll('.slot img'), function (img) {
    var slot = img.closest('.slot');
    var tried = {};
    var m = /^(.*)\.([a-z]+)$/i.exec(img.getAttribute('src') || '');
    if (m) tried[m[2].toLowerCase()] = true;
    var ok = function () { slot.classList.add('ok'); slot.classList.remove('miss'); };
    var miss = function () {
      if (m) {
        for (var i = 0; i < EXTS.length; i++) {
          if (!tried[EXTS[i]]) { tried[EXTS[i]] = true; img.src = m[1] + '.' + EXTS[i]; return; }
        }
      }
      slot.classList.add('miss'); slot.classList.remove('ok');
    };
    img.addEventListener('load', ok);
    img.addEventListener('error', miss);
    if (img.complete) { if (img.naturalWidth > 0) ok(); else miss(); }
  });

  /* Tab groups for industry links and platform views. */
  document.querySelectorAll('[data-tablist]').forEach(function (tabList) {
    var tabs = Array.from(tabList.querySelectorAll('[data-tab-target]'));
    var panels = tabs.map(function (tab) {
      return document.getElementById(tab.dataset.tabTarget);
    });

    function selectTab(index) {
      tabs.forEach(function (tab, i) {
        var selected = i === index;
        tab.setAttribute('aria-selected', String(selected));
        tab.tabIndex = selected ? 0 : -1;
        panels[i].hidden = !selected;
      });
      onScroll();
    }

    tabList.setAttribute('role', 'tablist');
    tabs.forEach(function (tab, i) {
      var panel = panels[i];
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', panel.id);
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', tab.id);
      panel.tabIndex = 0;

      tab.addEventListener('click', function (event) {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        selectTab(i);
      });
      tab.addEventListener('keydown', function (event) {
        var last = tabs.length - 1;
        var next = i;
        switch (event.key) {
          case 'ArrowRight': next = i === last ? 0 : i + 1; break;
          case 'ArrowLeft': next = i === 0 ? last : i - 1; break;
          case 'Home': next = 0; break;
          case 'End': next = last; break;
          case ' ': break;
          default: return;
        }
        event.preventDefault();
        selectTab(next);
        tabs[next].focus();
      });
    });
    selectTab(0);
    tabList.hidden = false;
  });

  /* Reveal on scroll with a small stagger inside each group. */
  var parts = ['.sechead', '.card', '.tbl', '.plan', '.industry', '.person', '.shot', '.split > *', '.g2 > *', '.g3 > *', '.g4 > *', '.g5 > *', 'details', '.cta .wrap > *'];
  var all = Array.prototype.slice.call(document.querySelectorAll(parts.map(function (p) { return 'main ' + p; }).join(',')));
  var targets = all.filter(function (el) {
    if (el.closest('.hero')) return false;
    for (var p = el.parentElement; p && p.tagName !== 'MAIN'; p = p.parentElement) { if (all.indexOf(p) !== -1) return false; }
    return true;
  });
  if ('IntersectionObserver' in window && targets.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          var t = en.target;
          t.classList.add('in'); io.unobserve(t);
          setTimeout(function () { t.classList.remove('reveal', 'in'); t.style.removeProperty('--d'); }, 1100);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (el) {
      var idx = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty('--d', Math.min(idx, 5) * 0.08 + 's');
      el.classList.add('reveal');
      io.observe(el);
    });
  }

  /* Enquiries share Web3Forms delivery and an email option. */
  var dateInput = document.getElementById('demo-date');
  var timeInput = document.getElementById('demo-time');
  if (dateInput) {
    dateInput.min = new Date().toISOString().slice(0, 10);
    dateInput.addEventListener('change', function () { timeInput.setCustomValidity(''); });
    timeInput.addEventListener('input', function () { timeInput.setCustomValidity(''); });
  }
  var formsConfig = document.querySelector('meta[name="web3forms-keys"]');
  var formKeys = formsConfig ? formsConfig.content.split(',') : [];
  document.querySelectorAll('.request-form').forEach(function (form) {
    var status = form.querySelector('[data-status]');
    var submit = form.querySelector('button[type="submit"]');
    var previousBody = '';
    var pendingKeys = formKeys;

    form.addEventListener('submit', async function (event) {
      event.preventDefault();
      if (submit.disabled) return;
      if (dateInput && form.contains(dateInput)) {
        if (new Date(dateInput.value + 'T' + timeInput.value + 'Z') <= new Date()) {
          timeInput.setCustomValidity('Choose a future date and time in GMT.');
          timeInput.reportValidity();
          return;
        }
      }
      var data = new FormData(form);
      if (data.get('botcheck')) return;
      data.delete('botcheck');
      var body = Array.from(data)
        .filter(function (entry) { return entry[1].trim(); })
        .map(function (entry) { return entry[0] + ': ' + entry[1].trim(); })
        .join('\n');

      if (!formKeys.length) {
        status.textContent = 'Send the draft from your email app to complete your request.';
        location.href = form.action + '?subject=' + encodeURIComponent(form.dataset.subject) +
          '&body=' + encodeURIComponent(body);
        return;
      }

      if (body !== previousBody) {
        previousBody = body;
        pendingKeys = formKeys;
      }
      submit.disabled = true;
      status.textContent = 'Sending your enquiry…';
      var results = await Promise.allSettled(pendingKeys.map(async function (key) {
        var response = await fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
          credentials: 'omit',
          body: JSON.stringify({
            access_key: key,
            subject: form.dataset.subject,
            from_name: 'GuideShift website',
            name: data.get('Name'),
            email: data.get('Work email'),
            message: body
          }),
          signal: AbortSignal.timeout(15000)
        });
        if (!response.ok || (await response.json()).success !== true) {
          throw new Error('The form service did not accept the enquiry.');
        }
      }));

      pendingKeys = pendingKeys.filter(function (key, i) { return results[i].status === 'rejected'; });
      if (pendingKeys.length) {
        status.textContent = pendingKeys.length < formKeys.length
          ? 'The form service accepted one delivery. Select Send again to retry the other.'
          : 'We couldn’t send your enquiry. Try again or email our team.';
      } else {
        status.textContent = 'Thank you. Your enquiry has been sent.';
        form.reset();
        previousBody = '';
      }
      submit.disabled = false;
    });
  });
})();
