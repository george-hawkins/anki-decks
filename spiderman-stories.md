# Spiderman stories

One block per RTK1 kanji in which Spiderman plays 糸, i.e. every row of the table in thread.md. Generated in bulk on 2026-12-09, before the deck reached frame 1431. Nothing here is in rtk1-v6.md unless the block says `status: in deck`, in which case the single story listed is the deck's.

Block format, the same as mr-t-stories.md:

    ## <frame> <kanji> <keyword>
    primitives: <Heisig's list, copied from rtk1-frames.json>
    components: <the names the stories actually mark, in deck vocabulary; a/b lists the forms used>
    status: candidates | in deck
    flag: <optional, one line>
    - <story, paste-ready for a Story: field>
    - <story>
    - <story>

Where thread.md says "Spiderman or thread" (the fifteen textile keywords) the components line starts `Spiderman/thread` and the block offers both: two candidates with `_Spiderman_` and one plain definition with `_thread_`. A story uses one or the other, never both.

Each candidate carries a `score:` line, 0 to 1, with the judged quality rating recorded as `(J n)`. The scale and the surface prior are the ones described in mr-t-stories.md and in `.claude/skills/rtk-story/bulk/README.md`. Scores are for ranking within and across blocks, not for pasting.

Sixty-odd stories with the same lead character will blur unless they are kept apart, so the file was written to these limits, which `bulk/clash.py --cast thread` measures:

- Spiderman is the actor, not the theme, but never a stand-in: a story either turns on something about him (he climbs, swings, catches crooks, can't give his name, answers to Aunt May) or is funny because it goes against that. If "he" could replace his name and nothing would be lost, the line is weak. What tells one kanji from the next is still how the other components meet the keyword.
- His web appears only where the keyword is itself something a web does (weave, spin, winding, slacken and the like), and in no more than 10 of the 189 stories.
- No other prop (costume, mask, Aunt May, Mary Jane, the newspaper, Green Goblin, Doc Ock, crooks, the police) appears in more than 10 either.
- Only what the films show is used. J. Jonah Jameson, Venom and "with great power comes great responsibility" are left out.
- A wall or a ceiling is fine when Spiderman on it is the point of the image, and they are counted like any other prop. Words bound more tightly to a primitive (glue, needle, knot) stay out of his scenery. Uncle Ben appears once, in 継, where his rice is the whole link. No Spiderman story says "thread", so that 糸 never goes by two names in one sentence.

Primitives whose own kanji is beyond the deck's current frame (drop above thread as in lineage, earthworm, cornucopia, grow up, blame, bushes, locket, plaid, color, wicker basket, shelf, Thanksgiving, row, scrapbook, family name, migrating ducks, Mount) use Heisig's name and may need renaming when the deck reaches them.

## 1432 織 weave
primitives: thread, kazoo
components: Spiderman/thread, kazoo
status: candidates
- _Spiderman_ **weaves** between the skyscrapers humming his own theme tune through a _kazoo_.
  score: 0.99 (J 7)
- _Spiderman_ **weaves** himself a hammock every night and falls asleep to a neighbor's _kazoo_.
  score: 0.74 (J 6)
- The loom **weaves** _thread_ into cloth with a drone like a giant _kazoo_.
  score: 0.74 (J 6)

## 1433 繕 darning
primitives: thread, virtuous
components: Spiderman/thread, virtuous
status: candidates
- _Spiderman_ is so _virtuous_ he spends his Sundays **darning** Aunt May's socks.
  score: 0.91 (J 7)
- **Darning** is the _virtuous_ way to fix a hole, _Spiderman_ just webs it shut.
  score: 0.82 (J 6)
- **Darning** socks with _thread_ instead of buying new ones is what the _virtuous_ used to do.
  score: 0.80 (J 6)

## 1434 縮 shrink
primitives: thread, inn
components: Spiderman, inn
status: candidates
- The room at the _inn_ had **shrunk** so much that _Spiderman_ slept on the ceiling.
  score: 1.00 (J 7)
- _Spiderman_ washed his costume at the _inn_ and it **shrank** to the size of a sock.
  score: 0.99 (J 7)
- Every guest at the _inn_ **shrank** back when _Spiderman_ came in through the skylight.
  score: 0.55 (J 5)

## 1435 繁 luxuriant
primitives: cleverness, thread
components: Spiderman, cleverness
status: candidates
- The _cleverness_ of _Spiderman's_ disguise was the **luxuriant** beard he wore over the mask.
  score: 1.00 (J 7)
- In the **luxuriant** jungle _Spiderman_ needed no _cleverness_ at all, there's a vine wherever he reaches.
  score: 0.76 (J 6)
- Mary Jane's **luxuriant** red hair defeats all _Spiderman's_ _cleverness_, he just stares.
  score: 0.69 (J 6)

## 1436 縦 vertical
primitives: thread, accompany
components: Spiderman, accompany
status: candidates
- _Spiderman_ offered to _accompany_ me home, and I hadn't expected the route to be **vertical**.
  score: 1.00 (J 7)
- If you _accompany_ _Spiderman_ on patrol, be ready to go **vertical** without warning.
  score: 0.91 (J 7)
- _Spiderman_ will _accompany_ you anywhere, including straight up a **vertical** wall.
  score: 0.60 (J 6)

## 1437 緻 fine
primitives: thread, doth
components: Spiderman, doth
status: candidates
- _Spiderman_ _doth_ notice every **fine** detail, which is how he caught the forger.
  score: 0.80 (J 6)
- _Spiderman's_ tingling sense _doth_ pick up the **fine** tremor of a subway train three streets away.
  score: 0.74 (J 6)
- So **fine** is the web that _Spiderman_ _doth_ spin, you only see it at dawn.
  score: 0.73 (J 6)

## 1438 線 line
primitives: thread, spring
components: Spiderman/thread, spring
status: candidates
- _Spiderman_ never buys fishing **line**, he just dangles his own in the _spring_.
  score: 0.99 (J 7)
- _Spiderman_ drew a **line** in the sand, and anyone who crossed it got thrown in the _spring_.
  score: 0.74 (J 6)
- Follow the **line** of _thread_ I left and you'll find the secret _spring_.
  score: 0.69 (J 6)

## 1439 綻 come apart at the seams
primitives: thread, determine
components: Spiderman/thread, determine
status: candidates
- To _determine_ how cheap a shirt is, pull one _thread_ and see if it **comes apart at the seams**.
  score: 0.79 (J 7)
- _Spiderman's_ costume **came apart at the seams** in mid-air, and the police are still trying to _determine_ what people saw.
  score: 0.64 (J 6)
- _Spiderman_ couldn't _determine_ why his plan had **come apart at the seams**, until he saw Doc Ock grinning.
  score: 0.55 (J 5)

## 1440 締 tighten
primitives: thread, sovereign
components: Spiderman, sovereign
status: candidates
- The _sovereign_ ordered _Spiderman_ to **tighten** her corset, and he has never been so frightened.
  score: 1.00 (J 7)
- When the _sovereign_ **tightens** the law on masks, _Spiderman_ will have to find a new job.
  score: 0.76 (J 6)
- _Spiderman_ **tightened** security around the _sovereign_ by never leaving her side.
  score: 0.67 (J 6)

## 1441 維 fiber
primitives: thread, turkey
components: Spiderman/thread, turkey
status: candidates
- Overcooked _turkey_ comes apart in dry **fibers**, like chewing _thread_.
  score: 0.89 (J 7)
- Too much **fiber** and not enough _turkey_ is why _Spiderman_ is all sinew.
  score: 0.82 (J 6)
- _Spiderman_ says Aunt May's Christmas _turkey_ has more **fiber** than his web.
  score: 0.69 (J 6)

## 1443 練 practice
primitives: thread, east
components: Spiderman, east
status: candidates
- _Spiderman_ **practices** his Japanese on every tourist from the _East_ he rescues.
  score: 0.91 (J 7)
- It takes years of **practice** in the _East_ to do what _Spiderman_ got from one bite.
  score: 0.82 (J 6)
- _Spiderman_ **practiced** kung fu in the _East_ until the masters had nothing left to teach him.
  score: 0.76 (J 6)

## 1444 緒 thong
primitives: thread, puppet
components: Spiderman/thread, puppet
status: candidates
- Nobody wants to see _Spiderman_ dancing like a _puppet_ in nothing but a **thong**.
  score: 1.00 (J 7)
- _Spiderman_ left the mugger dangling from a streetlight by a leather **thong**, jerking like a _puppet_.
  score: 0.99 (J 7)
- A _puppet_ is so light that one _thread_ will do where a man would need a leather **thong**.
  score: 0.54 (J 5)

## 1445 続 continue
primitives: thread, sell
components: Spiderman, sell
status: candidates
- _Spiderman_ can't **continue** fighting crime for free, so he _sells_ photos of himself to the newspaper.
  score: 0.99 (J 7)
- To be **continued**, says the last page, because _Spiderman_ comics have to _sell_ next month too.
  score: 0.76 (J 6)
- _Spiderman_ had to _sell_ his camera to **continue** paying the rent.
  score: 0.48 (J 5)

## 1446 絵 picture
primitives: thread, meeting
components: Spiderman, meeting
status: candidates
- Nobody at the _meeting_ believed in _Spiderman_ until someone passed round a **picture**.
  score: 1.00 (J 7)
- The newspaper called a _meeting_ to ask why every **picture** of _Spiderman_ comes from the same kid.
  score: 1.00 (J 7)
- _Spiderman_ sat through the whole _meeting_ drawing **pictures** of the Green Goblin on his notepad.
  score: 0.76 (J 6)

## 1447 統 overall
primitives: thread, allot
components: Spiderman, allot
status: candidates
- _Spiderman_ was _allotted_ the biggest district because his **overall** arrest record is the best.
  score: 0.99 (J 7)
- Heroes are _allotted_ one district apiece, and _Spiderman_ has **overall** charge of the lot.
  score: 0.76 (J 6)
- _Spiderman_ _allots_ ten minutes per crook, so the **overall** crime rate keeps falling.
  score: 0.74 (J 6)

## 1448 絞 strangle
primitives: thread, mingle
components: Spiderman, mingle
status: candidates
- _Spiderman_ would rather be **strangled** by Doc Ock than _mingle_ at one of Mary Jane's parties.
  score: 1.00 (J 7)
- _Spiderman_ doesn't _mingle_ with crooks, he **strangles** them a little and leaves them for the police.
  score: 0.99 (J 7)
- The **strangler** _mingled_ with the commuters until _Spiderman_ spotted his gloves.
  score: 0.69 (J 6)

## 1449 給 salary
primitives: thread, fit
components: Spiderman, fit
status: candidates
- On no **salary**, _Spiderman_ can't afford a costume that _fits_.
  score: 0.91 (J 7)
- _Spiderman_ thinks a **salary** would be _fitting_, since he does the police's job for them.
  score: 0.74 (J 6)
- The mayor offered _Spiderman_ a **salary** to _fit_ his talents, and then saw the bill for broken windows.
  score: 0.55 (J 5)

## 1450 絡 entwine
primitives: thread, each
components: Spiderman, each
status: candidates
- _Each_ of _Spiderman's_ limbs was **entwined** by one of Doc Ock's arms.
  score: 0.91 (J 7)
- _Spiderman_ **entwines** _each_ crook separately, so they can't help one another.
  score: 0.89 (J 7)
- _Spiderman_ leaves _each_ gang member **entwined** with the next, and it takes all night to sort them out.
  score: 0.80 (J 6)

## 1451 結 tie
primitives: thread, aerosol can
components: Spiderman, good luck/spray can
status: candidates
- _Spiderman's_ wrists work like _spray cans_, one squirt and the crook is **tied** up.
  score: 0.99 (J 7)
- _Spiderman_ **tied** up the graffiti artist and painted him with his own _spray can_.
  score: 0.74 (J 6)
- _Good luck_ **tying** up _Spiderman_, he's out of any rope before you've finished the bow.
  score: 0.68 (J 6)

## 1452 終 end
primitives: thread, winter
components: Spiderman, winter
status: candidates
- _Spiderman_ can't wait for the **end** of _winter_, his costume is far too thin.
  score: 0.99 (J 7)
- Crime doesn't **end** in _winter_, but _Spiderman_ does stop for hot chocolate.
  score: 0.69 (J 6)
- The film **ends** with _Spiderman_ heading off alone into a _winter_ storm.
  score: 0.69 (J 6)

## 1453 級 class
primitives: Threads, outstretched hands
components: Spiderman, outstretched hand
status: candidates
- _Spiderman_ never raises an _outstretched hand_ in **class**, in case he webs the teacher.
  score: 0.99 (J 7)
- _Spiderman_ sits at the back of the **class** with his _outstretched hand_ up, and still nobody picks him.
  score: 0.74 (J 6)
- A first-**class** hero always has an _outstretched hand_ for the fallen, says _Spiderman_.
  score: 0.55 (J 5)

## 1454 紀 chronicle
primitives: thread, snake
components: Spiderman, snake
status: candidates
- In the worst **Chronicles** of Narnia sequel, _Spiderman_ comes through the wardrobe and fights a _snake_.
  score: 1.00 (J 7)
- The town **chronicle** records that _Spiderman_ once pulled a _snake_ out of a toilet in Queens.
  score: 0.76 (J 6)
- _Spiderman_ got a mention in the zoo's **chronicle**, for fetching the _snake_ down from the rafters.
  score: 0.74 (J 6)

## 1455 紅 crimson
primitives: thread, craft
components: Spiderman, craft/i-beam/artificial
status: candidates
- _Spiderman_ sat on an _i-beam_ high above the city and watched the sky turn **crimson**.
  score: 0.99 (J 7)
- _Spiderman's_ costume is an _artificial_ **crimson** you can spot from ten blocks away.
  score: 0.67 (J 6)
- _Spiderman_ went **crimson** when the newspaper praised his _craft_ with a camera.
  score: 0.67 (J 6)

## 1456 納 settlement
primitives: thread, inside
components: Spiderman, inside
status: candidates
- The surgeon left a toy _Spiderman_ _inside_ the patient, and the **settlement** was enormous.
  score: 1.00 (J 7)
- The **settlement** check is still _inside_ its envelope, since _Spiderman_ has no name to cash it under.
  score: 1.00 (J 7)
- Doc Ock agreed a **settlement** with _Spiderman_ from _inside_ prison.
  score: 0.69 (J 6)

## 1457 紡 spinning
primitives: thread, compass
components: Spiderman/thread, direction/compass
status: candidates
- _Spiderman_ can **spin** a web in any _direction_ you care to point.
  score: 0.80 (J 7)
- _Spiderman's_ _compass_ went **spinning** the moment he swung past the magnet factory.
  score: 0.67 (J 6)
- **Spinning** _thread_ on a wheel makes it coil in one _direction_ only.
  score: 0.67 (J 6)

## 1458 紛 distract
primitives: thread, part
components: Spiderman, part
status: candidates
- _Spiderman_ is easily **distracted**, _part_ of him is always thinking about Mary Jane.
  score: 1.00 (J 7)
- Half of fighting is **distraction**, and _Spiderman_ plays his _part_ by never shutting up.
  score: 1.00 (J 7)
- The best _part_ of the plan is where _Spiderman_ **distracts** the guards by juggling.
  score: 0.76 (J 6)

## 1459 紹 introduce
primitives: thread, seduce
components: Spiderman, seduce
status: candidates
- Mary Jane was **introduced** to _Spiderman_ upside down and _seduced_ him with one kiss.
  score: 1.00 (J 7)
- _Spiderman_ can't **introduce** himself without giving away his name, which makes it hard to _seduce_ anyone.
  score: 0.99 (J 7)
- Let me **introduce** _Spiderman_, said the host, and half the room tried to _seduce_ him.
  score: 0.78 (J 6)

## 1460 経 sūtra
primitives: thread, spool
components: Spiderman, spool
status: candidates
- _Spiderman_ tried the Kama **Sūtra** and got wound round the bedpost like a _spool_.
  score: 1.00 (J 7)
- Buddhist **sūtras** come wound on a _spool_ like film, and _Spiderman_ unrolled one right across Manhattan.
  score: 0.76 (J 6)
- _Spiderman_ refills his wrist _spools_ every night, muttering a **sūtra** for luck.
  score: 0.74 (J 6)

## 1461 紳 sire
primitives: thread, monkey
components: Spiderman, monkey
status: candidates
- The _monkey_ bowed and called _Spiderman_ **sire**, mistaking him for a better climber.
  score: 1.00 (J 7)
- Yes, **sire**, said _Spiderman_ to the old duke, and went off to catch the escaped _monkey_.
  score: 0.76 (J 6)
- _Spiderman_ is no **sire**, he climbs like a _monkey_ and eats with his mask on.
  score: 0.57 (J 5)

## 1462 約 promise
primitives: thread, ladle
components: Spiderman, ladle
status: candidates
- _Spiderman_ **promised** Aunt May he'd be home for dinner, and she was waiting with the _ladle_.
  score: 1.00 (J 7)
- A **promise** is a **promise**, so _Spiderman_ spent all night in the soup kitchen with a _ladle_.
  score: 1.00 (J 7)
- _Spiderman_ **promised** to fight fair and then hit the Green Goblin with a soup _ladle_.
  score: 0.76 (J 6)

## 1463 細 dainty
primitives: thread, brains
components: Spiderman, rice field/brains
status: candidates
- Doc Ock has the _brains_, but _Spiderman_ has the **dainty** footwork.
  score: 0.91 (J 7)
- It takes no _brains_ to hit hard, but _Spiderman's_ **dainty** landings are pure skill.
  score: 0.76 (J 6)
- _Spiderman_ landed with a **dainty** hop, which takes more _brains_ than crashing through the window.
  score: 0.57 (J 5)

## 1464 累 accumulate
primitives: rice field, threads
components: Spiderman, rice field
status: candidates
- Flies **accumulate** over a _rice field_, which is why _Spiderman_ feels oddly at home there.
  score: 1.00 (J 7)
- Grateful farmers gave _Spiderman_ one _rice field_ apiece, and he has **accumulated** half of Japan.
  score: 0.76 (J 6)
- _Spiderman_ sold the comics he'd **accumulated** and bought a _rice field_ to retire to.
  score: 0.74 (J 6)

## 1465 索 cord
primitives: chapel, thread
components: Spiderman/thread, chapel
status: candidates
- The **cord** on the _chapel_ bell snapped, so _Spiderman_ made them a new one on the spot.
  score: 1.00 (J 7)
- The _chapel_ bell is rung by a **cord** of a thousand _threads_ braided together.
  score: 0.80 (J 6)
- _Spiderman_ rang the _chapel_ bell by swinging on the **cord**, and was asked to leave.
  score: 0.74 (J 6)

## 1466 総 general
primitives: thread, public, heart
components: Spiderman, public, heart
status: candidates
- The **general** _public_ took _Spiderman_ to their _hearts_ long before the mayor did.
  score: 1.00 (J 7)
- In **general** the _public_ love _Spiderman_ with all their _hearts_, until he breaks something.
  score: 0.76 (J 6)
- The **general** _public_ never see _Spiderman's_ face, but they know his _heart_.
  score: 0.69 (J 6)

## 1467 綿 cotton
primitives: thread, white, towels
components: Spiderman/thread, white, towel
status: candidates
- A good _white_ _towel_ is nothing but **cotton** _thread_ in loops.
  score: 0.89 (J 7)
- The hotel's _white_ **cotton** _towels_ all came back red and blue after _Spiderman_ stayed.
  score: 0.76 (J 6)
- _Spiderman_ dries off with a _white_ **cotton** _towel_, and still doesn't take the mask off.
  score: 0.74 (J 6)

## 1468 絹 silk
primitives: thread, mouth, flesh
components: Spiderman/thread, mouth, flesh
status: candidates
- **Silk** is the _thread_ a worm pulls out of its own _mouth_, spun from its own _flesh_.
  score: 1.00 (J 7)
- The **silk** costume covers every inch of _Spiderman's_ _flesh_ and has no opening for his _mouth_.
  score: 0.76 (J 6)
- _Spiderman_ in **silk** pajamas, a chocolate in his _mouth_, finally resting his aching _flesh_.
  score: 0.54 (J 5)

## 1469 繰 winding
primitives: thread, goods, tree
components: Spiderman, furniture
status: candidates
- _Spiderman_ got the _furniture_ up to the penthouse by **winding** it in through the window.
  score: 0.99 (J 7)
- _Spiderman_ moved apartments by **winding** web round all the _furniture_ and towing it across town.
  score: 0.74 (J 6)
- _Spiderman_ took the **winding** staircase because he was carrying a neighbor's _furniture_.
  score: 0.67 (J 6)

## 1470 継 inherit
primitives: thread, rice, hook
components: Spiderman, rice, fishhook
status: candidates
- All _Spiderman_ **inherited** from Uncle Ben was a _fishhook_ and, of course, some _rice_.
  score: 1.00 (J 7)
- _Spiderman_ **inherited** a _fishhook_ and fishes from the top of the bridge, it's fish and _rice_ every night.
  score: 0.74 (J 6)
- _Spiderman_ **inherited** a sushi bar, and had to learn fast about _rice_ and _fishhooks_.
  score: 0.54 (J 5)

## 1471 緑 green
primitives: thread, broom, grains of rice
components: Spiderman, broom, grains of rice
status: candidates
- The **Green** Goblin is down to riding a _broom_ and throwing _grains of rice_ at _Spiderman_.
  score: 1.00 (J 7)
- The **Green** Goblin chased _Spiderman_ on a _broom_, slipped on some _grains of rice_ and that was that.
  score: 0.76 (J 6)
- _Spiderman_ turned **green** hanging upside down too long, and they swept up his _grains of rice_ with a _broom_.
  score: 0.60 (J 6)

## 1472 縁 affinity
primitives: thread, broom, sow
components: Spiderman, broom, sow
status: candidates
- _Spiderman_ has a natural **affinity** with the _sow_, both of them hate the _broom_.
  score: 0.99 (J 7)
- _Spiderman_ has no **affinity** for the _broom_, his apartment is all cobwebs and a _sow_ would feel at home.
  score: 0.85 (J 7)
- The _sow_ felt an instant **affinity** with _Spiderman_, and no _broom_ could drive her away from him.
  score: 0.76 (J 6)

## 1473 網 netting
primitives: thread, glass canopy, animal horns, perish
components: Spiderman/thread, hood, horns, perish
status: candidates
- Anything with _horns_ that charges _Spiderman_ ends up under a _hood_ of **netting**, wishing it had _perished_.
  score: 0.76 (J 6)
- _Spiderman_ threw **netting** over the bull like a _hood_, and with its _horns_ tangled it nearly _perished_.
  score: 0.74 (J 6)
- Under a _hood_ of **netting** made from thin _thread_, the _horned_ beetles _perish_ before they reach the lettuce.
  score: 0.54 (J 5)

## 1474 緊 tense
primitives: slave, crotch, thread
components: Spiderman, eunuch
status: candidates
- Things got **tense** in the harem when the _eunuch_ found _Spiderman_ hiding under the bed.
  score: 1.00 (J 7)
- _Spiderman's_ spider-sense left him **tense** all over, and then the _eunuch_ appeared above him with the shears.
  score: 0.99 (J 7)
- _Spiderman's_ shoulders are so **tense** that the palace _eunuch_ has to walk up and down his back.
  score: 0.80 (J 6)

## 1475 紫 purple
primitives: footprint, spoon, thread
components: Spiderman, footprint, spoon
status: candidates
- Mix the red and blue of _Spiderman's_ costume with a _spoon_ and you get **purple** _footprints_ everywhere.
  score: 0.91 (J 7)
- _Spiderman_ stirred the dye with a _spoon_, stepped in it and left **purple** _footprints_ up the wall.
  score: 0.74 (J 6)
- The thief left one **purple** _footprint_ and a jam _spoon_, so _Spiderman_ checked the blackberry jam first.
  score: 0.55 (J 5)

## 1476 縛 truss
primitives: Threads, acupuncturist
components: Spiderman, acupuncturist
status: candidates
- _Spiderman_ left the fake _acupuncturist_ **trussed** like a chicken outside the police station.
  score: 0.99 (J 7)
- _Spiderman_ **trussed** up the _acupuncturist_ before he could stick anything else in him.
  score: 0.99 (J 7)
- The _acupuncturist_ had to **truss** _Spiderman_ to the table, he can't stand pins.
  score: 0.76 (J 6)

## 1477 縄 straw rope
primitives: thread, eels
components: Spiderman/thread, eel
status: candidates
- _Spiderman_ tried to hold the _eel_ with **straw rope**, and it slipped out every time.
  score: 0.99 (J 7)
- An _eel_ will bite through _thread_, so the fishermen close their baskets with **straw rope**.
  score: 0.74 (J 6)
- _Spiderman_ crossed the gorge on a **straw rope** as slippery as an _eel_.
  score: 0.74 (J 6)

## 1492 系 lineage
primitives: eyedropper, thread
components: Spiderman, drop
status: candidates
- A single _drop_ of blood would reveal _Spiderman's_ **lineage**, so he's careful where he bleeds.
  score: 1.00 (J 7)
- _Spiderman's_ **lineage** begins with one _drop_ of venom from a spider.
  score: 0.89 (J 7)
- _Spiderman_ can't trace his **lineage** without unmasking, so he tells people he's a _drop_ of everything.
  score: 0.74 (J 6)

## 1609 純 genuine
primitives: thread, earthworm
components: Spiderman, earthworm
status: candidates
- The **genuine** _Spiderman_ would never scream at an _earthworm_, so this one's a fake.
  score: 1.00 (J 7)
- A **genuine** hero rescues even an _earthworm_ from the pavement, and _Spiderman_ always does.
  score: 0.76 (J 6)
- _Spiderman_ offered the bird a **genuine** _earthworm_ in return for the stolen ring.
  score: 0.54 (J 5)

## 1627 糾 twist
primitives: thread, cornucopia
components: Spiderman, cornucopia
status: candidates
- With a **twist** of his wrist _Spiderman_ emptied the _cornucopia_ over the mayor.
  score: 0.76 (J 6)
- _Spiderman_ **twisted** his ankle tripping over the _cornucopia_ at the harvest festival.
  score: 0.67 (J 6)
- _Spiderman_ **twisted** the _cornucopia_ out of the Green Goblin's grip and the harvest went everywhere.
  score: 0.55 (J 5)

## 1652 素 elementary
primitives: grow up, thread
components: Spiderman, grow up
status: candidates
- **Elementary** school was hard for _Spiderman_, he couldn't wait to _grow up_ and get bitten.
  score: 0.76 (J 6)
- _Spiderman_ visits the **elementary** school and every child decides to _grow up_ and climb buildings.
  score: 0.74 (J 6)
- It's **elementary**, said _Spiderman_, crooks never _grow up_.
  score: 0.69 (J 6)

## 1662 績 exploits
primitives: thread, blame
components: Spiderman, blame
status: candidates
- The newspaper reports _Spiderman's_ **exploits** and then _blames_ him for the broken windows.
  score: 1.00 (J 7)
- For all his **exploits**, _Spiderman_ still gets the _blame_ when the milk runs out.
  score: 0.76 (J 6)
- _Spiderman_ never boasts of his **exploits**, and never dodges the _blame_ either.
  score: 0.67 (J 6)

## 1668 潔 undefiled
primitives: water, grow up, dagger, thread
components: Spiderman, water, grow up, dagger
status: candidates
- Only an **undefiled** youth can pull the _dagger_ from the _water_, so _Spiderman_ did it before he could _grow up_.
  score: 0.61 (J 6)
- _Spiderman_ washed the _dagger_ in holy _water_ until it was **undefiled**, then told the boy to _grow up_.
  score: 0.54 (J 5)
- _Spiderman_ kept the _water_ **undefiled** by plucking the _dagger_ out from above, and told the vandals to _grow up_.
  score: 0.43 (J 5)

## 1685 縫 sew
primitives: thread, walking legs, bushes, road
components: Spiderman/thread, walking legs, bushes, road
status: candidates
- My trousers needed **sewing** with strong _thread_ after my _walking legs_ took me off the _road_ and through the _bushes_.
  score: 0.61 (J 6)
- _Spiderman_ **sewed** the crooks' trousers together and left them in the _bushes_ by the _road_, _walking legs_ kicking.
  score: 0.54 (J 5)
- _Spiderman_ would rather swing than **sew**, when his _walking legs_ leave the _road_ for the _bushes_ something always rips.
  score: 0.43 (J 5)

## 1774 緯 horizontal
primitives: thread, locket
components: Spiderman, locket
status: candidates
- Mary Jane's _locket_ swings out **horizontal** when _Spiderman_ carries her across town.
  score: 0.91 (J 7)
- _Spiderman_ lay **horizontal** on the ceiling and watched the thief open the _locket_.
  score: 0.74 (J 6)
- _Spiderman_ ran **horizontal** along the skyscraper to snatch back the stolen _locket_.
  score: 0.67 (J 6)

## 1863 紋 family crest
primitives: thread, plaid
components: Spiderman, plaid
status: candidates
- _Spiderman_ has no **family crest**, so he had one stitched onto his costume in _plaid_.
  score: 0.74 (J 6)
- _Spiderman's_ Scottish cousin wears the spider **family crest** on a _plaid_ kilt.
  score: 0.67 (J 6)
- A spider on a _plaid_ background is the **family crest** _Spiderman_ would choose.
  score: 0.55 (J 5)

## 1891 絶 discontinue
primitives: thread, color
components: Spiderman, color
status: candidates
- They **discontinued** the black costume because _Spiderman_ only looks right in _color_.
  score: 0.91 (J 7)
- The comic was **discontinued** when printing _Spiderman_ in full _color_ got too expensive.
  score: 0.76 (J 6)
- _Spiderman_ **discontinued** the black-and-white photos once the newspaper started printing in _color_.
  score: 0.67 (J 6)

## 1895 紺 navy blue
primitives: thread, wicker basket
components: Spiderman, wicker basket
status: candidates
- _Spiderman_ carries his **navy blue** tights to the laundromat in a _wicker basket_, like anyone else.
  score: 0.99 (J 7)
- In the dark the police mistook a **navy blue** _wicker basket_ for _Spiderman_ and arrested it.
  score: 0.76 (J 6)
- Aunt May found something **navy blue** and red at the bottom of the _wicker basket_, and asked _Spiderman_ nothing.
  score: 0.61 (J 6)

## 1914 組 association
primitives: thread, shelf
components: Spiderman, shelf
status: candidates
- The Heroes' **Association** gave _Spiderman_ a trophy, and Aunt May cleared a _shelf_ for it.
  score: 1.00 (J 7)
- The neighborhood **association** keeps a _shelf_ of thank-you cards addressed to _Spiderman_.
  score: 0.61 (J 6)
- By **association**, everything on the same _shelf_ as the _Spiderman_ comics gets read first.
  score: 0.55 (J 5)

## 1929 繊 slender
primitives: thread, Thanksgiving, row
components: Spiderman, Thanksgiving, row
status: candidates
- After _Thanksgiving_ dinner even _Spiderman_ isn't **slender**, he sat in the back _row_ too full to move.
  score: 0.76 (J 6)
- In a _row_ of heroes at the _Thanksgiving_ parade, _Spiderman_ is the **slender** one.
  score: 0.76 (J 6)
- _Spiderman_ stays **slender** by skipping _Thanksgiving_ and patrolling every _row_ of shops instead.
  score: 0.76 (J 6)

## 1966 編 compilation
primitives: thread, door, scrapbook
components: Spiderman, door, scrapbook
status: candidates
- Aunt May keeps a **compilation** of _Spiderman_ clippings in a _scrapbook_ behind the kitchen _door_.
  score: 1.00 (J 7)
- _Spiderman_ slid a _scrapbook_ under her _door_, a **compilation** of every time he'd saved Mary Jane.
  score: 0.76 (J 6)
- The **compilation** of _Spiderman's_ greatest fights began as a _scrapbook_ pushed under a publisher's _door_.
  score: 0.76 (J 6)

## 1971 紙 paper
primitives: thread, family name
components: Spiderman, family name
status: candidates
- The **paper** offered a reward for _Spiderman's_ _family name_, and nobody ever claimed it.
  score: 1.00 (J 7)
- _Spiderman_ can't put his _family name_ on **paper**, so he signs with a little spider.
  score: 0.99 (J 7)
- On **paper** _Spiderman_ has no _family name_, no address and no tax bill.
  score: 0.76 (J 6)

## 2025 繭 cocoon
primitives: insect, flowers, thread, hood
components: Spiderman/thread, insect, flower, hood
status: candidates
- The _insect_ under the _flowers_ covers itself in _thread_ until the **cocoon** hides it like a _hood_.
  score: 0.99 (J 7)
- _Spiderman_ bundled the giant _insect_ into a **cocoon**, pulled a _hood_ over it and left _flowers_ on top.
  score: 0.74 (J 6)
- _Spiderman_ sleeps in a **cocoon** under the _flowers_, _hood_ up, safe from every _insect_ but one.
  score: 0.54 (J 5)

## 2102 緩 slacken
primitives: thread, migrating ducks
components: Spiderman, migrating ducks
status: candidates
- _Spiderman_ **slackened** his pace to let the _migrating ducks_ cross between the skyscrapers.
  score: 0.99 (J 7)
- The _migrating ducks_ never **slacken** speed, and _Spiderman_ got a beak in the ribs.
  score: 0.76 (J 6)
- _Spiderman_ **slackened** his web just in time for the _migrating ducks_ to fly through.
  score: 0.74 (J 6)

## 2114 綱 hawser
primitives: thread, Mount
components: Spiderman/thread, Mount
status: candidates
- A **hawser** thick enough to moor a ship to _Mount_ Fuji is a million _threads_ braided together.
  score: 0.82 (J 6)
- _Spiderman_ towed the ferry to safety with a **hawser** and moored it to _Mount_ Fuji.
  score: 0.76 (J 6)
- _Spiderman_ climbed _Mount_ Everest on a ship's **hawser**, because the usual stuff freezes.
  score: 0.76 (J 6)
