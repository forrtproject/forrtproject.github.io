/**
 * FORRT feedback receiver (single Apps Script web app, multiple sources).
 * Appends one row per feedback event to a sheet in SHEET_ID, picking the
 * sheet/schema from `data.type`:
 *
 *   - JUST-OS chat feedback (no `type`, or `type: "chat"`):
 *     sheet "feedback" — { turn_id, rho_exp, signals:{copy,followup,fast_exit},
 *     comment, query, response, ts }
 *
 *   - Glossary entry feedback/suggestion form (`type: "glossary_feedback"`):
 *     sheet "glossary_feedback" — { term, url, language, feedback_type,
 *     message, email, ts }.
 *
 *   - Adopting Principled Education feedback form (`type: "adopting_feedback"`):
 *     sheet "adopting_feedback" — { tips_used, what_worked, demographics,
 *     demographics_other, additional_comments, url, ts }.
 *
 *   - Website survey (`type: "site_survey"`, /website-survey/):
 *     sheet "site_survey" — { from_page, looking_for, found, found_details, ease, difficulties,
 *     role:[], anything_else, ts, pow_salt, pow_nonce }. Rows without a valid proof of work are dropped (_validProof).
 *
 * Sheets are created automatically (with headers) on first submission.
 */

var SHEET_ID = '1unzrmBhMmvHEohIU_B2V9ObcftIluveQA6ZPe6THZpc';
var SHEET_NAME = 'feedback'; // just-os feedback
var GLOSSARY_SHEET_NAME = 'glossary_feedback'; // glossary feedback
var ADOPTING_SHEET_NAME = 'adopting_feedback'; // adopting feedback
var SURVEY_SHEET_NAME = 'site_survey'; // website survey

function doPost(e) {
  try {
    var data = JSON.parse((e && e.postData && e.postData.contents) || '{}');

    if (data.type === 'glossary_feedback') {
      return _handleGlossaryFeedback(data);
    }
    if (data.type === 'adopting_feedback') {
      return _handleAdoptingFeedback(data);
    }
    if (data.type === 'site_survey') {
      return _handleSiteSurvey(data);
    }
    // No `type` = chat payloads from cached copies of the previous just-os-chat.js.
    if (data.type === 'chat' || !data.type) {
      return _handleChatFeedback(data);
    }
    return _json({ ok: false, error: 'unknown type: ' + data.type });
  } catch (err) {
    // Clients POST with `mode: 'no-cors'` and never read this response, so an
    // error here is otherwise invisible; returning it (rather than throwing)
    // at least leaves a trace in the Apps Script execution log.
    return _json({ ok: false, error: String(err) });
  }
}

function _handleChatFeedback(data) {
  var signals = data.signals || {};
  var sheet = _getOrCreateSheet(SHEET_NAME, [
    'received_at', 'ts', 'turn_id', 'rho_exp', 'copy', 'followup', 'fast_exit', 'comment', 'query', 'response',
  ]);

  sheet.appendRow([
    new Date(),                 // received_at (server time)
    _cell(data.ts),              // ts (client epoch ms)
    _cell(data.turn_id),
    _cell(data.rho_exp),               // +1 | -1 | 0
    signals.copy ? 1 : '',
    signals.followup ? 1 : '',
    signals.fast_exit ? 1 : '',
    _cell(data.comment, 45000),
    _cell(data.query, 45000),
    _cell(data.response, 45000),
  ]);

  return _json({ ok: true });
}

function _handleGlossaryFeedback(data) {
  var sheet = _getOrCreateSheet(GLOSSARY_SHEET_NAME, [
    'received_at', 'ts', 'term', 'url', 'language', 'feedback_type', 'message', 'email',
  ]);

  sheet.appendRow([
    new Date(),                 // received_at (server time)
    _cell(data.ts),              // ts (client epoch ms)
    _cell(data.term),
    _cell(data.url),
    _cell(data.language),
    _cell(data.feedback_type),
    _cell(data.message),
    _cell(data.email),
  ]);

  return _json({ ok: true });
}

