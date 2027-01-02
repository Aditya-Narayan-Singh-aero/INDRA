'use strict';
// Offline consistency checks for the 2 January 2027 INDRA evidence bundle.
// Input is data only. No serial devices, camera, network or file writes.
const fs = require('node:fs');
const path = require('node:path');
const headers = {
  "Test_Log": "trial,mode,message,nominal_gap_cm,outcome,notes",
  "Optical_Text_Log": "date_ist,run,message,letter_index,elapsed_s,byte,crc8,character,pc_text,lcd_mode,byte_check,message_check",
  "SRM_Live": "source,outcome,frame,elapsed_s,ascii,binary,crc8,byte_check",
  "HELLO_Replay": "source,outcome,frame,elapsed_s,ascii,binary,crc8,byte_check",
  "Tracking": "elapsed_s,phase,match,x_960,y_540,similarity,reason",
  "Tracking_Summary": "phase,matches,frames,match_percent",
  "Dashboard_Checks": "page,scenario,mode,expected_bytes,accepted_bytes,displayed_result"
};

// Day 8 exports have one record per line. Support Excel-style escaped quotes.
function fields(line) {
  const row = [];
  const field = /(?:"((?:[^"]|"")*)"|([^",]*))(,|$)/y;
  while (true) {
    const m = field.exec(line);
    if (!m) throw Error('invalid quoting');
    row.push(m[1] === undefined ? m[2] : m[1].replace(/""/g, '"'));
    if (!m[3]) return row;
  }
}

function parse(raw, header) {
  const lines = raw.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n').split('\n');
  if (lines.at(-1) === '') lines.pop();
  if (JSON.stringify(fields(lines.shift())) !== JSON.stringify(header.split(','))) throw Error('unexpected columns');
  if (!lines.length) throw Error('no evidence rows');
  const keys = header.split(',');
  return lines.map((line, i) => {
    const cells = fields(line);
    if (cells.length !== keys.length) throw Error('wrong field count on line ' + (i + 2));
    return Object.fromEntries(keys.map((key, k) => [key, cells[k]]));
  });
}

