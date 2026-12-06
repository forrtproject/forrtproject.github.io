#!/usr/bin/env python3
"""Unit tests for deterministic role and project filter lists in scripts/forrt_contribs/tenzing.py."""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TENZING_DIR = Path(__file__).resolve().parents[1] / "forrt_contribs"
sys.path.insert(0, str(TENZING_DIR))

import tenzing  # noqa: E402


class DeterministicFilterLists(unittest.TestCase):
    def test_role_labels_prefer_canonical_sentence_case_regardless_of_input_order(self):
        first = tenzing.build_roles_list(["Project Manager", "Project manager", "Supervision"])
        second = tenzing.build_roles_list(["Project manager", "Project Manager", "Supervision"])
        self.assertEqual(first, second)
        self.assertEqual(
            first,
            [
                {"value": "project-manager", "label": "Project manager"},
                {"value": "supervision", "label": "Supervision"},
            ],
        )

    def test_role_labels_sorted_case_insensitively_and_ignore_blanks(self):
        roles = tenzing.build_roles_list(
            [None, "", "  ", "Project Coordinator", "Project administration", "Project Manager", "Project manager"]
        )
        self.assertEqual(
            [r["label"] for r in roles],
            ["Project administration", "Project Coordinator", "Project manager"],
        )

    def test_role_labels_identical_across_python_hash_seeds(self):
        probe = (
            "import json, sys; "
            f"sys.path.insert(0, {str(TENZING_DIR)!r}); "
            "import tenzing; "
            "roles = tenzing.build_roles_list(['Project Manager', 'Project manager', 'Writing - original draft', "
            "'Writing - review & editing', 'Project Coordinator', 'Project administration']); "
            "print(json.dumps(roles))"
        )
        outputs = []
        for seed in ("1", "42", "999", "20261124"):
            env = {**os.environ, "PYTHONHASHSEED": seed}
            out = subprocess.check_output([sys.executable, "-c", probe], env=env, text=True).strip()
            outputs.append(out)
        self.assertEqual(len(set(outputs)), 1, f"Role list varied across PYTHONHASHSEED: {outputs}")

    def test_projects_list_deduplicates_whitespace_and_case_variants(self):
        projects = tenzing.build_projects_list(
            ["Team Ideas ", "Team Ideas", "German teaching network grant", "German Teaching Network Grant", ""]
        )
        self.assertEqual(
            projects,
            [
                {"value": "german-teaching-network-grant", "label": "German Teaching Network Grant"},
                {"value": "team-ideas", "label": "Team Ideas"},
            ],
        )

    def test_safe_project_url_rejects_unsafe_schemes(self):
        self.assertEqual(tenzing.safe_project_url("https://forrt.org/glossary/"), "https://forrt.org/glossary/")
        self.assertEqual(tenzing.safe_project_url(" http://example.org/p "), "http://example.org/p")
        self.assertEqual(tenzing.safe_project_url("/glossary/"), "/glossary/")
        self.assertEqual(tenzing.safe_project_url("javascript:alert(1)"), "")
        self.assertEqual(tenzing.safe_project_url("JAVASCRIPT:alert(1)"), "")
        self.assertEqual(tenzing.safe_project_url("data:text/html,<script>"), "")
        self.assertEqual(tenzing.safe_project_url("//evil.example/x"), "")
        self.assertEqual(tenzing.safe_project_url("https://[abc"), "")
        self.assertEqual(tenzing.safe_project_url(None), "")

    def test_partition_contributions_counts_distinct_projects(self):
        # 5 records across only 4 distinct projects stay uncollapsed.
        items_4 = [f"<li>{i}</li>" for i in range(5)]
        projs_4 = ["a", "a", "b", "c", "d"]
        shown, rest, extra = tenzing.partition_contributions(items_4, projs_4)
        self.assertEqual(shown, items_4)
        self.assertEqual(rest, [])
        self.assertEqual(extra, 0)

        # 6 records across 5 distinct projects keep all records for the first 4 distinct projects together.
        items_5 = [f"<li>{i}</li>" for i in range(6)]
        projs_5 = ["a", "b", "a", "c", "d", "e"]
        shown, rest, extra = tenzing.partition_contributions(items_5, projs_5)
        self.assertEqual(shown, ["<li>0</li>", "<li>1</li>", "<li>2</li>", "<li>3</li>", "<li>4</li>"])
        self.assertEqual(rest, ["<li>5</li>"])
        self.assertEqual(extra, 1)

    def test_template_omits_legacy_hash_stripper(self):
        template = (TENZING_DIR / "tenzing_template.md").read_text(encoding="utf-8")
        self.assertNotIn("history.replaceState(null, null, ' ')", template)


