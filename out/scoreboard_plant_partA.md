# Week 3 scoreboard — retrieval quality, measured

| method | recall@1 | recall@5 | MRR |
|---|---|---|---|
| bm25 | 74% | 97% | 0.84 |
| dense | 69% | 100% | 0.80 |
| hybrid | 74% | 100% | 0.85 |
| hybrid+rerank | 89% | 100% | 0.93 |

Refusal floor 0.35: refused 5/5 out-of-manual questions.

## Per-question ranks (None = not in top 10)

| type | q | bm25 | dense | hybrid | hybrid+rerank |
|---|---|---|---|---|---|
| direct | Isolation procedure - kiln ID fan bearing inspection? | 2 | 1 | 1 | 1 |
| direct | What is the lubrication interval for the girth gear? | 1 | 2 | 2 | 1 |
| paraphrase | banging noises from the preheater tower while the kiln war | 8 | 1 | 2 | 1 |
| keyword | OIL-VG68-209 change interval | 1 | 3 | 1 | 2 |
| paraphrase | sight glass level check fan stopped or running which is co | 5 | 5 | 4 | 1 |
| paraphrase | the kiln was parked hot and now the shell seems bent - wha | 2 | 5 | 4 | 1 |
| paraphrase | oil in the support roller housing has gone milky white - w | 1 | 1 | 1 | 1 |
| keyword | ALM-2214 first response | 1 | 1 | 1 | 1 |
| keyword | CB-K12 racking rules | 1 | 1 | 1 | 1 |
| keyword | LS-CLOSED limit switch check GD-104 | 1 | 1 | 1 | 1 |
| keyword | ISO 4406 17/15/12 which system | 1 | 5 | 2 | 1 |
| keyword | pack size FIL-BAG-160 | 2 | 1 | 1 | 1 |
| paraphrase | why does kiln torque go up after rain | 1 | 1 | 1 | 1 |
| paraphrase | which grease gun colour is used for the cooler high temper | 3 | 3 | 3 | 1 |
| paraphrase | can we top up the girth gear spray system with normal EP2  | 1 | 1 | 1 | 1 |
| direct | maximum shell temperature before we must stop the kiln | 1 | 2 | 1 | 2 |
| direct | root clearance spec for the girth gear pinion mesh | 1 | 1 | 1 | 1 |
| direct | kiln stopped hot - how long can it stay still before we mu | 2 | 2 | 2 | 1 |
| paraphrase | CO alarm at the tower - can we open the poke holes to clea | 1 | 1 | 1 | 1 |
| direct | cyclone blocked - how do we clear it safely | 1 | 1 | 1 | 1 |
| direct | what temperature opens the emergency water spray automatic | 1 | 1 | 1 | 1 |
| paraphrase | sliding support bolts fully torqued - is that correct? | 1 | 1 | 1 | 1 |
| paraphrase | fan is windmilling after shutdown - why and what stops it | 2 | 3 | 1 | 3 |
| paraphrase | bearing temp rising 2 degrees every 10 minutes on the ID f | 1 | 1 | 1 | 1 |
| direct | impeller cleaning - can I use a steel chisel to knock buil | 1 | 1 | 1 | 1 |
| direct | how many bags in the baghouse and what size | 4 | 1 | 2 | 1 |
| paraphrase | compartment delta P keeps climbing even though pulsing is  | 1 | 2 | 1 | 3 |
| paraphrase | opacity spike during one compartment's cleaning cycle - wh | 1 | 1 | 1 | 1 |
| paraphrase | red hot clinker stream running along one side of the grate | 1 | 1 | 1 | 1 |
| direct | grate plate slot width replacement limit | 1 | 1 | 1 | 1 |
| direct | mill vibration alarm - check process first or mechanical f | 1 | 1 | 1 | 1 |
| paraphrase | coked water lance dripping instead of spraying - what prob | 1 | 1 | 1 | 1 |
| paraphrase | raw mill gearbox - mill won't start, oil pressure shows 1. | 1 | 1 | 1 | 1 |
| roman-urdu | kis SOP ke mutabiq raw mill ke andar entry hoti hai? | 1 | 1 | 1 | 1 |
| roman-urdu | girth gear ki grease kitne ghante baad service hoti hai? | 1 | 3 | 2 | 1 |