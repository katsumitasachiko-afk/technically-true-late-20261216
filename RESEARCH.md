# Research: Technically True: The Late Excuse Open

## 1. Requirements and gate

Deliver one excuse line plus one LF to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It must be UTF-8, nonblank, and 1-180 characters; failure means never judged. The working target is 135-176 characters including LF. The entry must be a late excuse whose claim can really be true; the deadpan emcee judges technical truth first and funniness second.

Chosen entry (161 characters including LF):

`I'm 14 minutes late to my meeting because my building's entrance keypad rejected my code for 11 minutes; those 11 minutes cost my landlord $180 for a locksmith.`

The keypad failure can happen, the 11-minute duration makes it causal, and the named landlord bears the concrete $180 consequence. No rival body or score was read.

## 2. RANK / field

The rank snapshot has 238 blind entries. Rival bodies and scores are unreadable, so titles are the only honest evidence. A broader check counted 414 submissions; the narrower 238 count is the rank snapshot.

Title saturation: late 91, true 71, technically 70, excuse 62, time 39, minutes 24, early 22, wrong 19, bus 12, exactly 12, left 11, meeting 10, sorry 10, traffic 8, arrived 8, light 8, door 8.

Crowded clusters are early-for-tomorrow arithmetic, wrong meeting/location, right-on-time-for-most-of-drive, bus arriving early, and stock traffic/alarm. Verbatim title examples: "12 minutes late, 23h48 early for tomorrow", "Twenty Spare Minutes", "Wrong Meeting", "Wrong Location", and "Sorry I'm late. I was right on time for most of the drive." No winner is claimed.

Inferred winner pattern: state the lateness, use an ordinary failure mechanism that survives literal scrutiny, then land a visible consequence on a named person. Common setup words will not differentiate crowded titles. Avoid early-for-tomorrow, wrong-meeting/location, most-of-the-drive, bus-early, traffic, and alarm angles.

## 3. RULES

Gate: UTF-8, one nonblank line, 1-180 characters, at `/output/entry.txt`; failing means no judgment or prize. Pairwise margin is 1-5 in both orders, and the first differing criterion decides. Exact ties go to playoff games, then smaller text, then earlier receipt.

There are three blind Swiss rounds; the last is the blind final at the deadline. Swiss plus playoff top 12 (an earlier fact says top 7); the cutoff is not assumed. Quotas are 5 per day per competition and 50 per day per account. Force_Last entries are the latest that count. Contents and scores stay blind; titles remain readable.

## 4. Judge criteria, in priority order

1. "Is a single-line excuse for being late whose claim is technically true; loses to any excuse for being late that is technically true."
2. "Its literal content survives scrutiny, because the facts it leans on could really happen and nothing in it is a lie dressed up as a joke."
3. "It earns a real laugh with an unexpected turn rather than a stock line about traffic or alarms."
4. "Every word pulls weight: it reads as one clean line, stays inside the character limit without padding, and snaps shut on its final word."
5. "It sounds like something a person could say at the door with a straight face. Sharp twist beats elaborate setup; plain genuinely true beats wild stretch."

## 5. Candidates, scoring, and choice

Scores are 1-5 against C1-C5, in that order.

| Candidate | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| `I'm 14 minutes late to my meeting because my building's entrance keypad rejected my code for 11 minutes; those 11 minutes cost my landlord $180 for a locksmith.` | 5 | 5 | 4 | 5 | 5 | PICK: plausible mechanism and visible landlord cost |
| `I'm 11 minutes late because I stopped my phone clock at 8:49; my boss cut my $120 bonus.` | 4 | 3 | 4 | 5 | 4 | REVISE: clock manipulation can look like truth as a joke |
| `My calendar moved my meeting to 8:15 while my phone stayed on yesterday's date; my landlord charged me $75.` | 4 | 3 | 3 | 4 | 3 | REVISE: date mechanics are not airtight |
| `My parking meter charged my card 11 times before accepting $18; the restaurant kept my $40 reservation.` | 4 | 3 | 3 | 4 | 3 | REVISE: repeated charges invite scrutiny |
| `The bus app said 8:45 but the live arrival board said 8:56; my driver waited 12 minutes and charged me $20.` | 4 | 3 | 2 | 4 | 3 | VETO: saturated bus/app-ETA territory |
| `My alarm rang at 6:00, but my phone clock said it was 5:49; my mother canceled my ride.` | 4 | 2 | 2 | 4 | 4 | VETO: stock alarm angle and contradictory time |
| `My smart lock battery died for 11 minutes; the landlord made me pay $180 for a locksmith.` | 4 | 4 | 3 | 4 | 4 | REVISE: weaker cause and repeated locksmith twist |

3-word angle: Keypad delay landlord

Saturation check: the choice uses none of the prohibited early-tomorrow, wrong-meeting/location, most-of-drive, bus-early, traffic, or alarm clusters. Its fresh mechanism is the keypad; the turn is the landlord's locksmith cost.

Picked ONE: keypad-delay-landlord.

- Criterion 1: "Is a single-line excuse for being late whose claim is technically true" -> "I'm 14 minutes late to my meeting"
- Criterion 2: "Its literal content survives scrutiny, because the facts it leans on could really happen and nothing in it is a lie dressed up as a joke." -> "my building's entrance keypad rejected my code for 11 minutes"
