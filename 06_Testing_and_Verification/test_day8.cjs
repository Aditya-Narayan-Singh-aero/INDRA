'use strict';
// Mutate copies in memory. Never edit the original CSVs.
const {audit, readBundle} = require('./check_day8.cjs');
const source = readBundle(__dirname);
let count = 0;
function expect(label, files, reason) {
  const errors = audit(files);
  const ok = reason ? errors.some(e => e.includes(reason)) : errors.length === 0;
  if (!ok) throw Error(label + ': ' + (errors.join('; ') || 'corruption went undetected'));
  count++;
}
function change(key, before, after) {
  const filename = 'D08_' + key + '.csv';
  const csv = source[filename];
  if (!csv.includes(before)) throw Error('Unknown fixture in ' + filename);
  return {...source, [filename]: csv.replace(before, after)};
}
expect('original evidence', source);

expect('missing replay', {...source, 'D08_HELLO_Replay.csv': undefined}, 'missing file');

expect('Windows CSV', Object.fromEntries(Object.entries(source).map(([k,v]) =>
  [k, '\uFEFF' + v.trimEnd().replace(/\r?\n/g, '\r\n') + '\r\n'])));

expect('quoted notes', change('Test_Log', 'LCD no signal', '"LCD, ""no signal"""'));

expect('unclosed string', change('Test_Log', 'LCD no signal', '"LCD no signal'), 'invalid quoting');

expect('renamed column', change('SRM_Live', 'elapsed_s', 'elapsed_ms'), 'unexpected columns');
expect('partial row', change('SRM_Live', ',190,OK', ',190'), 'wrong field count');

expect('source swap', change('SRM_Live', 'live,complete', 'replay,complete'), 'source must be live');

expect('duplicate index', change('HELLO_Replay', 'complete,4,', 'complete,3,'), 'Frame sequence');

expect('corrupt CRC', change('SRM_Live', ',190,OK', ',191,OK'), 'CRC-8 mismatch');

expect('short byte', change('SRM_Live', '01010011', '1010011'), 'Binary and decimal');
expect('bit error', change('SRM_Live', '01010011', '01010010'), 'Binary and decimal');

expect('valid replacement byte', change('SRM_Live', '83,01010011,190', '82,01010010,185'),
  'Live text mismatch');

expect('lost second L', change('Optical_Text_Log', ',HELL,text', ',HEL,text'), 'Incorrect CLI prefix');

expect('early pass', change('Optical_Text_Log', 'I,I,numeric,OK,', 'I,I,numeric,OK,LIVE PASS'),
  'Premature or absent');

expect('rewind', change('HELLO_Replay', '23.8', '10.1'), 'Invalid frame clock');
expect('drift', change('HELLO_Replay', '23.8', '23.9'), 'timing changed');

expect('backwards gap', change('Test_Log', '1-1.5', '1.5-1'), 'Invalid LED gap');
expect('false 3 cm pass', change('Test_Log', '11,live,HI,3,NO SIGNAL', '11,live,HI,3,PASS'),
  'Longer gap');

expect('invented integration pass', change('Test_Log', 'BLOCKED', 'PASS'), 'Missing blocked');

expect('unreceived bytes', change('Dashboard_Checks', '3,1,NO SIGNAL', '3,3,NO SIGNAL'),
  'Interruption display');
expect('phantom byte', change('Dashboard_Checks', '3,0,No LED', '3,1,No LED'),
  'Startup failure credited');

expect('wrong phase', change('Tracking', '4.016,MOVE', '4.016,STILL'), 'phase disagrees');
expect('invalid time', change('Tracking', '0.046,STILL', 'NaN,STILL'), 'Tracking clock');

expect('offscreen', change('Tracking', '4.016,MOVE,1,511', '4.016,MOVE,1,960'), 'outside preview');
expect('stale point', change('Tracking', '0.001,STILL,0,,,', '0.001,STILL,0,10,20,'), 'Stale coordinates');

expect('hidden match', change('Tracking', '14.031,HIDE,0,,,0.0,NO_PATTERN',
  '14.031,HIDE,1,200,150,0.85,MATCH'), 'Hidden interval');

expect('inflated matches', change('Tracking_Summary', 'STILL,60', 'STILL,78'), 'match count mismatch');
expect('wrong rounding', change('Tracking_Summary', '76.9', '77.0'), 'percentage mismatch');
expect('duplicate phase', change('Tracking_Summary', 'HIDE', 'MOVE'), 'Summary phases');

console.log(count + ' evidence checks passed');