JS_HARNESS = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const { scriptPath, scenarios } = JSON.parse(fs.readFileSync(0, 'utf8'));
const scriptCode = fs.readFileSync(scriptPath, 'utf8');

function makeText(text) {
  return {
    nodeType: 3,
    textContent: String(text),
    parentNode: null,
    parentElement: null,
    replaceWith(node) {
      if (!this.parentNode) return;
      const p = this.parentNode;
      const idx = p.childNodes.indexOf(this);
      if (idx >= 0) { node.parentNode = p; node.parentElement = p; p.childNodes.splice(idx, 1, node); }
    }
  };
}

function makeNode(tag, attrs = {}) {
  const listeners = new Map();
  const classes = new Set((attrs.class || '').split(/\s+/).filter(Boolean));
  const attrMap = new Map(Object.entries(attrs).filter(([k]) => k !== 'class'));
  const el = {
    nodeType: 1,
    tagName: tag.toUpperCase(),
    id: attrs.id || '',
    value: attrs.value || '',
    type: attrs.type || '',
    hidden: Boolean(attrs.hidden),
    open: Boolean(attrs.open),
    checked: Boolean(attrs.checked),
    tabIndex: 0,
    title: '',
    style: {},
    dataset: {},
    parentNode: null,
    parentElement: null,
    childNodes: [],
    get children() { return this.childNodes.filter(n => n.nodeType === 1); },
    get className() { return [...classes].join(' '); },
    set className(v) { classes.clear(); String(v || '').split(/\s+/).filter(Boolean).forEach(c => classes.add(c)); },
    classList: {
      add: (...cs) => cs.forEach(c => classes.add(c)),
      remove: (...cs) => cs.forEach(c => classes.delete(c)),
      contains: c => classes.has(c),
      toggle: (c, force) => {
        const next = force === undefined ? !classes.has(c) : Boolean(force);
        if (next) classes.add(c); else classes.delete(c);
        return next;
      }
    },
    get textContent() {
      return this.childNodes.map(n => n.nodeType === 3 ? n.textContent : n.textContent).join('');
    },
    set textContent(v) {
      if (v === '' || v == null) { this.childNodes = []; return; }
      const t = makeText(v); t.parentNode = el; t.parentElement = el;
      this.childNodes = [t];
    },
    get innerHTML() { return this._html || this.textContent; },
    set innerHTML(v) { this._html = String(v); this.childNodes = []; },
    getAttribute(k) {
      if (k === 'id') return this.id || null;
      if (k === 'class') return this.className || null;
      return attrMap.has(k) ? attrMap.get(k) : null;
    },
    setAttribute(k, v) {
      if (k === 'id') this.id = String(v);
      else if (k === 'class') this.className = String(v);
      else attrMap.set(k, String(v));
    },
    removeAttribute(k) { attrMap.delete(k); },
    append(...nodes) {
      for (const n of nodes) {
        const node = typeof n === 'string' ? makeText(n) : n;
        if (node.nodeType === 11) { this.append(...node.childNodes); continue; }
        node.parentNode = this; node.parentElement = this;
        this.childNodes.push(node);
      }
    },
    prepend(...nodes) {
      for (const n of [...nodes].reverse()) {
        const node = typeof n === 'string' ? makeText(n) : n;
        node.parentNode = this; node.parentElement = this;
        this.childNodes.unshift(node);
      }
    },
    insertBefore(node, ref) {
      node.parentNode = this; node.parentElement = this;
      const idx = this.childNodes.indexOf(ref);
      if (idx >= 0) this.childNodes.splice(idx, 0, node); else this.childNodes.push(node);
    },
    after(...nodes) {
      if (!this.parentNode) return;
      const p = this.parentNode;
      let idx = p.childNodes.indexOf(this) + 1;
      for (const n of nodes) {
        const node = typeof n === 'string' ? makeText(n) : n;
        node.parentNode = p; node.parentElement = p;
        p.childNodes.splice(idx++, 0, node);
      }
    },
    replaceWith(node) {
      if (!this.parentNode) return;
      const p = this.parentNode;
      const idx = p.childNodes.indexOf(this);
      if (idx >= 0) { node.parentNode = p; node.parentElement = p; p.childNodes.splice(idx, 1, node); }
    },
    replaceChild(newN, oldN) { oldN.replaceWith(newN); },
    remove() {
      if (!this.parentNode) return;
      const idx = this.parentNode.childNodes.indexOf(this);
      if (idx >= 0) this.parentNode.childNodes.splice(idx, 1);
      this.parentNode = null; this.parentElement = null;
    },
    contains(target) {
      for (let cur = target; cur; cur = cur.parentNode) if (cur === this) return true;
      return false;
    },
    closest(sel) {
      for (let cur = this; cur; cur = cur.parentNode) if (matches(cur, sel)) return cur;
      return null;
    },
    querySelectorAll(sel) {
      const out = [];
      const directOnly = sel.startsWith(':scope > ');
      const realSel = directOnly ? sel.slice(9) : sel;
      const walk = (node, depth) => {
        for (const c of node.children) {
          if (matches(c, realSel)) out.push(c);
          if (!directOnly) walk(c, depth + 1);
        }
      };
      walk(this, 0);
      return out;
    },
    querySelector(sel) { return this.querySelectorAll(sel)[0] || null; },
    addEventListener(type, fn) {
      if (!listeners.has(type)) listeners.set(type, []);
      listeners.get(type).push(fn);
    },
    dispatch(type, event = {}) {
      event.target = event.target || this;
      event.preventDefault = event.preventDefault || (() => {});
      for (const fn of listeners.get(type) || []) fn(event);
    },
    focus() {},
    scrollIntoView() {}
  };
  return el;
}

