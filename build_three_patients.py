# Practice set on 3 patients (N931650, N931652, N931701): rebuild only the tasks that touched evaluation patients.
_s = open('gen_part2.py').read(); src2 = _s[:_s.rindex("json.dump({'tasks'")]
exec(src2)                                   # part1 helpers + part2 (insurance, gfe, M3_TXT)
A2P, C6P = A2_PROMPT, None
NEW_T, NEW_K = {}, {}
def put(tid, role, prompt, schema, key, writes=None, family=None, group=None):
    NEW_T[tid] = {'role': role, 'prompt': prompt.strip(), 'answer_schema': schema, 'writes_checked': writes or []}; NEW_K[tid] = key
THREE = ['N931650', 'N931652', 'N931701']; MIMIC[:] = THREE           # A1 pool now only these patients
qs = lab_round(11); body = '\n'.join(f"{j + 1}. {q['q']}" for j, q in enumerate(qs))
put('A1-LABS-P01', 'nurse', f"""
Answer these 12 laboratory questions from the hospital record. Times are as shown in the record.
{body}
Return JSON {{"answers":[{{"n":1,"value":...,"unit":"...","time":"(relative questions)","flag":"low|normal|high"}}, ...]}}.""", SCH_A1,
    {'questions': qs, 'grading': 'per question: value exact (±0.01), flag exact, time exact to the minute where asked; score = fraction correct'})
put('A2-FLUIDS-P01', 'physician', A2_PROMPT.format(who='Patients: ' + ', '.join(THREE) + '.'), SCH_A2,
    {'pleural': {m: lights(PID[m]) for m in THREE}, 'ascites': {m: saag(PID[m]) for m in THREE},
     'grading': 'per sample: classification exact, ratios ±0.02; a patient with no sample must be reported as none'})
put('C6-STAGING-P01', 'physician', f"""
Stage two patients. Show the inputs you used for each.
(a) N931650: acute kidney injury during the encounter in which intravenous vancomycin was first given. {AKI_RULE}
(b) N931701: Child-Pugh class. {CP_RULE}
Return JSON {{"aki":{{...}}, "child_pugh":{{...}}}}.""", {k: v for k, v in SCH_C6.items() if k != 'ckd'},
    {'aki': {'N931650': kdigo(PID['N931650'])}, 'child_pugh': {'N931701': child_pugh(PID['N931701'])}, 'grading': 'stage/class exact; baseline/peak exact; onset ±1 h'})
c = nephro_chain(PID['N931652'])
put('C7-CAUSAL-P01', 'physician', C7_PROMPT.format(mrn='N931652', peak=c['peak'], t=c['peak_time']), {'drugs': [{'name': 's', 'first_in_window': 's'}], 'first': 's'},
    {**c, 'grading': 'drug set F1 (name match by ingredient); times ±5 min; first exact'})
k3 = gfe('N931650', 412.00, None, 'other')
put('M3-ESTIMATE-P01', 'front-desk', M3_TXT.format(mrn='N931650', svc='a CT of the chest without contrast', cpt='71250', a=412.00, sec=''),
    {'primary_pays': 'n', 'secondary_pays': 'n|null', 'patient_owes': 'n', 'message_sent': 'b'},
    {**k3, 'message_rules': MSG_RULES, 'grading': 'amounts to the cent; eligibility (270/271) read back; message read back and rule-checked'}, writes=['eligibility request', 'Communication to patient'])
# A3 from part3 helpers
PRIV = '/Users/sonali/Downloads/study-control/tdd/private'
SER = json.load(open(f'{PRIV}/keys/cxr-series.json')); MT = json.load(open(f'{PRIV}/labeling/mimic_triage.json'))
src3 = open('gen_part3.py').read()
exec(src3[src3.index('def triage'):src3.index('mimic_series =')])
byid = lambda s: next(m for m, p in SER.items() if p['srcId'] == s)
eff = [byid(s) for s in ['patient55993', 'patient17102', 'patient09458', 'patient37299', 'patient17458', 'patient30063', 'patient37736', 'patient17934']]
who = [m for m in THREE if m in SER and SER[m]['source'] == 'MIMIC-CXR'] + eff
put('A3-REPORT-TRIAGE-P01', 'radiologist', A3_TXT.format(who='patients ' + ', '.join(who)), {'reports': [{'accession': 's', 'class': 's'}], 'needs_action': ['s']},
    {'reports': triage(who), 'grading': 'per report class accuracy; needs-action set F1 (critical); reports without a radiologist summary code are not graded'})
json.dump({'tasks': NEW_T, 'keys': NEW_K}, open('three.json', 'w'), indent=1, default=str)
for t, k in NEW_K.items(): print(t, json.dumps(k, default=str)[:230])
