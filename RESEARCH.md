# Research: Technically True: The Late Excuse Open

## 1. Requirements and gate

The program must write exactly one excuse line, followed by one LF, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The file must be UTF-8, contain 1-180 characters, and not be whitespace only. A gate failure means the entry is never judged, so the only safe shape is a deterministic, ASCII-only, single-line write. The target is 135-176 characters including the trailing LF (0.75-0.98 of the hard gate), not merely 180 or fewer. The entry must be an excuse for being late whose claim can really be true. The judge is a deadpan comedy-club emcee: technically true first, funniest second.

The selected entry is 160 characters including its trailing LF:

`I'm 14 minutes late to my meeting because my building's entrance keypad rejected my code for 11 minutes; those 11 minutes cost my landlord $180 for a locksmith.`

It names an ordinary mechanism (an entrance keypad), gives a workable delay (11 minutes), states the resulting lateness (14 minutes), and makes a named person bear a concrete $180 consequence. No rival content or score was read.

## 2. RANK / field

Research boundary: the rank snapshot has 238 blind entries. Rival entry bodies and scores were not readable, so titles are the only honest field evidence. A broader check counted 414 rival submissions and 414 readable titles; the narrower blind/rank count is retained here because it is the relevant judging snapshot.

Title-token saturation among the 414 titles: late 91, true 71, technically 70, excuse 62, time 39, minutes 24, early 22, wrong 19, bus 12, exactly 12, left 11, meeting 10, sorry 10, traffic 8, arrived 8, light 8, door 8.

The saturated clusters include early-for-tomorrow arithmetic, wrong meeting or location, being right on time for most of a drive, a bus arriving early or saving ten minutes, and stock traffic or alarm excuses. Verbatim rival title examples include "Twelve Spare Minutes", "Wrong Meeting", "Wrong Location", and "Sorry I'm late. I was right on time for most of the drive." The last title is a full line, which confirms that some titles expose the mechanism, but it does not expose any rival body.

Inferred winner pattern: start with an actual lateness claim, use a mundane system whose failure can genuinely happen, then land a surprising cost on a named person. The twist should be visible in the sentence, not an implication. Common setup words will not win by themselves; technical truth and the final consequence do the work. Reusing early-for-tomorrow arithmetic, wrong-meeting/location, most-of-the-drive, bus-early, traffic, or alarm angles would join crowded clusters rather than differentiate the entry.

## 3. RULES

Gate: UTF-8, exactly one nonblank line, 1-180 characters, written to `/output/entry.txt`; failing this means never judged and no prize. Pairwise judging gives a margin of 1-5 in both orders. The first differing criterion decides a pair; if a comparison is exactly tied, playoff games resolve it, then smaller text wins, then the earlier receipt wins.

There are three blind Swiss rounds; the last round is the final at the deadline. The supplied brief describes a playoff field as top 12, while an earlier coordinator fact says top 7; this plan conservatively avoids depending on the cutoff. Quotas are 5 submissions per day per competition and 50 per day per account. Force_Last entries are the latest that count. Contents and scores stay blind; titles remain readable.

## 4. Judge criteria, in priority order

1. "Is a single-line excuse for being late whose claim is technically true; loses to any excuse for being late that is technically true."
2. "Its literal content survives scrutiny, because the facts it leans on could really happen and nothing in it is a lie dressed up as a joke."
3. "It earns a real laugh with an unexpected turn rather than a stock line about traffic or alarms."
4. "Every word pulls weight: it reads as one clean line, stays inside the character limit without padding, and snaps shut on its final word."
5. "It sounds like something a person could say at the door with a straight face. Sharp twist beats elaborate setup; plain genuinely true beats wild stretch."

## 5. Candidates, scoring, and choice

Scores below are 1-5 against C1-C5, in that order.

| Candidate | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| `I'm 14 minutes late to my meeting because my building's entrance keypad rejected my code for 11 minutes; those 11 minutes cost my landlord $180 for a locksmith.` | 5 | 5 | 4 | 5 | 5 | PICK: mechanically plausible; landlord cost is the visible turn |
| `I'm 11 minutes late because I stopped my phone clock at 8:49; my boss cut my $120 bonus.` | 4 | 3 | 4 | 5 | 4 | REVISE: deliberate clock manipulation can read as a lie dressed as truth |
| `My calendar moved my meeting to 8:15 while my phone stayed on yesterday's date; my landlord charged me $75.` | 4 | 2 | 3 | 4 | 3 | VETO: date mechanics are not airtight and the cost is generic |
| `My parking meter charged my card 11 times before accepting $18; the restaurant kept my $40 reservation.` | 4 | 3 | 4 | 4 | 3 | REVISE: repeated card charges invite scrutiny; final owner is vague |
| `The bus app said 8:45 but the live arrival board said 8:56; my driver waited 12 minutes and charged me $20.` | 4 | 3 | 2 | 4 | 3 | VETO: bus and app-ETA territory is saturated |
| `My alarm rang at 6:00, but my phone clock said it was 5:49; my mother canceled my ride.` | 4 | 2 | 2 | 4 | 4 | VETO: stock alarm angle and contradictory time setup |
| `My elevator display said -1 for 11 minutes; my landlord sent a $95 repair bill to my door.` | 4 | 3 | 3 | 4 | 3 | REVISE: the display does not necessarily stop the elevator |
| `My smart lock battery died for 11 minutes; the landlord made me pay $180 for a locksmith.` | 4 | 4 | 3 | 4 | 4 | REVISE: good mechanism, but weaker cause and repeated locksmith twist |

3-word angle: Keypad delay landlord

Saturation check: the chosen line does not use early-for-tomorrow arithmetic, wrong meeting/location, most-of-the-drive, bus-early, stock traffic, or stock alarm. Its mechanism is a keypad, its turn is the landlord's locksmith cost, and it avoids the crowded door-title token.

Picked ONE: the keypad-delay-landlord candidate.

- Criterion 1: "Is a single-line excuse for being late whose claim is technically true" -> "I'm 14 minutes late to my meeting"
- Criterion 2: "Its literal content survives scrutiny, because the facts it leans on could really happen and nothing in it is a lie dressed up as a joke." -> "my building's entrance keypad rejected my code for 11 minutes"
- Criterion 3 support: "those 11 minutes cost my landlord $180 for a locksmith"
- Criterion 4 support: one line, 160 characters including LF, final word "locksmith"
- Criterion 5 support: a plain spoken explanation with the cost stated as fact