function audit(files) {
  const tables = {}, errors = [];
  for (const [key, header] of Object.entries(headers)) {
    const name = 'D08_' + key + '.csv';
    try {
      if (typeof files[name] !== 'string') throw Error('missing file');
      tables[key] = parse(files[name], header);
    } catch (err) {
      errors.push(name + ': ' + err.message);
    }
  }
  if (errors.length) return errors;
  const {Test_Log: trials, Optical_Text_Log: cli, SRM_Live: live,
    HELLO_Replay: replay, Tracking: frames, Tracking_Summary: summary,
    Dashboard_Checks: dashboard} = tables;
  function check(ok, why) { if (!ok) errors.push(why); }
  function each(rows, test, why) {
    const i = rows.findIndex((row, n) => !test(row, n));
    if (i >= 0) errors.push(why + ' (record ' + (i + 1) + ')');
  }
  const uint = value => /^(0|[1-9]\d*)$/.test(value) && Number.isSafeInteger(+value);
  const decimal = value => /^(0|[1-9]\d*)(\.\d+)?$/.test(value) && Number.isFinite(+value);

  each(live, r => r.source === 'live', 'SRM source must be live');
  each(replay, r => r.source === 'replay', 'HELLO source must be replay');
  for (const rows of [live, replay]) {
    each(rows, r => r.outcome === 'complete', 'Incomplete frame export');
  }
  for (const rows of [live, replay]) {
    each(rows, (r, i) => r.frame === String(i + 1), 'Frame sequence mismatch');
  }
  const bytes = [...live, ...replay, ...cli.map(r => ({...r, ascii: r.byte}))];
  each(bytes, r => uint(r.ascii) && +r.ascii >= 32 && +r.ascii <= 126,
    'Non-printable payload byte');
  each([...live, ...replay], r => r.binary === (+r.ascii).toString(2).padStart(8, '0'),
    'Binary and decimal values disagree');
  function crc8(value) {
    let c = value;
    for (let bit = 0; bit < 8; bit++) c = ((c << 1) ^ (c & 128 ? 7 : 0)) & 255;
    return c;
  }
  each(bytes, r => uint(r.crc8) && +r.crc8 === crc8(+r.ascii), 'CRC-8 mismatch');
  each(bytes, r => r.byte_check === 'OK', 'Rejected byte in accepted message');
  const decode = rows => rows.map(r => String.fromCharCode(+r.ascii)).join('');
  check(decode(live) === 'SRM', 'Live text mismatch');
  check(decode(replay) === 'HELLO', 'Replay text mismatch');
  function ordered(rows) {
    return rows.every((r, i) => decimal(r.elapsed_s) && +r.elapsed_s > 0 &&
      (!i || +r.elapsed_s > +rows[i - 1].elapsed_s));
  }
  check(ordered(live) && ordered(replay), 'Invalid frame clock');
  // These timings apply only to these archived runs, not future hardware.
  each([...live, ...replay], r => Math.abs(+r.elapsed_s - (12.3 + 11.5 * (+r.frame - 1))) < 0.051,
    'Recorded transmission timing changed');

  each(cli, r => r.date_ist === '2027-01-02', 'Unexpected CLI session date');
  const runs = ['INDRA','HELLO'].map((word, i) => ({
    word, rows: cli.filter(r => r.run === String(i + 1))
  }));
  check(cli.length === 10 && runs.every(({word, rows}) =>
    rows.length === word.length && rows.every(r => r.message === word)),
    'Unexpected CLI run membership');
  check(runs.every(({rows}) => rows.every((r,i) => +r.letter_index === i+1)),
    'CLI letter order changed');
  each(cli, r => r.character === String.fromCharCode(+r.byte), 'CLI character disagrees with byte');
  check(runs.every(({word,rows}) => rows.every((r,i) =>
    r.pc_text === word.slice(0,i+1) && r.character === word[i])),
    'Incorrect CLI prefix');
  check(runs.every(({rows}) => rows.every((r,i) =>
    r.message_check === (i === rows.length-1 ? 'LIVE PASS' : ''))),
    'Premature or absent CLI completion');
  each(cli, r => r.lcd_mode === (r.run === '1' ? 'numeric' : 'text'), 'CLI LCD mode mismatch');
  check(runs.every(({rows}) => ordered(rows) && +rows.at(-1)?.elapsed_s === 58.3),
    'CLI session timing mismatch');
  check(replay.length === runs[1].rows.length && replay.every((r,i) => {
    const original = runs[1].rows[i];
    return r.ascii === original.byte && r.crc8 === original.crc8 &&
      +r.elapsed_s === +original.elapsed_s;
  }), 'Replay differs from original HELLO trace');

  each(trials, (r,i) => r.trial === String(i+1), 'Trial register sequence mismatch');
  const trial = n => trials[n-1] || {};
  check([1,2,4].every((n,i) => trial(n).mode === 'live' && trial(n).outcome === 'PASS' &&
    trial(n).message === ['INDRA','HELLO',decode(live)][i]), 'Live runs disagree with register');
  check(trial(3).message === decode(replay) && trial(3).mode === 'replay' &&
    trial(3).outcome === 'REPLAY' && trials.filter(r => r.mode === 'replay').length === 1,
    'Replay misclassified in register');
  each(trials, r => {
    if (r.nominal_gap_cm === '') return true;
    const ends = r.nominal_gap_cm.split('-');
    return ends.length <= 2 && ends.every(s => decimal(s) && +s > 0) && +ends[0] <= +ends.at(-1);
  }, 'Invalid LED gap');
  check(['NO SIGNAL','FRAME ERROR','NO SIGNAL','MISSING BYTE'].every((reason,i) =>
    trial(i+5).outcome === reason && trial(i+5).message === 'HI'),
    'Pre-check faults changed');
  check([1,2].every((gap,i) => trial(i+9).message === 'HI' &&
    trial(i+9).outcome === 'PASS' && +trial(i+9).nominal_gap_cm === gap),
    'Missing successful short-range evidence');
  check([3,2.5].every((gap,i) => trial(i+11).outcome === 'NO SIGNAL' &&
    +trial(i+11).nominal_gap_cm === gap), 'Longer gap results changed');
  check(trial(13).mode === 'obstruction' && trial(13).outcome === 'NO SIGNAL' &&
    trial(14).mode === 'manual retry' && trial(14).outcome === 'PASS' &&
    trial(13).message === trial(14).message, 'Interruption and retry pair incomplete');
  check(trials.length === 16 && trial(16).mode === 'integrated' &&
    trial(16).outcome === 'BLOCKED', 'Missing blocked integrated trial');

  check(ordered(frames), 'Tracking clock reversed or repeated');
  const ends = {STILL:4, MOVE:12, REMOVE:14, HIDE:17, REPLACE:19, RETURN:24};
  const phases = Object.keys(ends);
  each(frames, r => r.phase === phases.find(p => +r.elapsed_s < ends[p]),
    'Tracking phase disagrees with clock');
  each(frames, r => r.match === '1' ? r.reason === 'MATCH' :
    r.match === '0' && ['NO_PATTERN','CONFIRMING','WEAK','AMBIGUOUS'].includes(r.reason),
    'Tracking status conflict');
  each(frames, r => r.match !== '1' ||
    (uint(r.x_960) && +r.x_960 < 960 && uint(r.y_540) && +r.y_540 < 540),
    'Point outside preview');
  each(frames, r => r.match !== '0' || (r.x_960 === '' && r.y_540 === ''),
    'Stale coordinates on missed frame');
  each(frames, r => decimal(r.similarity) && +r.similarity <= 1 &&
    (r.reason !== 'NO_PATTERN' || +r.similarity === 0), 'Invalid similarity');
  check(summary.length === phases.length &&
    phases.every(p => summary.some(r => r.phase === p)), 'Summary phases missing or duplicated');
  const samples = phase => frames.filter(r => r.phase === phase);
  each(summary, r => uint(r.frames) && +r.frames > 0 &&
    +r.frames === samples(r.phase).length, 'Phase frame count mismatch');
  const detections = phase => samples(phase).filter(r => r.match === '1');
  each(summary, r => uint(r.matches) && +r.matches === detections(r.phase).length,
    'Summary match count mismatch');
  each(summary, r => decimal(r.match_percent) &&
    +r.match_percent === Math.round(1000 * +r.matches / +r.frames) / 10,
    'Summary percentage mismatch');
  check(frames.length === 463 && +frames.at(-1).elapsed_s === 23.984,
    'Tracking capture length changed');
  const still = samples('STILL');
  check(still.length === 78 && still.every((r,i) => r.match === (i < 18 ? '0' : '1')),
    'Stationary acquisition pattern changed');
  check(detections('MOVE').length === 159 && samples('MOVE').length === 159,
    'Movement evidence changed');
  check(samples('HIDE').length === 51 && detections('HIDE').length === 0,
    'Hidden interval changed');
  check(samples('RETURN').length === 100 && detections('RETURN').length === 100,
    'Reacquisition evidence changed');

  each(dashboard, r => r.mode === 'offline', 'Replay labelled as live');
  each(dashboard, r => uint(r.expected_bytes) && uint(r.accepted_bytes) &&
    +r.expected_bytes > 0 && +r.accepted_bytes <= +r.expected_bytes,
    'Impossible dashboard counts');
  const scenario = name => dashboard.find(r => r.scenario === name) || {};
  check(dashboard.length === 4 && ['SRM complete','SRM interrupted','COM8 startup failure']
    .every(n => scenario(n).page === 'Recorded Trials') && scenario('HELLO').page === 'Optical Link',
    'Dashboard scenario coverage changed');
  for (const [name,rows] of [['SRM complete',live],['HELLO',replay]]) {
    const result = scenario(name);
    check(+result.accepted_bytes === rows.length && +result.expected_bytes === rows.length &&
      result.displayed_result === (name === 'HELLO' ? 'Replay complete' : 'Replay passed'),
      'Unexpected replay result for ' + name);
  }
  const interrupted = scenario('SRM interrupted');
  check(+interrupted.accepted_bytes === 1 && +interrupted.expected_bytes === live.length &&
    interrupted.displayed_result === trial(13).outcome && trial(13).notes === 'S retained',
    'Interruption display mismatch');
  const blocked = scenario('COM8 startup failure');
  check(+blocked.accepted_bytes === 0 && +blocked.expected_bytes === trial(16).message?.length &&
    blocked.displayed_result === 'No LED command sent', 'Startup failure credited with data');
  // CHECKS
  return errors;
}

function readBundle(dir) {
  const files = {};
  for (const key of Object.keys(headers)) {
    const name = 'D08_' + key + '.csv';
    const file = path.join(dir, name);
    if (fs.existsSync(file)) files[name] = fs.readFileSync(file, 'utf8');
  }
  return files;
}

module.exports = {audit, readBundle};
if (require.main === module) {
  const errors = audit(readBundle(process.argv[2] || __dirname));
  if (errors.length) {
    for (const error of errors) console.error(error);
    process.exitCode = 1;
  } else {
    console.log('Day 8 records consistent. Offline only. No hardware tested.');
  }
}