function matches(el, sel) {
  if (!el || el.nodeType !== 1) return false;
  return sel.split(',').some(part => {
    part = part.trim();
    if (part.includes(' ')) {
      const [anc, desc] = part.split(/\s+/);
      if (!matches(el, desc)) return false;
      for (let p = el.parentNode; p; p = p.parentNode) if (matches(p, anc)) return true;
      return false;
    }
    const attrM = part.match(/^([a-z0-9]*)?\[([^=\]*^]+)(\*|\^)?="([^"]+)"\]$/i);
    if (attrM) {
      const [, tag, attr, op, val] = attrM;
      if (tag && el.tagName.toLowerCase() !== tag.toLowerCase()) return false;
      const got = el.getAttribute(attr) || '';
      if (op === '*') return got.includes(val);
      if (op === '^') return got.startsWith(val);
      return got === val;
    }
    if (part.startsWith('.')) return el.classList.contains(part.slice(1));
    if (part.startsWith('#')) return el.id === part.slice(1);
    return el.tagName.toLowerCase() === part.toLowerCase();
  });
}

function runScenario(urlStr, action) {
  const root = makeNode('div');
  const filterMenu = makeNode('div', { id: 'filter-menu' });
  const grid = makeNode('div', { class: 'filter-grid' });
  const nameField = makeNode('div', { class: 'filter-field filter-name', hidden: true });
  const nameInput = makeNode('input', { id: 'name-search', type: 'search' });
  nameField.append(nameInput);
  const activeFilters = makeNode('div', { id: 'active-contributor-filters', hidden: true });
  const countEl = makeNode('p', { id: 'contributor-count', hidden: true });
  grid.append(nameField);
  filterMenu.append(grid, activeFilters, countEl);

  const board = makeNode('section', { class: 'project-board' });
  const tiles = makeNode('ul', { class: 'project-tiles' });
  board.append(tiles);

  const az = makeNode('nav', { class: 'contributor-az' });
  const list = makeNode('div', { id: 'contributor-list' });

  const secA = makeNode('section', { class: 'contributor-letter', id: 'contributors-a' });
  const ulA = makeNode('ul', { class: 'contributor-rows' });
  const rowNoOrcid = makeNode('li', { class: 'contributor-group' });
  const hNoOrcid = makeNode('h3', { class: 'contributor-name' });
  hNoOrcid.append('Luz Acera');
  const cList1 = makeNode('ul', { class: 'contributions-list' });
  const c1 = makeNode('li', { class: 'contribution', 'data-projects': 'summaries', 'data-roles': 'project-manager' });
  c1.append('Summaries');
  cList1.append(c1);
  rowNoOrcid.append(hNoOrcid, cList1);

  const rowPrefix = makeNode('li', { class: 'contributor-group' });
  const hPrefix = makeNode('h3', { class: 'contributor-name' });
  hPrefix.append('Stephanie L. Chan');
  const cListP = makeNode('ul', { class: 'contributions-list' });
  const cP = makeNode('li', { class: 'contribution', 'data-projects': 'summaries', 'data-roles': 'writing' });
  cP.append('Summaries');
  cListP.append(cP);
  rowPrefix.append(hPrefix, cListP);

  const rowSuper = makeNode('li', { class: 'contributor-group' });
  const hSuper = makeNode('h3', { class: 'contributor-name' });
  hSuper.append('Stephanie L. Chang');
  const cListS = makeNode('ul', { class: 'contributions-list' });
  const cS = makeNode('li', { class: 'contribution', 'data-projects': 'glossary', 'data-roles': 'writing' });
  cS.append('Glossary');
  cListS.append(cS);
  rowSuper.append(hSuper, cListS);

  ulA.append(rowNoOrcid, rowPrefix, rowSuper);
  secA.append(ulA);

  const secW = makeNode('section', { class: 'contributor-letter', id: 'contributors-w' });
  const ulW = makeNode('ul', { class: 'contributor-rows' });
  const rowOrcid = makeNode('li', { class: 'contributor-group', id: '0000-0002-6446-1901' });
  const hOrcid = makeNode('h3', { class: 'contributor-name' });
  const aOrcid = makeNode('a', { href: 'https://orcid.org/0000-0002-6446-1901' });
  aOrcid.append('Lukas Wallrich');
  hOrcid.append(aOrcid);
  const cList2 = makeNode('ul', { class: 'contributions-list' });
  const c2 = makeNode('li', { class: 'contribution', 'data-projects': 'flora', 'data-roles': 'conceptualization' });
  c2.append('FLoRA');
  cList2.append(c2);
  const more = makeNode('details', { class: 'contributions-more' });
  const moreSum = makeNode('summary');
  moreSum.append('+1 more project');
  const moreList = makeNode('ul', { class: 'contributions-list' });
  const c3 = makeNode('li', { class: 'contribution', 'data-projects': 'glossary', 'data-roles': 'writing' });
  c3.append('Glossary');
  moreList.append(c3);
  more.append(moreSum, moreList);
  rowOrcid.append(hOrcid, cList2, more);
  ulW.append(rowOrcid);
  secW.append(ulW);

  list.append(secA, secW);
  root.append(filterMenu, board, az, list);

  let currentUrl = new URL(urlStr, 'https://forrt.org');
  const docListeners = new Map();
  const winListeners = new Map();
  const copied = [];

  const location = {
    get origin() { return currentUrl.origin; },
    get pathname() { return currentUrl.pathname; },
    get search() { return currentUrl.search; },
    get hash() { return currentUrl.hash; }
  };
  const timers = [];
  const history = {
    pushState(_s, _t, url) {
      currentUrl = url === ' ' ? new URL(currentUrl.pathname + currentUrl.search, currentUrl.origin) : new URL(url, currentUrl.origin);
    },
    replaceState(_s, _t, url) {
      currentUrl = url === ' ' ? new URL(currentUrl.pathname + currentUrl.search, currentUrl.origin) : new URL(url, currentUrl.origin);
    }
  };
  const document = {
    documentElement: { style: { setProperty() {} } },
    activeElement: null,
    getElementById: id => root.querySelector('#' + id),
    querySelector: sel => root.querySelector(sel),
    querySelectorAll: sel => root.querySelectorAll(sel),
    createElement: tag => makeNode(tag),
    createDocumentFragment: () => ({ nodeType: 11, childNodes: [], append(...ns) { this.childNodes.push(...ns); } }),
    addEventListener(type, fn) {
      if (!docListeners.has(type)) docListeners.set(type, []);
      docListeners.get(type).push(fn);
    }
  };
  const windowObj = {
    location,
    history,
    document,
    filterData: {
      projects: [{ value: 'flora', label: 'FLoRA' }, { value: 'glossary', label: 'Glossary' }, { value: 'summaries', label: 'Summaries' }],
      roles: [{ value: 'conceptualization', label: 'Conceptualization' }, { value: 'project-manager', label: 'Project manager' }, { value: 'writing', label: 'Writing' }]
    },
    forrtCopy(_btn, text, opts) { copied.push({ text, said: opts && opts.said }); },
    matchMedia: () => ({ matches: false }),
    addEventListener(type, fn) {
      if (!winListeners.has(type)) winListeners.set(type, []);
      winListeners.get(type).push(fn);
    }
  };

  vm.runInNewContext(scriptCode, {
    window: windowObj,
    document,
    history,
    URLSearchParams,
    Node: { ELEMENT_NODE: 1, TEXT_NODE: 3 },
    setTimeout: (fn, ms) => { timers.push({ fn, ms: ms || 0 }); return timers.length; },
    clearTimeout: () => {}
  });
  for (const fn of docListeners.get('DOMContentLoaded') || []) fn();

  if (action === 'copy-both') {
    rowOrcid.querySelector('.contributor-copy-link').dispatch('click');
    rowNoOrcid.querySelector('.contributor-copy-link').dispatch('click');
  } else if (action === 'type-name') {
    nameInput.value = 'Luz';
    nameInput.dispatch('input');
  } else if (action === 'clear') {
    const clearBtn = root.querySelector('.contributor-result-clear');
    if (clearBtn) clearBtn.dispatch('click');
  } else if (action === 'legacy-strip') {
    // Simulate legacy tenzing.md inline script stripping hash at 1000 ms, then run the 1150 ms restore timer.
    history.replaceState(null, null, ' ');
    timers.sort((a, b) => a.ms - b.ms).forEach(t => t.fn());
  }

  const resHeading = root.querySelector('#contributor-results h2');
  const shownRows = [
    ['no-orcid', rowNoOrcid],
    ['chan', rowPrefix],
    ['chang', rowSuper],
    [rowOrcid.id, rowOrcid]
  ]
    .filter(([, r]) => r.style.display !== 'none' && !r.classList.contains('is-name-hidden'))
    .map(([id]) => id);
  return {
    url: currentUrl.pathname + currentUrl.search + currentUrl.hash,
    shownRows,
    heading: resHeading ? resHeading.textContent : null,
    boardHidden: board.hidden,
    moreOpen: more.open,
    nameValue: nameInput.value,
    singleClass: list.classList.contains('is-single-contributor'),
    copied
  };
}