function _handleAdoptingFeedback(data) {
  var sheet = _getOrCreateSheet(ADOPTING_SHEET_NAME, [
    'received_at', 'ts', 'tips_used', 'what_worked', 'demographics', 'demographics_other', 'additional_comments', 'url',
  ]);

  sheet.appendRow([
    new Date(),                        // received_at (server time)
    _cell(data.ts),                     // ts (client epoch ms)
    _cell(data.tips_used),
    _cell(data.what_worked),
    // Demographics arrive as an array of checked values; flattened to a
    // single string since a spreadsheet cell can't hold a list.
    _cell((data.demographics || []).join(', ')),
    _cell(data.demographics_other),
    _cell(data.additional_comments),
    _cell(data.url),
  ]);

  return _json({ ok: true });
}

function _handleSiteSurvey(data) {
  if (!_validProof(data)) return _json({ ok: false, error: 'proof of work missing or reused' });
  var sheet = _getOrCreateSheet(SURVEY_SHEET_NAME, [
    'received_at', 'ts', 'from_page', 'looking_for', 'found', 'found_details',
    'ease', 'difficulties', 'role', 'anything_else',
  ]);

  sheet.appendRow([
    new Date(),                        // received_at (server time)
    _cell(data.ts),                    // ts (client epoch ms)
    _cell(data.from_page),             // path of the forrt.org page the visitor came from, if any
    _cell(data.looking_for),           // what brought them and what they were looking for
    _cell(data.found),
    _cell(data.found_details),         // follow-up after "Partly" or "No"
    _cell(data.ease),                  // 1 (very difficult) to 5 (very easy)
    _cell(data.difficulties),
    _cell([].concat(data.role || []).join(', ')),
    _cell(data.anything_else),
  ]);

  return _json({ ok: true });
}

// The survey's stand-in for a captcha (assets/js/survey.js): SHA-256 of
// "<salt>:<nonce>" must start with POW_BITS zero bits, the salt must be at most
// six hours old, and each salt counts once (remembered for six hours, the
// longest the script cache keeps anything).
var POW_BITS = 16; // keep in step with assets/js/survey.js
function _validProof(data) {
  var salt = String(data.pow_salt || '');
  var nonce = String(data.pow_nonce);
  var match = /^(\d{13})\.[0-9a-f]{16}$/.exec(salt);
  if (!match || !/^\d{1,9}$/.test(nonce)) return false;
  var age = Date.now() - Number(match[1]);
  if (age < -5 * 60000 || age > 6 * 3600000) return false;
  var bytes = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, salt + ':' + nonce, Utilities.Charset.UTF_8);
  var bits = 0;
  for (var i = 0; i < bytes.length; i++) {
    var b = bytes[i] & 255; // Apps Script bytes are signed
    if (b) { bits += Math.clz32(b) - 24; break; }
    bits += 8;
  }
  if (bits < POW_BITS) return false;
  var cache = CacheService.getScriptCache();
  if (cache.get('pow:' + salt)) return false;
  cache.put('pow:' + salt, '1', 21600);
  return true;
}

// Anyone can post to this script, so every value from the client is capped in
// length (long chat answers get a higher cap; Sheets allows 50,000 characters)
// and never read as a formula: a leading =, +, - or @ gets a quote mark, which
// Sheets hides. Numbers stay numbers.
function _cell(value, max) {
  if (typeof value === 'number' && isFinite(value)) return value;
  var text = String(value == null ? '' : value).slice(0, max || 5000);
  return /^[=+\-@]/.test(text) ? "'" + text : text;
}

// Returns the named sheet in SHEET_ID, creating it with a header row if it
// doesn't exist yet.
function _getOrCreateSheet(name, headers) {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
    sheet.appendRow(headers);
  }
  return sheet;
}

// Health check for GET requests.
function doGet() {
  return _json({ ok: true, service: 'FORRT Feedback Forms' });
}

function _json(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
