/**
 * Featured Resources: reference popup, reading list, voting, filtering.
 * Depends on window.FORRT_FEATURED being set by featured_global.html. The publication
 * cards (window.FORRT_PUB_CARDS_URL, about 2 MB) are fetched only when a reference or the
 * reading list needs an entry the featured data doesn't have.
 */
(function () {
  'use strict';

  /* ---- Helpers ---- */
  function onReady(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn);
    } else {
      fn();
    }
  }

  function escHtml(s) {
    var d = document.createElement('div');
    d.textContent = s;
    return d.innerHTML;
  }

  /** Decode HTML entities without parsing markup (a textarea's content is text only). */
  function decodeEntities(s) {
    var t = document.createElement('textarea');
    t.innerHTML = s || '';
    return t.value;
  }

  /** Titles and references from Crossref carry <i>, <em> and <scp>: escape, then restore those.
      Same rule as layouts/partials/clusters/rich_text.html. */
  function richText(s) {
    return escHtml(decodeEntities(s).replace(/\s+/g, ' ').trim())
      .replace(/&lt;(i|em)&gt;([\s\S]*?)&lt;\/\1&gt;/g, '<i>$2</i>')
      .replace(/&lt;scp&gt;([\s\S]*?)&lt;\/scp&gt;/g, '<span class="scp">$1</span>');
  }

  /** The same text without markup, for copying and the PDF. */
  /** "practice/tools" -> "Practice/tools", "Journal Article" -> "Journal article"; words in capitals stay
      (layouts/partials/clusters/sentence_case.html has the same rule). */
  function sentenceCase(s) {
    return String(s).trim().split(' ').map(function (w, i) {
      if (i === 0) return w.charAt(0).toUpperCase() + w.slice(1);
      return w === w.toUpperCase() ? w : w.toLowerCase();
    }).join(' ');
  }

  // The site's copy feedback (assets/js/references.js): a check in the icon's place, only once copied.
  function copyWithFeedback(button, text) {
    if (window.forrtCopy) window.forrtCopy(button, text);
    else navigator.clipboard.writeText(text).catch(function () { window.prompt('Copy this text:', text); });
  }

  function plainText(s) {
    return decodeEntities(s).replace(/<\/?(?:i|em|scp)>/gi, '').replace(/\s+/g, ' ').trim();
  }

  /** Flat lookup: DOI → resource object across all clusters. */
  function buildResourceIndex(data) {
    var idx = {};
    if (!data || !data.clusters) return idx;
    Object.keys(data.clusters).forEach(function (cn) {
      data.clusters[cn].forEach(function (r) {
        if (r.doi) idx[r.doi] = r;
      });
    });
    return idx;
  }

  /** Returns a function that fetches the publication cards once and merges them into idx
   *  (featured entries take precedence). It always resolves; after a failed fetch the
   *  next call tries again. */
  function pubCardLoader(idx, url) {
    var pending = null;
    return function () {
      if (!pending) {
        pending = !url ? Promise.resolve() : fetch(url)
          .then(function (res) {
            if (!res.ok) throw new Error('HTTP ' + res.status);
            return res.json();
          })
          .then(function (cards) {
            Object.keys(cards || {}).forEach(function (doi) {
              if (!idx[doi]) idx[doi] = cards[doi];
            });
          })
          .catch(function () { pending = null; });
      }
      return pending;
    };
  }

  /* ================================================================
     REFERENCE POPUP
     ================================================================ */
  function initReferencePopup(resourceIdx, loadPubCards) {
    var backdrop = document.getElementById('fr-ref-popup-backdrop');
    var body = document.getElementById('fr-ref-popup-body');
    var closeBtn = backdrop ? backdrop.querySelector('.ref-popup-close') : null;
    if (!backdrop || !body) return;

    var latest = null;  // the reference asked for last, so a slow fetch can't open an older one
    var returnTo = null;  // the control that opened the dialog, which gets focus back on close
    var dialog = backdrop.querySelector('.ref-popup');

    function focusables() {
      return Array.prototype.filter.call(
        dialog.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'),
        function (el) { return el.getClientRects().length > 0; });
    }

    function open(doi, trigger) {
      latest = doi;
      if (trigger) returnTo = trigger;
      var r = resourceIdx[doi];
      if (!r) {
        if (trigger) trigger.setAttribute('aria-busy', 'true');
        loadPubCards().then(function () {
          if (trigger) trigger.removeAttribute('aria-busy');
          if (latest === doi && resourceIdx[doi]) open(doi);
        });
        return;
      }
      var html = '';
      // Tags + title
      if (r.focus || r.resource_type) {
        html += '<p class="card-kind">' + (r.focus ? '<span class="card-purpose">' + escHtml(sentenceCase(r.focus)) + '</span> ' : '') +
          (r.resource_type ? escHtml(sentenceCase(r.resource_type)) : '') + '</p>';
      }
      html += '<div class="ref-popup-title">' + richText(r.title) + '</div>';

      // APA
      if (r.apa) {
        html += '<div class="ref-section">';
        html += '<div class="ref-section-label">APA reference</div>';
        html += '<div class="ref-apa">' + richText(r.apa) + '</div>';
        html += '<div class="ref-copy-row">';
        html += '<button class="ref-copy-btn" type="button" data-copy="apa" data-doi="' + escHtml(doi) + '">' +
          '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="8" height="10" rx="1"/><path d="M5 3V2a1 1 0 011-1h5a1 1 0 011 1v9a1 1 0 01-1 1h-1"/></svg>' +
          ' <span class="copy-label">Copy APA</span></button>';
        if (r.bibtex) {
          html += '<button class="ref-copy-btn" type="button" data-copy="bibtex" data-doi="' + escHtml(doi) + '">' +
            '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="8" height="10" rx="1"/><path d="M5 3V2a1 1 0 011-1h5a1 1 0 011 1v9a1 1 0 01-1 1h-1"/></svg>' +
            ' <span class="copy-label">Copy BibTeX</span></button>';
        }
        html += '</div></div>';
      }

      // Abstract
      if (r.abstract) {
        html += '<div class="ref-section">';
        html += '<div class="ref-section-label">Abstract</div>';
        html += '<div class="ref-abstract">' + escHtml(r.abstract) + '</div>';
        html += '</div>';
      }

      // DOI + OA
      html += '<div class="ref-divider"></div>';
      html += '<div class="ref-doi-row">';
      var doiUrl = 'https://doi.org/' + encodeURIComponent(doi);
      html += '<a href="' + doiUrl + '" target="_blank" rel="noopener" class="ref-doi-link">' + escHtml(doiUrl) + '</a>';
      if (r.oa_url) {
        html += '<span class="ref-oa-badge open">' +
          '<svg viewBox="0 0 16 16" fill="currentColor"><circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 5v6M5 8h6"/></svg>' +
          ' Open Access</span>';
        html += '<a href="' + escHtml(r.oa_url) + '" target="_blank" rel="noopener" class="ref-oa-link">' +
          '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 3H3v10h10v-3M9 1h6v6M9 7L15 1"/></svg>' +
          ' Free PDF</a>';
      }
      html += '</div>';

      body.innerHTML = html;
      backdrop.classList.add('open');
      document.body.style.overflow = 'hidden';
      /* Focus moves into the dialog, on its first control (Close), so Tab and Escape act on it. */
      if (dialog) dialog.setAttribute('tabindex', '-1');
      (closeBtn || dialog).focus({ preventScroll: true });
    }

    function close() {
      if (!backdrop.classList.contains('open')) return;
      backdrop.classList.remove('open');
      body.innerHTML = '';
      document.body.style.overflow = '';
      if (returnTo && document.contains(returnTo)) returnTo.focus({ preventScroll: true });
      returnTo = null;
    }

    // Event delegation: ref trigger buttons
    document.addEventListener('click', function (e) {
      var trigger = e.target.closest('.fr-ref-trigger[data-doi]');
      if (trigger) {
        e.preventDefault();
        open(trigger.getAttribute('data-doi'), trigger);
        return;
      }
      // Copy buttons inside popup
      var copyBtn = e.target.closest('.ref-copy-btn[data-copy]');
      if (copyBtn) {
        e.preventDefault();
        var type = copyBtn.getAttribute('data-copy');
        var d = copyBtn.getAttribute('data-doi');
        var res = resourceIdx[d];
        if (!res) return;
        var text = type === 'bibtex' ? res.bibtex : plainText(res.apa);
        copyWithFeedback(copyBtn, text);
        return;
      }
    });

    // Close handlers
    if (closeBtn) closeBtn.addEventListener('click', close);
    backdrop.addEventListener('click', function (e) {
      if (e.target === backdrop) close();
    });
    document.addEventListener('keydown', function (e) {
      if (!backdrop.classList.contains('open')) return;
      if (e.key === 'Escape') { close(); return; }
      if (e.key !== 'Tab') return;
      /* Tab stays inside the dialog: from the last control back to the first, and the other way. */
      var items = focusables();
      if (!items.length) { e.preventDefault(); return; }
      var first = items[0], last = items[items.length - 1];
      var inside = dialog.contains(document.activeElement);
      if (e.shiftKey && (document.activeElement === first || !inside)) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && (document.activeElement === last || !inside)) { e.preventDefault(); first.focus(); }
    });
  }

  /* ================================================================
     READING LIST
     ================================================================ */
  function initReadingList(resourceIdx, loadPubCards) {
    var LS_KEY = 'forrt-reading-list';
    var LS_TOOLTIP_KEY = 'forrt-rl-tooltip-shown';
    var pill = document.getElementById('fr-rl-pill');
    var pillCount = document.getElementById('fr-rl-pill-count');
    var tooltip = document.getElementById('fr-rl-tooltip');
    var tooltipDismiss = document.getElementById('fr-rl-tooltip-dismiss');
    var backdrop = document.getElementById('fr-rl-backdrop');
    var panel = document.getElementById('fr-rl-panel');
    var panelClose = document.getElementById('fr-rl-panel-close');
    var panelBody = document.getElementById('fr-rl-panel-body');
    var exportBtn = document.getElementById('fr-rl-export');

    function getList() {
      try { return JSON.parse(localStorage.getItem(LS_KEY)) || []; }
      catch (e) { return []; }
    }
    function setList(arr) {
      localStorage.setItem(LS_KEY, JSON.stringify(arr));
    }

    function updateUI() {
      var list = getList();
      // Pill visibility
      if (pill) {
        pill.classList.toggle('visible', list.length > 0);
        if (pillCount) pillCount.textContent = list.length;
      }
      // Bookmark button states
      document.querySelectorAll('.fr-bookmark-btn[data-doi]').forEach(function (btn) {
        var doi = btn.getAttribute('data-doi');
        var saved = list.indexOf(doi) !== -1;
        btn.classList.toggle('saved', saved);
        var span = btn.querySelector('span');
        if (span) span.textContent = saved ? 'Saved' : 'Save';
      });
    }

    function toggleSave(doi) {
      var list = getList();
      var idx = list.indexOf(doi);
      if (idx === -1) {
        list.push(doi);
        // First-save tooltip
        if (tooltip && !localStorage.getItem(LS_TOOLTIP_KEY)) {
          localStorage.setItem(LS_TOOLTIP_KEY, '1');
          tooltip.classList.add('visible');
          setTimeout(function () { tooltip.classList.remove('visible'); }, 6000);
        }
      } else {
        list.splice(idx, 1);
      }
      setList(list);
      updateUI();
    }

    function renderPanel() {
      if (!panelBody) return;
      var list = getList();
      if (list.length === 0) {
        panelBody.innerHTML = '<div class="rl-panel-empty">No saved resources yet.</div>';
        return;
      }
      // OA icons (inline SVG, from Wikimedia Commons PLoS OA logos, public domain)
      var OA_ICON = '<svg class="rl-oa-icon rl-oa-open" viewBox="0 0 640 1000" aria-label="Open Access"><path fill="none" stroke="#008400" stroke-width="105" d="M111 308v-36c0-116 94-209 209-209s209 93 209 209v258"/><circle cx="320" cy="681" r="256" fill="none" stroke="#008400" stroke-width="105"/><circle cx="321" cy="682" r="86" fill="#008400"/></svg>';
      var html = '';
      list.forEach(function (doi) {
        var r = resourceIdx[doi] || {};
        html += '<div class="rl-panel-item" data-doi="' + escHtml(doi) + '">';

        // Header row (always visible)
        html += '<div class="rl-panel-item-header">';
        html += '<button class="rl-panel-item-toggle" aria-label="Show details" aria-expanded="false">';
        html += '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6l4 4 4-4"/></svg>';
        html += '</button>';
        html += '<div class="rl-panel-item-info">';
        html += '<div class="rl-panel-item-title">' + (r.title ? richText(r.title) : escHtml(doi)) + '</div>';
        html += '<div class="rl-panel-item-ref">' + escHtml(r.short_ref || '') + '</div>';
        html += '</div>';
        html += '<button class="rl-panel-item-remove" data-doi="' + escHtml(doi) + '" aria-label="Remove">&times;</button>';
        html += '</div>';

        // Details section (collapsed by default)
        html += '<div class="rl-panel-item-details">';
        if (r.apa) {
          html += '<div class="rl-detail-ref-row">';
          html += '<div class="rl-detail-apa">' + richText(r.apa) + '</div>';
          html += '<button class="rl-detail-copy" type="button" data-copy-apa="' + escHtml(doi) + '" title="Copy APA reference" aria-label="Copy APA reference">';
          html += '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="8" height="10" rx="1"/><path d="M5 3V2a1 1 0 011-1h5a1 1 0 011 1v9a1 1 0 01-1 1h-1"/></svg>';
          html += '</button>';
          html += '</div>';
        }
        if (r.abstract) {
          html += '<div class="rl-detail-abstract-wrap">';
          html += '<div class="rl-detail-abstract">' + escHtml(r.abstract) + '</div>';
          html += '<button class="rl-detail-show-more">Show more</button>';
          html += '</div>';
        }
        // DOI + OA icon + Free PDF — compact one-liner
        html += '<div class="rl-detail-meta">';
        html += '<a href="https://doi.org/' + encodeURIComponent(doi) + '" target="_blank" rel="noopener" class="rl-detail-doi-link">doi.org/' + escHtml(doi) + '</a>';
        if (r.oa_url) {
          html += OA_ICON;
          html += '<a href="' + escHtml(r.oa_url) + '" target="_blank" rel="noopener" class="rl-detail-pdf-link">Free PDF</a>';
        }
        html += '</div>';
        html += '</div>'; // end details

        html += '</div>'; // end item
      });
      panelBody.innerHTML = html;
    }

    function openPanel() {
      renderPanel();
      if (getList().some(function (doi) { return !resourceIdx[doi]; })) {
        loadPubCards().then(renderPanel);
      }
      if (backdrop) backdrop.classList.add('open');
      if (panel) panel.classList.add('open');
      document.body.style.overflow = 'hidden';
    }

    function closePanel() {
      if (backdrop) backdrop.classList.remove('open');
      if (panel) panel.classList.remove('open');
      document.body.style.overflow = '';
    }

    // Bookmark button clicks
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('.fr-bookmark-btn[data-doi]');
      if (btn) {
        e.preventDefault();
        toggleSave(btn.getAttribute('data-doi'));
      }
    });

    // Pill click → open panel
    if (pill) pill.addEventListener('click', openPanel);
    if (pill) pill.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openPanel(); }
    });

    // Close panel
    if (panelClose) panelClose.addEventListener('click', closePanel);
    if (backdrop) backdrop.addEventListener('click', closePanel);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel && panel.classList.contains('open')) closePanel();
    });

    // Tooltip dismiss
    if (tooltipDismiss) tooltipDismiss.addEventListener('click', function () {
      if (tooltip) tooltip.classList.remove('visible');
    });

    // Panel interactions: toggle, copy, show-more, remove
    if (panelBody) panelBody.addEventListener('click', function (e) {
      // Toggle expand/collapse details
      var toggleBtn = e.target.closest('.rl-panel-item-toggle');
      if (toggleBtn) {
        var item = toggleBtn.closest('.rl-panel-item');
        if (item) {
          item.classList.toggle('expanded');
          toggleBtn.setAttribute('aria-expanded',
            item.classList.contains('expanded') ? 'true' : 'false');
          // Hide "Show more" if abstract isn't actually clamped (defer to next frame)
          requestAnimationFrame(function () {
            var absEl = item.querySelector('.rl-detail-abstract');
            if (absEl && absEl.scrollHeight <= absEl.clientHeight) {
              var smBtn = item.querySelector('.rl-detail-show-more');
              if (smBtn) smBtn.style.display = 'none';
            }
          });
        }
        return;
      }
      // Copy APA reference
      var copyBtn = e.target.closest('.rl-detail-copy[data-copy-apa]');
      if (copyBtn) {
        var d = copyBtn.getAttribute('data-copy-apa');
        var res = resourceIdx[d];
        if (res && res.apa) {
          copyWithFeedback(copyBtn, plainText(res.apa));
        }
        return;
      }
      // Show more / show less abstract
      var showMore = e.target.closest('.rl-detail-show-more');
      if (showMore) {
        var wrap = showMore.closest('.rl-detail-abstract-wrap');
        if (wrap) {
          var isExpanded = wrap.classList.toggle('abstract-expanded');
          showMore.textContent = isExpanded ? 'Show less' : 'Show more';
        }
        return;
      }
      // Remove item
      var removeBtn = e.target.closest('.rl-panel-item-remove[data-doi]');
      if (removeBtn) {
        var doi = removeBtn.getAttribute('data-doi');
        var list = getList();
        var idx = list.indexOf(doi);
        if (idx !== -1) list.splice(idx, 1);
        setList(list);
        updateUI();
        renderPanel();
      }
    });

    // Export BibTeX
    if (exportBtn) exportBtn.addEventListener('click', function () {
      loadPubCards().then(function () {
        var list = getList();
        var bibtex = list.map(function (doi) {
          var r = resourceIdx[doi];
          return r && r.bibtex ? r.bibtex : '% No BibTeX available for DOI: ' + doi;
        }).join('\n\n');
        var blob = new Blob([bibtex], { type: 'text/plain;charset=utf-8' });
        var url = URL.createObjectURL(blob);
        var a = document.createElement('a');
        a.href = url;
        a.download = 'forrt-reading-list.bib';
        a.click();
        URL.revokeObjectURL(url);
      });
    });

    // Download PDF
    var pdfBtn = document.getElementById('fr-rl-pdf');
    if (pdfBtn) pdfBtn.addEventListener('click', function () {
      var list = getList();
      if (list.length === 0) return;

      var origHTML = pdfBtn.innerHTML;
      pdfBtn.disabled = true;
      pdfBtn.innerHTML = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" class="rl-spin"><circle cx="8" cy="8" r="6"/></svg> Generating\u2026';

      function generatePDF() {
        var jspdf = window.jspdf;
        var doc = new jspdf.jsPDF({ unit: 'mm', format: 'a4' });
        var pageW = doc.internal.pageSize.getWidth();
        var pageH = doc.internal.pageSize.getHeight();
        var margin = 20;
        var contentW = pageW - 2 * margin;
        var y = margin;

        function checkPage(needed) {
          if (y + needed > pageH - margin) {
            doc.addPage();
            y = margin;
          }
        }

        // Title
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(18);
        doc.setTextColor(0, 64, 85);
        doc.text('FORRT Reading List', margin, y);
        y += 8;
        doc.setDrawColor(0, 64, 85);
        doc.setLineWidth(0.5);
        doc.line(margin, y, pageW - margin, y);
        y += 5;

        // Subtitle
        doc.setFont('helvetica', 'normal');
        doc.setFontSize(8);
        doc.setTextColor(136, 136, 136);
        doc.text('Generated on ' + new Date().toLocaleDateString() + ' \u2014 ' + list.length + ' resource' + (list.length !== 1 ? 's' : ''), margin, y);
        y += 8;

        list.forEach(function (doi, i) {
          var r = resourceIdx[doi] || {};

          // Estimate space needed for this entry (at least title + ref)
          checkPage(25);

          // Title
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(11);
          doc.setTextColor(34, 34, 34);
          var titleLines = doc.splitTextToSize(r.title ? plainText(r.title) : doi, contentW);
          doc.text(titleLines, margin, y);
          y += titleLines.length * 5 + 2;

          // APA reference
          if (r.apa) {
            checkPage(10);
            doc.setFont('times', 'normal');
            doc.setFontSize(9);
            doc.setTextColor(68, 68, 68);
            var apaLines = doc.splitTextToSize(plainText(r.apa), contentW - 10);
            // Hanging indent: first line at margin, rest indented
            apaLines.forEach(function (line, li) {
              checkPage(4);
              doc.text(line, li === 0 ? margin : margin + 10, y);
              y += 4;
            });
            y += 1;
          }

          // Abstract
          if (r.abstract) {
            checkPage(10);
            doc.setFont('helvetica', 'bold');
            doc.setFontSize(8);
            doc.setTextColor(0, 64, 85);
            doc.text('Abstract', margin, y);
            y += 4;
            doc.setFont('times', 'normal');
            doc.setFontSize(8.5);
            doc.setTextColor(85, 85, 85);
            var absLines = doc.splitTextToSize(r.abstract, contentW);
            absLines.forEach(function (line) {
              checkPage(3.5);
              doc.text(line, margin, y);
              y += 3.5;
            });
            y += 1;
          }

          // DOI + metadata line
          checkPage(5);
          doc.setFont('helvetica', 'normal');
          doc.setFontSize(7.5);
          var metaParts = ['https://doi.org/' + doi];
          if (r.oa_url) metaParts.push('Open Access');
          if (r.focus) metaParts.push(r.focus);
          if (r.resource_type) metaParts.push(r.resource_type);
          doc.setTextColor(0, 96, 128);
          doc.text(metaParts.join('  \u2022  '), margin, y);
          y += 5;

          // Separator
          if (i < list.length - 1) {
            checkPage(5);
            doc.setDrawColor(221, 221, 221);
            doc.setLineWidth(0.2);
            doc.line(margin, y, pageW - margin, y);
            y += 5;
          }
        });

        doc.save('forrt-reading-list.pdf');
        pdfBtn.disabled = false;
        pdfBtn.innerHTML = origHTML;
      }

      // Load jsPDF if not already loaded, once the publication cards are in
      loadPubCards().then(function () {
        if (window.jspdf) {
          generatePDF();
        } else {
          var script = document.createElement('script');
          script.src = '/vendor/assets/jspdf/2.5.1/jspdf.umd.min.js';
          script.onload = generatePDF;
          script.onerror = function () {
            pdfBtn.disabled = false;
            pdfBtn.innerHTML = origHTML;
            alert('Could not load PDF library. Please check your internet connection.');
          };
          document.head.appendChild(script);
        }
      });
    });

    // Initial state
    updateUI();
  }

  /* ================================================================
     VOTING
     ================================================================ */
  function initVoting() {
    var LS_KEY = 'forrt-votes';

    function getVotes() {
      try { return JSON.parse(localStorage.getItem(LS_KEY)) || {}; }
      catch (e) { return {}; }
    }
    function setVotes(obj) {
      localStorage.setItem(LS_KEY, JSON.stringify(obj));
    }

    function updateVoteUI() {
      var votes = getVotes();
      document.querySelectorAll('.fc-vote-btn[data-doi]').forEach(function (btn) {
        var doi = btn.getAttribute('data-doi');
        var voted = !!votes[doi];
        btn.classList.toggle('voted', voted);
        var countEl = btn.querySelector('.fc-vote-count');
        if (countEl && voted) {
          var base = parseInt(countEl.textContent, 10) || 0;
          // Only increment if we haven't already accounted for it
          if (!btn.dataset.voteApplied) {
            countEl.textContent = base + 1;
            btn.dataset.voteApplied = '1';
          }
        }
      });
    }

    // Submit vote to Google Form via hidden iframe to avoid CORS issues
    function submitVoteToForm(doi) {
      var url = 'https://doi.org/' + encodeURIComponent(doi);
      var formURL = 'https://docs.google.com/forms/d/e/1FAIpQLScYBxxTCWRPTbLqzYo6r_gC19BFKvFhlv2ErKVipgQouDKtvg/formResponse?entry.1898150489=' + encodeURIComponent(url);
      var iframe = document.createElement('iframe');
      iframe.style.display = 'none';
      iframe.name = 'forrt-vote-frame-' + Date.now();
      document.body.appendChild(iframe);
      iframe.src = formURL;
      // Clean up after submission
      setTimeout(function () { iframe.remove(); }, 5000);
    }

    document.addEventListener('click', function (e) {
      var btn = e.target.closest('.fc-vote-btn[data-doi]');
      if (!btn || btn.classList.contains('voted')) return;
      e.preventDefault();
      var doi = btn.getAttribute('data-doi');
      var votes = getVotes();
      votes[doi] = true;
      setVotes(votes);
      updateVoteUI();
      submitVoteToForm(doi);
    });

    updateVoteUI();
  }

  /* ================================================================
     TESTIMONIAL CAROUSEL
     ================================================================ */
  function initCarousels() {
    document.querySelectorAll('.fr-carousel[data-carousel]').forEach(function (carousel) {
      var id = carousel.getAttribute('data-carousel');
      var track = carousel.querySelector('.fr-carousel-track');
      var slides = carousel.querySelectorAll('.fr-carousel-slide');
      var nav = document.querySelector('.fr-carousel-nav[data-nav="' + id + '"]');
      if (!track || slides.length < 2 || !nav) return;

      var current = 0;

      function goTo(idx) {
        if (idx < 0) idx = slides.length - 1;
        if (idx >= slides.length) idx = 0;
        current = idx;
        track.style.transform = 'translateX(-' + (current * 100) + '%)';
        nav.querySelectorAll('.fr-carousel-dot').forEach(function (dot, di) {
          dot.classList.toggle('active', di === current);
        });
      }

      nav.addEventListener('click', function (e) {
        var dot = e.target.closest('.fr-carousel-dot');
        if (dot) {
          goTo(parseInt(dot.getAttribute('data-idx'), 10));
          return;
        }
        var arrow = e.target.closest('.fr-carousel-arrow');
        if (arrow) {
          goTo(current + parseInt(arrow.getAttribute('data-dir'), 10));
        }
      });
    });
  }

  /* Accordion click/keyboard toggling now lives in clusters-page.js (loads on
     both the clusters and disciplines pages); this file only reads/writes
     .acc-* classes as part of its own card filtering below. */

  /* ================================================================
     GLOBAL FILTERING + SEARCH
     Filters cards and updates accordion match counts.
     Disables sections with 0 matches, restores when matches return.
     ================================================================ */
  function initFiltering() {
    var focusGroup = document.getElementById('fr-global-focus-tags');
    var typeGroup = document.getElementById('fr-global-type-tags');
    var specCheckbox = document.getElementById('fr-global-specificity-checkbox');
    var searchInput = document.getElementById('clusters-inline-search-input');
    var clearBtn = document.getElementById('fr-global-clear');
    var more = document.getElementById('fr-filter-more');
    var activeLabel = document.getElementById('fr-filter-active');
    var statusEl = document.getElementById('fr-filter-status');
    var resultClear = document.getElementById('fr-filter-result-clear');
    var resultGo = document.getElementById('fr-filter-result-go');
    var onHub = !!document.querySelector('.clusters-overview');

    /* The Filters disclosure is open from 761 px, where its summary is hidden, and closed on a phone. */
    if (more && window.matchMedia) {
      var wide = window.matchMedia('(min-width: 761px)');
      var syncMore = function () { more.open = wide.matches; };
      if (wide.addEventListener) wide.addEventListener('change', syncMore);
      else if (wide.addListener) wide.addListener(syncMore);
    }
    /* Lesson-plan checkbox: sets .lp-filter-on on the layout; CSS then hides clusters,
       sub-clusters and sidebar entries without [data-lp]. It filters sections, not cards. */
    var lpCheckbox = document.getElementById('lp-filter-checkbox');

    // --- Pre-cache card data so filtering never queries the DOM for text ---
    var sectionCache = [];
    document.querySelectorAll('.acc-section').forEach(function (section) {
      var header = section.querySelector('.acc-header');
      var body = section.querySelector('.acc-body');

      /* Own text (heading + description) - a query matching only this, not any
         card, still means the section is relevant and shouldn't disable/collapse. */
      var labelEl = header ? header.querySelector('.acc-label') : null;
      var descEl = section.querySelector('.sc-description');
      var ownText = ((labelEl ? labelEl.textContent : '') + ' ' + (descEl ? descEl.textContent : '')).toLowerCase();

      var container = section.querySelector('.fr-cards-list');
      var cards = [];
      if (container) {
        container.querySelectorAll('.fc-card, .fr-card').forEach(function (card) {
          var title = ((card.querySelector('.fc-title') || card.querySelector('.fr-title') || {}).textContent || '').replace(/ \(opens in a new tab\)\s*$/, '');
          var summary = (card.querySelector('.fc-summary') || card.querySelector('.fr-summary') || {}).textContent || '';
          cards.push({
            el: card,
            focus: card.getAttribute('data-focus'),
            type: card.getAttribute('data-type'),
            spec: card.getAttribute('data-specificity'),
            text: (title + ' ' + summary).toLowerCase()
          });
        });
      }

      if (!container && !ownText.trim()) return;

      var countWrap = section.querySelector('.acc-count');
      sectionCache.push({
        el: section,
        countEl: section.querySelector('.acc-count-match'),
        countWrap: countWrap,
        totalCount: (countWrap && parseInt(countWrap.getAttribute('data-total'), 10)) || cards.length,
        narrowCount: cards.filter(function (cd) { return cd.spec === 'narrow'; }).length,
        header: header,
        body: body,
        chevron: header ? header.querySelector('.acc-chevron') : null,
        ownText: ownText,
        hasLp: section.hasAttribute('data-lp'),
        cards: cards
      });
    });

    // Tag filter buttons
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('.fr-tag-btn');
      if (!btn) return;
      var group = btn.closest('.fr-filter-tags');
      if (!group) return;
      e.preventDefault();
      group.querySelectorAll('.fr-tag-btn').forEach(function (b) {
        b.classList.remove('active');
        b.setAttribute('aria-pressed', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      applyGlobalFilters();
    });

    if (specCheckbox) specCheckbox.addEventListener('change', applyGlobalFilters);

    if (lpCheckbox) lpCheckbox.addEventListener('change', applyGlobalFilters);

    if (clearBtn) {
      clearBtn.addEventListener('click', function () {
        if (searchInput) searchInput.value = '';
        resetGroupToAll(focusGroup);
        resetGroupToAll(typeGroup);
        if (specCheckbox) specCheckbox.checked = false;
        if (lpCheckbox) lpCheckbox.checked = false;
        applyGlobalFilters();
        if (searchInput) searchInput.focus();
      });
    }
    if (resultClear && clearBtn) resultClear.addEventListener('click', function () { clearBtn.click(); });

    function resetGroupToAll(group) {
      if (!group) return;
      group.querySelectorAll('.fr-tag-btn').forEach(function (b) {
        var all = b.getAttribute('data-value') === 'all';
        b.classList.toggle('active', all);
        b.setAttribute('aria-pressed', String(all));
      });
    }

    if (searchInput) {
      var debounce;
      searchInput.addEventListener('input', function () {
        clearTimeout(debounce);
        debounce = setTimeout(applyGlobalFilters, 150);
      });
    }

    /* Filters live in the query string so a filtered view can be shared:
       ?search=<text>&focus=<tag>&type=<tag>&specialist=1&materials=1. Only the clusters
       filter bar syncs; the disciplines page reuses the search input ID.
       Not ?q=, which opens the theme's site-wide search overlay. */
    var syncUrl = !!document.getElementById('clusters-filter-bar') && !!window.history.replaceState;
    var URL_KEYS = ['search', 'focus', 'type', 'specialist', 'materials'];

    function selectTag(group, value) {
      if (!group || !value) return;
      var wanted = value.toLowerCase();
      var match = null;
      group.querySelectorAll('.fr-tag-btn').forEach(function (b) {
        if ((b.getAttribute('data-value') || '').toLowerCase() === wanted) match = b;
      });
      /* Unknown values (e.g. a tag renamed in the sheet) leave the group on "All". */
      if (!match) return;
      group.querySelectorAll('.fr-tag-btn').forEach(function (b) {
        b.classList.toggle('active', b === match);
        b.setAttribute('aria-pressed', String(b === match));
      });
    }

    function restoreFromUrl() {
      var params = new URLSearchParams(window.location.search);
      if (searchInput && params.get('search')) searchInput.value = params.get('search');
      selectTag(focusGroup, params.get('focus'));
      selectTag(typeGroup, params.get('type'));
      if (specCheckbox && params.get('specialist') === '1') specCheckbox.checked = true;
      if (lpCheckbox && params.get('materials') === '1') lpCheckbox.checked = true;
    }

    function writeUrl(state) {
      var params = new URLSearchParams(window.location.search);
      URL_KEYS.forEach(function (k) { params.delete(k); });
      if (state.query) params.set('search', state.query);
      if (state.focus !== 'all') params.set('focus', state.focus);
      if (state.type !== 'all') params.set('type', state.type);
      if (state.showNarrow) params.set('specialist', '1');
      if (state.lpOnly) params.set('materials', '1');
      var search = params.toString();
      var url = window.location.pathname + (search ? '?' + search : '') + window.location.hash;
      try { window.history.replaceState(window.history.state, '', url); } catch (err) {}
    }

    if (syncUrl) restoreFromUrl();

    /* Start in the state the controls show: specialist resources stay hidden
       until their checkbox is ticked. Only pages with the checkbox can reveal them. */
    if (specCheckbox) applyGlobalFilters();

    function applyGlobalFilters() {
      var activeFocus = 'all';
      if (focusGroup) {
        var btn = focusGroup.querySelector('.fr-tag-btn.active');
        if (btn) activeFocus = btn.getAttribute('data-value');
      }
      var activeType = 'all';
      if (typeGroup) {
        var btn2 = typeGroup.querySelector('.fr-tag-btn.active');
        if (btn2) activeType = btn2.getAttribute('data-value');
      }
      var showNarrow = specCheckbox ? specCheckbox.checked : false;
      var query = searchInput ? searchInput.value.toLowerCase().trim() : '';
      var tokens = query ? query.split(/\s+/) : [];
      var lpOnly = lpCheckbox ? lpCheckbox.checked : false;
      document.querySelectorAll('.clusters-layout').forEach(function (el) {
        el.classList.toggle('lp-filter-on', lpOnly);
      });
      /* Counting the teaching-materials toggle as a filter auto-expands the remaining sub-clusters,
         so their teaching-materials strips are visible straight away. */
      var isFiltered = activeFocus !== 'all' || activeType !== 'all' || tokens.length > 0 || lpOnly;
      /* Showing specialist resources adds cards rather than filtering, but Clear filters undoes it too. */
      if (clearBtn) clearBtn.hidden = !(isFiltered || showNarrow);
      /* The Filters summary counts the choices that differ from the start: a focus, a type, specialist shown,
         teaching materials only. */
      var active = (activeFocus !== 'all' ? 1 : 0) + (activeType !== 'all' ? 1 : 0) + (showNarrow ? 1 : 0) + (lpOnly ? 1 : 0);
      if (activeLabel) activeLabel.textContent = active ? ' (' + active + ' active)' : '';
      if (syncUrl) {
        writeUrl({
          query: searchInput ? searchInput.value.trim() : '',
          focus: activeFocus, type: activeType, showNarrow: showNarrow, lpOnly: lpOnly
        });
      }

      // --- Pass 1: compute visibility from cached data (no DOM reads) ---
      var sectionResults = [];
      for (var s = 0; s < sectionCache.length; s++) {
        var sec = sectionCache[s];
        var matchCount = 0;
        var cardVis = new Array(sec.cards.length);
        for (var c = 0; c < sec.cards.length; c++) {
          var cd = sec.cards[c];
          var show = (activeFocus === 'all' || cd.focus === activeFocus)
            && (activeType === 'all' || cd.type === activeType)
            && (showNarrow || cd.spec !== 'narrow');
          if (show && tokens.length > 0) {
            for (var t = 0; t < tokens.length; t++) {
              if (cd.text.indexOf(tokens[t]) === -1) { show = false; break; }
            }
          }
          cardVis[c] = show;
          if (show) matchCount++;
        }

        /* A query matching only the section's own heading/description (no card)
           still means it's relevant - keep it open rather than disabling it.
           Only applies with no active facet, since facets are card-specific. */
        var ownTextMatches = false;
        if (tokens.length > 0 && activeFocus === 'all' && activeType === 'all' && sec.ownText) {
          ownTextMatches = true;
          for (var t2 = 0; t2 < tokens.length; t2++) {
            if (sec.ownText.indexOf(tokens[t2]) === -1) { ownTextMatches = false; break; }
          }
        }

        /* With the lesson-plan filter on, a sub-cluster with a set stays open even if no card
           matches the other filters: its teaching-materials strip is what the user asked for. */
        if (lpOnly && sec.hasLp) ownTextMatches = true;

        sectionResults.push({ matchCount: matchCount, cardVis: cardVis, ownTextMatches: ownTextMatches });
      }

      /* What is left, said once: a count while a filter or search is set, a message when nothing is. */
      var shownCards = 0, allCards = 0;
      for (var r = 0; r < sectionResults.length; r++) {
        /* The teaching-materials filter hides sub-clusters without a set, so their cards do not count as shown. */
        if (!(lpOnly && !sectionCache[r].hasLp)) shownCards += sectionResults[r].matchCount;
        allCards += sectionCache[r].cards.length;
      }
      /* On a cluster page with no teaching materials, the page's own message (.lp-filter-empty) says so instead. */
      var noLpHere = lpOnly && !sectionCache.some(function (sec) { return sec.hasLp; });
      if (statusEl) {
        var message = '';
        if (noLpHere) message = '';
        else if (isFiltered && shownCards === 0) message = 'No resources match.';
        else if (isFiltered) message = shownCards + ' of ' + allCards + ' resources shown' + (onHub ? ' in the clusters below.' : '.');
        if (statusEl.textContent !== message) statusEl.textContent = message;
        var none = isFiltered && shownCards === 0 && !noLpHere;
        if (resultClear) resultClear.hidden = !none;
        /* One Clear button at a time: the message's while nothing matches, the bar's otherwise. */
        if (clearBtn && none) clearBtn.hidden = true;
        /* On /clusters/ the matches are below the overview, so a link goes to the first cluster with one. */
        if (resultGo) {
          var first = null;
          for (var g = 0; g < sectionResults.length && !first; g++) {
            if (sectionResults[g].matchCount && !(lpOnly && !sectionCache[g].hasLp)) first = sectionCache[g].el.closest('.cluster-section');
          }
          resultGo.hidden = !(onHub && isFiltered && first);
          if (first) resultGo.setAttribute('href', '#' + first.id);
        }
      }

      // --- Pass 2: batch all DOM writes ---
      for (var s = 0; s < sectionCache.length; s++) {
        var sec = sectionCache[s];
        var res = sectionResults[s];

        for (var c = 0; c < sec.cards.length; c++) {
          sec.cards[c].el.style.display = res.cardVis[c] ? '' : 'none';
        }

        if (sec.countWrap) {
          if (isFiltered) {
            sec.countWrap.textContent = res.matchCount + ' of ' + sec.totalCount + ' shown';
            sec.countWrap.style.whiteSpace = '';
            sec.countWrap.title = 'References shown with the current filters, of all in this group';
          } else if (specCheckbox && !showNarrow && sec.narrowCount && res.matchCount + sec.narrowCount === sec.totalCount) {
            /* Only the specialist toggle hides cards here, so say how many it hides. This longer count
               may wrap: on a phone it has its own row, which enlarged text would otherwise overflow. */
            sec.countWrap.textContent = res.matchCount + (res.matchCount === 1 ? ' reference' : ' references') + ' (' + sec.narrowCount + ' specialist hidden)';
            sec.countWrap.style.whiteSpace = 'normal';
            sec.countWrap.title = 'Tick "Show specialist resources" above to include specialist references';
          } else if (res.matchCount < sec.totalCount) {
            sec.countWrap.textContent = res.matchCount + ' of ' + sec.totalCount + (sec.totalCount === 1 ? ' reference' : ' references');
            sec.countWrap.style.whiteSpace = '';
            sec.countWrap.title = 'Tick "Show specialist resources" above to include specialist references';
          } else {
            sec.countWrap.textContent = sec.totalCount + (sec.totalCount === 1 ? ' reference' : ' references');
            sec.countWrap.style.whiteSpace = '';
            sec.countWrap.removeAttribute('title');
          }
        } else if (sec.countEl) {
          sec.countEl.textContent = res.matchCount;
        }

        var header = sec.header;
        var body = sec.body;
        var chevron = sec.chevron;
        if (!header || !body) continue;

        if (res.matchCount === 0 && !res.ownTextMatches) {
          if (!header.dataset.wasOpen) {
            header.dataset.wasOpen = body.classList.contains('acc-collapsed') ? '0' : '1';
          }
          header.classList.add('acc-disabled');
          if (!body.classList.contains('acc-collapsed')) {
            body.style.maxHeight = '0';
            body.style.opacity = '0';
            body.classList.add('acc-collapsed');
            if (chevron) chevron.classList.remove('acc-open');
          }
        } else if (isFiltered) {
          if (!header.dataset.wasOpen) {
            header.dataset.wasOpen = body.classList.contains('acc-collapsed') ? '0' : '1';
          }
          header.classList.remove('acc-disabled');
          body.classList.remove('acc-collapsed');
          body.style.maxHeight = 'none';
          body.style.opacity = '1';
          if (chevron) chevron.classList.add('acc-open');
        } else {
          header.classList.remove('acc-disabled');
          if (header.dataset.wasOpen !== undefined) {
            var shouldBeOpen = header.dataset.wasOpen === '1';
            if (shouldBeOpen && body.classList.contains('acc-collapsed')) {
              body.classList.remove('acc-collapsed');
              body.style.maxHeight = 'none';
              body.style.opacity = '1';
              if (chevron) chevron.classList.add('acc-open');
            } else if (!shouldBeOpen && !body.classList.contains('acc-collapsed')) {
              body.style.maxHeight = '0';
              body.style.opacity = '0';
              body.classList.add('acc-collapsed');
              if (chevron) chevron.classList.remove('acc-open');
            }
            delete header.dataset.wasOpen;
          }
          if (!body.classList.contains('acc-collapsed')) {
            body.style.maxHeight = 'none';
          }
        }
      }
    }
  }

  /* ================================================================
     SORT CARDS BY FOCUS ORDER
     ================================================================ */
  function sortCardsByFocus() {
    var focusOrder = window.FORRT_FOCUS_ORDER;
    if (!focusOrder || !focusOrder.length) return;
    var orderMap = {};
    focusOrder.forEach(function (f, i) { orderMap[f] = i; });

    document.querySelectorAll('.fr-cards-list').forEach(function (list) {
      var cards = Array.prototype.slice.call(list.querySelectorAll('.fc-card, .fr-card'));
      if (cards.length < 2) return;
      cards.sort(function (a, b) {
        var fa = orderMap[a.getAttribute('data-focus')] !== undefined ? orderMap[a.getAttribute('data-focus')] : 999;
        var fb = orderMap[b.getAttribute('data-focus')] !== undefined ? orderMap[b.getAttribute('data-focus')] : 999;
        return fa - fb;
      });
      cards.forEach(function (card) { list.appendChild(card); });
    });
  }

  /* ================================================================
     INIT
     ================================================================ */
  onReady(function () {
    var data = window.FORRT_FEATURED;
    var pubCardsUrl = window.FORRT_PUB_CARDS_URL;
    if (!data && !pubCardsUrl) return;
    var resourceIdx = buildResourceIndex(data);
    var loadPubCards = pubCardLoader(resourceIdx, pubCardsUrl);
    // Start the fetch as soon as a visitor points at, touches or tabs to a reference or
    // save control, so the popup is usually ready by the time they click.
    var intents = ['pointerover', 'touchstart', 'focusin'];
    function onIntent(e) {
      if (!e.target.closest || !e.target.closest('.fr-ref-trigger, .fr-bookmark-btn, #fr-rl-pill')) return;
      loadPubCards();
      intents.forEach(function (type) { document.removeEventListener(type, onIntent, true); });
    }
    intents.forEach(function (type) {
      document.addEventListener(type, onIntent, { capture: true, passive: true });
    });

    initReferencePopup(resourceIdx, loadPubCards);
    initReadingList(resourceIdx, loadPubCards);
    initVoting();
    initCarousels();
    sortCardsByFocus();
    initFiltering();
  });
})();