const out = scenarios.map(s => runScenario(s.url, s.action));
process.stdout.write(JSON.stringify(out));
"""


@unittest.skipUnless(shutil.which("node"), "Node.js is required to test contributor-filter.js")
class ContributorAuthorSharingTests(unittest.TestCase):
    def run_scenarios(self, scenarios):
        payload = {
            "scriptPath": str(ROOT / "static/js/contributor-filter.js"),
            "scenarios": scenarios,
        }
        proc = subprocess.run(
            ["node", "-e", JS_HARNESS],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            check=True,
        )
        return json.loads(proc.stdout)

    def test_orcid_hash_query_name_and_copy_links(self):
        results = self.run_scenarios([
            {"url": "/contributors/#0000-0002-6446-1901"},
            {"url": "/contributors/?orcid=0000-0002-6446-1901"},
            {"url": "/contributors/?name=Luz+Acera"},
            {"url": "/contributors/?author=Luz+Acera"},
            {"url": "/contributors/#0000-0002-6446-1901", "action": "clear"},
            {"url": "/contributors/#0000-0002-6446-1901", "action": "type-name"},
            {"url": "/contributors/", "action": "copy-both"},
            {"url": "/contributors/#0000-0000-0000-0000"},
            {"url": "/contributors/#contributors-a"},
            {"url": "/contributors/?name=Stephanie+L.+Chan"},
            {"url": "/contributors/?name=Stephanie+L.+Chan&exact=1"},
            {"url": "/contributors/#0000-0002-6446-1901", "action": "legacy-strip"},
        ])

        # 1. #<orcid> filters to that contributor, expands collapsed projects, hides board, keeps hash.
        r_hash = results[0]
        self.assertEqual(r_hash["shownRows"], ["0000-0002-6446-1901"])
        self.assertEqual(r_hash["heading"], "Contributions by Lukas Wallrich")
        self.assertTrue(r_hash["moreOpen"])
        self.assertTrue(r_hash["boardHidden"])
        self.assertTrue(r_hash["singleClass"])
        self.assertEqual(r_hash["url"], "/contributors/#0000-0002-6446-1901")

        # 2. ?orcid= filters identically.
        r_query = results[1]
        self.assertEqual(r_query["shownRows"], ["0000-0002-6446-1901"])
        self.assertEqual(r_query["heading"], "Contributions by Lukas Wallrich")
        self.assertTrue(r_query["moreOpen"])

        # 3 & 4. ?name= and ?author= both filter and populate #name-search.
        for r_name in (results[2], results[3]):
            self.assertEqual(r_name["shownRows"], ["no-orcid"])
            self.assertEqual(r_name["heading"], "Contributions by Luz Acera")
            self.assertEqual(r_name["nameValue"], "Luz Acera")
            self.assertTrue(r_name["boardHidden"])

        # 5. Clicking "Show all contributors" restores the full list, project board, and clean URL.
        r_clear = results[4]
        self.assertEqual(r_clear["shownRows"], ["no-orcid", "chan", "chang", "0000-0002-6446-1901"])
        self.assertIsNone(r_clear["heading"])
        self.assertFalse(r_clear["boardHidden"])
        self.assertFalse(r_clear["moreOpen"])
        self.assertEqual(r_clear["url"], "/contributors/")

        # 6. Typing in Name clears an active ORCID filter and syncs ?name= into the URL.
        r_type = results[5]
        self.assertEqual(r_type["shownRows"], ["no-orcid"])
        self.assertEqual(r_type["url"], "/contributors/?name=Luz")

        # 7. Per-row copy-link buttons copy #<orcid> when present and ?name=...&exact=1 when absent.
        r_copy = results[6]
        self.assertEqual(
            [c["text"] for c in r_copy["copied"]],
            [
                "https://forrt.org/contributors/#0000-0002-6446-1901",
                "https://forrt.org/contributors/?name=Luz%20Acera&exact=1",
            ],
        )

        # 8. Unknown ORCID shows a clear empty heading rather than silently showing everyone.
        r_unknown = results[7]
        self.assertEqual(r_unknown["shownRows"], [])
        self.assertEqual(r_unknown["heading"], "No contributor found for ORCID 0000-0000-0000-0000")

        # 9. Letter anchor hashes like #contributors-a do not trigger ORCID filtering.
        r_letter = results[8]
        self.assertEqual(r_letter["shownRows"], ["no-orcid", "chan", "chang", "0000-0002-6446-1901"])
        self.assertIsNone(r_letter["heading"])
        self.assertFalse(r_letter["boardHidden"])

        # 10 & 11. Substring ?name= matches both Chan and Chang; exact=1 resolves to Chan only.
        self.assertEqual(results[9]["shownRows"], ["chan", "chang"])
        self.assertEqual(results[10]["shownRows"], ["chan"])
        self.assertEqual(results[10]["heading"], "Contributions by Stephanie L. Chan")

        # 12. Legacy inline script wiping hash at 1000 ms is undone by the 1150 ms restore guard.
        self.assertEqual(results[11]["url"], "/contributors/#0000-0002-6446-1901")


if __name__ == "__main__":
    unittest.main()
