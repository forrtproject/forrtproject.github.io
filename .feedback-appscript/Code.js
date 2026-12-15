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
 *     sheet "site_survey" — { from_page, reasons:[], reasons_other, found,
 *     looking_for, ease, difficulties, role, anything_else, ts }.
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
    data.ts || '',              // ts (client epoch ms)
    data.turn_id || '',
    data.rho_exp,               // +1 | -1 | 0
    signals.copy ? 1 : '',
    signals.followup ? 1 : '',
    signals.fast_exit ? 1 : '',
    data.comment || '',
    data.query || '',
    data.response || '',
  ]);

  return _json({ ok: true });
}

function _handleGlossaryFeedback(data) {
  var sheet = _getOrCreateSheet(GLOSSARY_SHEET_NAME, [
    'received_at', 'ts', 'term', 'url', 'language', 'feedback_type', 'message', 'email',
  ]);

  sheet.appendRow([
    new Date(),                 // received_at (server time)
    data.ts || '',              // ts (client epoch ms)
    data.term || '',
    data.url || '',
    data.language || '',
    data.feedback_type || '',
    data.message || '',
    data.email || '',
  ]);

  return _json({ ok: true });
}

function _handleAdoptingFeedback(data) {
  var sheet = _getOrCreateSheet(ADOPTING_SHEET_NAME, [
    'received_at', 'ts', 'tips_used', 'what_worked', 'demographics', 'demographics_other', 'additional_comments', 'url',
  ]);

  sheet.appendRow([
    new Date(),                        // received_at (server time)
    data.ts || '',                     // ts (client epoch ms)
    data.tips_used || '',
    data.what_worked || '',
    // Demographics arrive as an array of checked values; flattened to a
    // single string since a spreadsheet cell can't hold a list.
    (data.demographics || []).join(', '),
    data.demographics_other || '',
    data.additional_comments || '',
    data.url || '',
  ]);

  return _json({ ok: true });
}

function _handleSiteSurvey(data) {
  var sheet = _getOrCreateSheet(SURVEY_SHEET_NAME, [
    'received_at', 'ts', 'from_page', 'reasons', 'reasons_other', 'found', 'looking_for',
    'ease', 'difficulties', 'role', 'anything_else',
  ]);

  sheet.appendRow([
    new Date(),                        // received_at (server time)
    data.ts || '',                     // ts (client epoch ms)
    _cell(data.from_page),             // path of the forrt.org page the visitor came from, if any
    _cell((data.reasons || []).join(', ')),
    _cell(data.reasons_other),
    _cell(data.found),
    _cell(data.looking_for),
    _cell(data.ease),                  // 1 (very difficult) to 5 (very easy)
    _cell(data.difficulties),
    _cell(data.role),
    _cell(data.anything_else),
  ]);

  return _json({ ok: true });
}

// Anyone can post to the survey, so its answers are capped in length and never
// read as formulas: a leading =, +, - or @ gets a quote mark, which Sheets hides.
function _cell(value) {
  var text = String(value == null ? '' : value).slice(0, 5000);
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
