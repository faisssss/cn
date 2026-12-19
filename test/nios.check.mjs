// node test/nios.check.mjs – NIOS handling in extract.js
import assert from 'node:assert/strict';
import { buildPrompt, parseClaudeReply, buildDetails, derived, checkDetails } from '../extension/extract.js';

const base = {
  tenth_certificate: { name: 'ANU K', father_name: 'K RAJ', mother_name: 'SITA', date_of_birth: '01-02-2006', year_of_passing: '2021' },
  tenth_marksheet: { name: 'ANU K', total_obtained: 351, total_maximum: 600, year_of_passing: '2021' },
  twelfth_certificate: { name: 'ANU K', father_name: 'K RAJ', mother_name: 'SITA', date_of_birth: '01-02-2006', year_of_passing: '2023',
    total_obtained: 295, total_maximum: 500, physics_obtained: 52, physics_maximum: 100, maths_obtained: null, maths_maximum: null, english_obtained: 80, english_maximum: 100 },
  aadhaar: { name: 'ANU K', aadhaar_number: '', pin_code: '682001' },
};
const nios = { name: 'ANU K', year_of_passing: '2024', physics_obtained: null, physics_maximum: null, maths_obtained: 33, maths_maximum: 100 };

// without NIOS nothing changes
assert.ok(!buildPrompt({ b10: 'ICSE', b12: 'CBSE' }).includes('NIOS'));
assert.doesNotThrow(() => parseClaudeReply(JSON.stringify(base)));

// NIOS Maths
const on = { phy: false, maths: true };
const pr = buildPrompt({ b10: 'ICSE', b12: 'CBSE', nios: on });
assert.ok(pr.includes('NIOS (National Institute of Open Schooling) marksheet') && pr.includes('"nios"') && pr.includes('Maths was passed at NIOS'));
assert.throws(() => parseClaudeReply(JSON.stringify(base), on), /nios/);
const r = parseClaudeReply(JSON.stringify({ ...base, nios }), on);
const d = { ...buildDetails(r, { mobile: '9999999999', email: 'a@b.cd', gender: 'Female' }, on), board12: 'CBSE', nios: on, pass: 33 };
assert.equal(d.maths, 33); assert.equal(d.mathsMax, 100); assert.equal(d.phy, 52);
assert.equal(d.yN, '2024');
assert.deepEqual([derived(d).mNobt, derived(d).mNmax, derived(d).pN], [33, 100, '33']);
const w = checkDetails(d, r);
assert.ok(!w.some(x => /Maths/.test(x.text)), JSON.stringify(w));
assert.ok(!w.some(x => /NIOS/.test(x.text)), JSON.stringify(w));
// correcting the Maths mark in step 4 also corrects the NIOS education row
d.maths = 38;
assert.deepEqual([derived(d).mNobt, derived(d).pN], [38, '38']);

// both subjects at NIOS, one mark missing → no NIOS total, and the missing subject is red
const both = { phy: true, maths: true };
const d2 = { ...buildDetails(parseClaudeReply(JSON.stringify({ ...base, nios }), both), {}, both), nios: both };
assert.deepEqual([derived(d2).mNobt, derived(d2).mNmax, derived(d2).pN], [null, 200, '']);
assert.ok(checkDetails(d2, null).some(x => x.field === 'phy' && x.level === 'red'));

// NIOS off: no NIOS total
assert.equal(derived({ ...d, nios: { phy: false, maths: false } }).mNobt, null);
console.log('nios checks passed');
