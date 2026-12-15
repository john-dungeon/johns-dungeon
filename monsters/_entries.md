name: Agony
id: agony
size: Large
type: Monstrosity (Welterbeast)
alignment: Chaotic Evil
ac: 15
hp: 147 (14d10 + 70)
speed: 40 ft.
str: 23
dex: 13
con: 21
int: 10
wis: 9
cha: 15
saves: Con, Wis, Cha
skills: Athletics +9, Intimidation +8
resistances: Psychic
immunities: Necrotic, Poison; Charmed, Exhaustion, Frightened, Poisoned
senses: Darkvision 300 ft.
languages: Abyssal; telepathy 300 ft. (only with other welterbeasts)
cr: 8
settings: Orobis
tags: Area[Cylinder, Emanation], Condition[Frightened, Poisoned], Damage[Necrotic, Psychic, Slashing], Debuff, Forced Movement, Saving Throw[Constitution, Dexterity, Strength, Wisdom]
flavor: **Agony** is the manifestation of human suffering, born of one man's despair and his ultimate sacrifice in a futile attempt to become something greater than he is. If left to its own devices, it will certainly go on to share, or rather inflict, its suffering upon thousands of others.

traits:
- trait_1: Aura of Affliction
  description: *Constitution Saving Throw:* DC 16, any creature that starts its turn in a 10-foot Emanation originating from Agony. *Failure:* 9 (2d8) Necrotic damage, and the target has Disadvantage on D20 Tests until the start of its next turn.
- trait_2: Legendary Resistance (3/Day)
  description: If Agony fails a saving throw, it can choose to succeed instead.
- trait_3: Pain Sense
  description: Agony has Advantage on attack rolls against any creature that is Bloodied.

  In addition, Agony always knows the location of any Bloodied creature within 300 feet of it, but only while the two of them are on the same plane of existence. A Bloodied creature can't become hidden from Agony, and if it has the Invisible condition, it gains no benefit from that condition against Agony.

actions:
- action_1: Multiattack
  description: Agony makes two attacks, using Sanguine Sword or Torment Spike in any combination.
- action_2: Sanguine Sword
  description: *Melee Attack Roll:* +9, reach 10 ft. *Hit:* 13 (2d6 + 6) Slashing damage plus 11 (2d10) Necrotic damage, and the target has the Poisoned condition until the start of Agony's next turn. While Poisoned, the target can't regain Hit Points.
- action_3: Torment Spike
  description: *Ranged Attack Roll:* +9, range 150 ft. *Hit:* 24 (4d8 + 6) Psychic damage, and the target has the Frightened condition until the start of Agony's next turn.

bonus_actions:
- bonus_action_1: Mark of the Scourge (3/Day)
  description: *Wisdom Saving Throw:* DC 16, one creature Agony can see within 60 feet. *Failure:* The target has Vulnerability to Necrotic and Psychic damage until Agony loses Concentration (as if concentrating on a spell).

intro_charged_actions: *At the end of each of its turns, Agony can take one of the following actions.*
charged_actions:
- charged_action_1: Graveyard of Blades
  description: Agony summons a rain of crimson swords at three different points it can see within 120 feet. *Dexterity Saving Throw (start of Agony's next turn):* DC 16, each creature in a 15-foot-radius, 60-foot-high Cylinder centered on each point. *Failure:* 42 (12d6) Necrotic damage. *Success:* Half damage. A creature in the area of more than one Cylinder is affected only once.
- charged_action_2: Penance
  description: Agony stabs its own sword through its chest to unleash a wave of pure agony from its body. *Constitution Saving Throw (start of Agony's next turn):* DC 16, each creature in a 150-foot Emanation originating from Agony. *Failure:* 78 (12d12) Necrotic damage. *Success:* Half damage. *Failure or Success:* Agony dies.

intro_legendary_actions: *Legendary Action Uses: 3. Immediately after another creature's turn, Agony can expend a use to take one of the following actions. Agony regains all expended uses at the start of each of its turns.*
legendary_actions:
- legendary_action_1: Chains of Punishment
  description: *Strength Saving Throw:* DC 16, up to three creatures within 30 feet. *Failure:* 10 (3d6) Necrotic damage, and the target is pulled straight toward Agony to the nearest unoccupied space within 5 feet of it. *Success:* Half damage, and the target is pulled only up to 15 feet.
- legendary_action_2: Lunge
  description: Agony moves up to half its Speed, and it makes one Sanguine Sword attack.
  
---

name: Anxiety
id: anxiety
size: Large
type: Monstrosity (Welterbeast)
alignment: Chaotic Evil
ac: 15
hp: 102 (12d10 + 36)
speed: 5 ft., Fly 20 ft. (hover)
str: 14
dex: 8
con: 16
int: 10
wis: 17
cha: 5
immunities: Poison, Psychic; Charmed, Exhaustion, Frightened, Poisoned
senses: Darkvision 120 ft.
languages: Abyssal; telepathy 120 ft. (only with other welterbeasts)
cr: 5
settings: Orobis
tags: Condition[Frightened], Damage[Psychic], Saving Throw[Wisdom]
flavor: Welterbeasts are anomalous creatures that embody negative emotions, spawning from the ruins of lost civilizations and flocking to sites of immense suffering. It was once said that the sight of them would spell the end of times, but now hordes of them roam the lands. They march tirelessly, devouring anything in their path, perhaps to prepare Orobis for a new aeon.

traits:
- trait_1: Fear Sense
  description: The welterbeast has Advantage on attack rolls against any creature with the Frightened condition.

  In addition, the welterbeast always knows the location of any Frightened creature within 120 feet of it, but only while the two of them are on the same plane of existence. A Frightened creature can't become hidden from the welterbeast, and if it has the Invisible condition, it gains no benefit from that condition against the welterbeast.

actions:
- action_1: Multiattack
  description: The welterbeast makes two Dread Burst attacks. It can replace one attack with a use of Insidious Dread.
- action_2: Dread Burst
  description: *Melee or Ranged Attack Roll:* +6, reach 5 ft. or range 120 ft. *Hit:* 17 (4d6 + 3) Psychic damage, and the target has the Frightened condition until the end of its next turn.
- action_3: Insidious Dread
  description: *Wisdom Saving Throw:* DC 14, one creature the welterbeast can see within 60 feet. *Failure:* The target has the Frightened condition. At the end of each of its turns, the target takes 5 (1d10) Psychic damage and repeats the save, ending the effect on itself on a success. After 1 minute, it succeeds automatically. *Success:* The target is immune to this welterbeast's Insidious Dread for 24 hours.

---

name: Atar the Elder Skith
id: atar
size: Gargantuan
type: Monstrosity (Skith)
alignment: Unaligned
ac: 14
hp: 101 (7d20 + 28)
speed: 50 ft., Climb 50 ft., Swim 50 ft.
str: 25
dex: 13
con: 19
int: 3
wis: 14
cha: 9
saves: Str, Con, Wis
skills: Perception +5
resistances: Poison
immunities: Cold, Fire; Charmed, Frightened
senses: Blindsight 60 ft., Darkvision 120 ft.
languages: None
cr: 9
settings: Big Blue
tags: Area[Cone, Emanation, Line], Condition[Grappled, Poisoned, Prone], Damage[Bludgeoning, Fire, Piercing], Forced Movement, Light[Bright Light, Dim Light], Revival, Saving Throw[Constitution, Dexterity, Strength], Summon
flavor: Born in the depths of a submarine volcano, **Atar the Elder Skith** is an enormous scorpion-like leviathan that can harness the power of primordial fire, shooting flaming beams out of her eyes and wielding a stinger that melts through steel. As a mature leviathan, Atar is also the broodmother of a massive army of skiths. They rip through the oceans like a swarm of locusts, and thus, they must remain itinerant or risk famine.

traits:
- trait_1: Amphibious
  description: Atar can breathe air and water.
- trait_2: Fire Aura (Awakened only)
  description: At the end of each of Atar's turns, each creature in a 15-foot Emanation originating from Atar takes 7 (2d6) Fire damage. Creatures and flammable objects in the Emanation start burning.

  This trait doesn't function while Atar is completely underwater.
- trait_3: Illumination
  description: Atar sheds Bright Light in a 30-foot radius and Dim Light for an additional 30 feet.
- trait_4: Legendary Awakening (1/Day)
  description: When Atar is reduced to 0 Hit Points or dies, she can regain all her Hit Points and enter an Awakened state that lasts for 8 hours. The Awakened state grants Atar access to new abilities in her stat block.
- trait_5: Legendary Resistance (3/Day, or 4/Day in Lair)
  description: If Atar fails a saving throw, she can choose to succeed instead.

actions:
- action_1: Multiattack
  description: Atar makes two attacks, using Hellfire Pincer or Flaming Ray in any combination, and one Inferno Stinger attack.
- action_2: Hellfire Pincer
  description: *Melee Attack Roll:* +11, reach 10 ft. *Hit:* 11 (1d8 + 7) Bludgeoning damage plus 11 (2d10) Fire damage. If the target is a Huge or smaller creature, it has the Grappled condition (escape DC 17) from one of two claws.
- action_3: Flaming Ray
  description: *Ranged Attack Roll:* +11, range 120 ft. *Hit:* 21 (4d6 + 7) Fire damage.
- action_4: Inferno Stinger
  description: *Melee Attack Roll:* +11 (with Advantage if the target is Grappled by Atar), reach 15 ft. *Hit:* 20 (2d12 + 7) Piercing damage plus 11 (2d10) Fire damage.
- action_5: Deadly Leap (Awakened only)
  description: Atar spends 10 feet of movement to jump to a space within 30 feet that contains one or more Gargantuan or smaller creatures. *Dexterity Saving Throw:* DC 19, each creature in Atar's destination space. *Failure:* 19 (3d12) Bludgeoning damage plus 19 (3d12) Fire damage, and the target has the Prone condition. *Success:* Half damage, and the target is pushed to the nearest unoccupied space outside of Atar's space.

bonus_actions:
- bonus_action_1: Leap
  description: Atar jumps up to 30 feet by spending 10 feet of movement.

intro_charged_actions: *At the end of each of her turns, Atar can take one of the following actions.*
charged_actions:
- charged_action_1: Leviathan Slam
  description: *Strength Saving Throw (start of Atar's next turn):* DC 19, each creature Grappled by Atar. *Failure:* 42 (12d6) Bludgeoning damage. *Success:* Half damage. *Failure or Success:* The target has the Prone condition.
- charged_action_2: Sweeping Inferno (Awakened only)
  description: Atar fires a concentrated beam of fire from her eyes, maintaining it until the start of her next turn, then sweeps it across a large area. Until the start of her next turn, Atar can't make Flaming Ray attacks. *Dexterity Saving Throw (immediately):* DC 16, each creature in a 120-foot-long, 5-foot-wide Line. *Failure:* 35 (10d6) Fire damage. *Success:* Half damage.

  *Dexterity Saving Throw (start of Atar's next turn):* DC 16, each creature in a 120-foot Cone (one edge must overlap the initial Line). *Failure:* 28 (8d6) Fire damage. *Success:* Half damage.

intro_legendary_actions: *Legendary Action Uses: 3 (4 in Lair). Immediately after another creature's turn, Atar can expend a use to take one of the following actions. Atar regains all expended uses at the start of each of her turns.*
legendary_actions:
- legendary_action_1: Ember Strike
  description: Atar makes one Hellfire Pincer or Flaming Ray attack.
- legendary_action_2: Skith Skyfall (Awakened only)
  description: Atar uses Deadly Leap without spending movement. Atar can't take this action again until the start of her next turn.
- legendary_action_3: Summon Hatchling (Awakened only)
  description: Atar launches an egg to an unoccupied space within 30 feet of her, causing one **[[monsters:hellfire-skith|Hellfire Skith]]** to appear in that space. The skith rolls its own Initiative, but it doesn't act until the next round. Atar can't take this action again until the start of her next turn.

  A maximum of three **[[monsters:hellfire-skith|Hellfire Skiths]]** summoned in this way can be active at a time; Atar can't take this action again until one of the three dies. When Atar dies, any skith summoned in this way also dies.

intro_regional_effects: The region containing Atar's lair is warped by her presence, creating the following effects:
regional_effects:
- regional_effect_1: Burning Heat
  description: The area within 1 mile of the lair is an area of extreme heat. A burning creature or object takes an additional 1d4 Fire damage at the start of each of its turns. Creatures and objects don't gain Resistance to Fire damage from being underwater.
- regional_effect_2: Foul Water
  description: Water sources within 1 mile of the lair are supernaturally fouled. Creatures other than Atar and her allies that drink such water must succeed on a DC 15 Constitution saving throw or have the Poisoned condition for 1 hour.
outro_regional_effects: If Atar dies or moves her lair elsewhere, these effects end immediately.

---

name: Autonomous Mech
id: autonomous-mech
size: Medium
type: Construct
alignment: Unaligned
ac: equals the AC offered by the augmented armor 
hp: 67 (9d8 + 27)
speed: 30 ft.
str: 18
dex: 14
con: 17
int: 4
wis: 10
cha: 6
skills: Athletics +6
immunities: Poison, Psychic; Charmed, Exhaustion, Frightened, Poisoned
languages: Understands the languages you know
cr: 4
tags: Condition[Prone], Damage[Force]

traits:
- trait_1: Bound
  description: The mech is magically bound to the [[items:autonomous-mech-core|Autonomous Mech Core]] that created it, as well as the creature attuned to the augmented armor; that creature is considered the mech's pilot. While the mech and pilot are on the same plane of existence, the pilot can telepathically call the mech to travel to it, and the mech knows the distance and direction to the pilot.
- trait_2: Integrated Protection
  description: The mech is considered to be wearing the augmented armor, which can't be removed from it.
- trait_3: Magic Resistance
  description: The mech has Advantage on saving throws against spells and other magical effects.
- trait_4: Spell Immunity
  description: The mech is immune to the *Heat Metal* spell.

actions:
- action_1: Multiattack
  description: The mech makes two Force Slam attacks.
- action_2: Force Slam
  description: *Melee Attack Roll:* +6, reach 5 ft. *Hit:* 11 (2d6 + 4) Force damage. If the target is a Medium or smaller creature, it has the Prone condition.

reactions:
- reaction_1: Bodily Interception
  description: *Trigger:* A creature the mech can see within 15 feet of itself is targeted by an attack roll. *Response:* The mech moves up to half its Speed without provoking Opportunity Attacks toward the triggering attack's target. If it ends its movement within 5 feet of the target and within the reach or range of the attack, the mech can become the target of the attack roll instead.

---

name: Bird of Disaster
id: bird-of-disaster
size: Gargantuan
type: Fiend (Yaoguai)
alignment: Chaotic Evil
ac: 16
hp: 262 (15d20 + 105)
speed: 40 ft., Climb 40 ft., Fly 80 ft.
str: 26
dex: 14
con: 24
int: 6
wis: 22
cha: 15
saves: Con, Int, Wis
skills: Medicine +14, Perception +10
immunities: Fire, Necrotic, Poison; Charmed, Exhaustion, Frightened, Poisoned
senses: Blindsight 120 ft., Darkvision 300 ft.
languages: Understands Common but can't speak; telepathy 120 ft.
cr: 12
settings: Jingyu City
tags: Area[Cone, Cylinder, Emanation, Line], Condition[Blinded, Prone, Restrained, Stunned], Damage[Bludgeoning, Fire, Necrotic, Piercing, Slashing, Thunder], Debuff, Forced Movement, Saving Throw[Strength, Dexterity, Constitution], Summon, Teleportation, Tribute
flavor: The **Bird of Disaster**, also known as the "Beast that Defiles the Heavens", is an eldritch monstrosity created by **[[monsters:kamsa|Kamsa the Hermit]]**. It was born when Kamsa fused a mutant blood-gu parasite with a greedy man named Feng, compelling him to devour others until his biomass and demonic energy reached critical mass, triggering an agonizing transformation from a Humanoid to a King-class Yaoguai.

traits:
- trait_1: Demonic Servant
  description: The bird is always under the effect of the *Dominate Monster* spell from **[[monsters:kamsa|Kamsa the Hermit]]**, ignoring the bird's Immunity to the Charmed condition.
- trait_2: Legendary Resistance (3/Day)
  description: If the bird fails a saving throw, it can choose to succeed instead.
- trait_3: Magic Resistance
  description: The bird has Advantage on saving throws against spells and other magical effects.

actions:
- action_1: Multiattack
  description: The bird makes three Eldritch Rend attacks. It can replace one attack with a use of (A) Abyssal Maw or (B) Hellfire Breath.
- action_2: Eldritch Rend
  description: *Melee Attack Roll:* +12, reach 30 ft. *Hit:* 21 (3d8 + 8) Necrotic damage. If the target is a creature, it is cursed for 1 minute. While cursed, the target regains only half as many Hit Points whenever an effect restores Hit Points to it. A cursed target can make a DC 15 Wisdom saving throw at the end of each of its turns, ending the curse on itself on a success.
- action_3: Abyssal Maw
  description: *Dexterity Saving Throw:* DC 20, one Large or smaller creature within 10 feet of the bird. *Failure:* The target is swallowed. A swallowed creature has the Blinded and Restrained conditions and can't teleport, it has Total Cover against attacks and other effects outside the bird, and it takes 28 (8d6) Necrotic damage at the start of each of the bird's turns. The bird can have up to three creatures swallowed at a time.

  If the bird takes 20 damage or more on a single turn from a creature inside it, the bird must succeed on a DC 20 Constitution saving throw at the end of that turn or regurgitate all swallowed creatures, each of which falls in a space within 10 feet of the bird and has the Prone condition. If the bird dies, any swallowed creature no longer has the Restrained condition and can escape from the corpse using 20 feet of movement, exiting Prone.
- action_4: Hellfire Breath (Recharge 5–6)
  description: *Dexterity Saving Throw:* DC 19, each creature in a 60-foot Cone. *Failure:* 24 (7d6) Fire damage plus 24 (7d6) Necrotic damage. *Success:* Half damage.

intro_charged_actions: *At the end of each of its turns, the bird can take one of the following actions.*
charged_actions:
- charged_action_1: Hurricane Demon Rush
  description: The bird prepares to rush at three different points it can see within 120 feet. *Dexterity Saving Throw (start of the bird's next turn):* DC 20, each creature in a 200-foot-long, 25-foot-wide Line originating from each point. *Failure:* 21 (6d6) Slashing damage and 21 (6d6) Thunder damage. *Success:* Half damage. *Failure or Success:* The bird teleports to the originating point of a Line and moves to the other end of the Line; the bird repeats this sequence for each Line. A creature in the area of more than one Line is affected only once.
- charged_action_2: Heaven-Defiling Descent
  description: The bird chooses a point on the ground it can see within 160 feet, and it flies up to 1,000 feet straight up without provoking Opportunity Attacks. At the start of the bird's next turn, it immediately descends to the point. *Dexterity Saving Throw (start of bird's next turn when it lands):* DC 20, each creature in a 60-foot Emanation originating from the bird. *Failure:* 78 (12d12) Bludgeoning damage and the target has the Stunned condition until the end of its next turn. *Success:* Half damage only. *Failure or Success:* The target has the Prone condition.
- charged_action_3: Swordfeather Storm
  description: The bird unleashes a rain of its sword-like feathers at three different points it can see within 120 feet. *Dexterity Saving Throw (start of the bird's next turn):* DC 20, each creature in a 15-foot-radius, 60-foot-high Cylinder centered on each point. *Failure:* 56 (16d6) Piercing damage. *Success:* Half damage. A creature in the area of more than one Cylinder is affected only once.

intro_legendary_actions: *Legendary Action Uses: 3. Immediately after another creature's turn, the bird can expend a use to take one of the following actions. The bird regains all expended uses at the start of each of its turns.*
legendary_actions:
- legendary_action_1: Pounce
  description: The bird moves up to half its Speed, and it makes one Eldritch Rend attack.
- legendary_action_2: Step of the Wind
  description: The bird teleports to an unoccupied space it can see within 80 feet. *Strength Saving Throw:* DC 20, each creature within 30 feet of the space the bird left. *Failure:* 16 (3d10) Thunder damage, and the target is pulled straight toward the space the bird left, ending in an unoccupied space as close to the bird's former space as possible. *Success:* Half damage only. *Failure or Success:* The bird can't take this action again until the start of its next turn.
- legendary_action_3: Summon Fledgling
  description: The bird launches a Medium egg to an unoccupied space within 30 feet of it. The bird can't take this action again until the start of its next turn.

  The egg occupies its space and has AC 15, HP 20, Immunity to Fire, Necrotic, Poison, and Psychic damage, and Vulnerability to Thunder damage. Reducing the egg to 0 Hit Points destroys it. If the egg isn't destroyed at the start of turn 1 round from when it was created (or 6 seconds), it hatches, causing a creature to appear in its space. To determine the creature that appears, roll 1d4. 1: **[[monsters:greedy-bird|Greedy Bird]]**, 2: **[[monsters:hungry-bird|Hungry Bird]]**, 3–4: **[[monsters:violent-bird|Violent Bird]]**. The creature rolls its own Initiative, but it doesn't act until the next round.

  A maximum of three creatures summoned in this way can be active at a time; attempting to summon a fourth fails; the bird can't take this action again until one of the three dies. When the bird dies, any creature summoned in this way also dies.
  
---

name: Blue Slime
id: blue-slime
size: Small
type: Ooze
alignment: Unaligned
ac: 8
hp: 13 (2d6 + 6)
speed: 30 ft., Swim 30 ft.
str: 12
dex: 6
con: 16
int: 1
wis: 6
cha: 2
vulnerabilities: Fire
resistances: Acid, Bludgeoning
immunities: Blinded, Charmed, Deafened, Exhaustion, Frightened, Grappled, Prone, Restrained
senses: Blindsight 60 ft.
languages: None
cr: 0.125
settings: Erisia
tags: Buff, Damage[Bludgeoning], Forced Movement
flavor: Unlike other slimes, **Blue Slimes** bounce instead of crawl, making them significantly faster. Many find this bouncy nature cute, but for the slimes themselves, it is a means of survival. They typically live on mountains and hills where they can leap off cliffs and roll down inclines at breakneck speeds, fleeing from threats in pathetic but effective fashion.

traits:
- trait_1: Amorphous
  description: The slime can move through a space as narrow as 1 inch without expending extra movement to do so.
- trait_2: Bouncy Form
  description: When the slime falls, it takes no damage from the fall.

  When an attacker hits the slime with a melee attack roll, the slime is pushed 10 feet away from the attacker.
- trait_3: Pack Tactics
  description: The slime has Advantage on an attack roll against a creature if at least one of the slime's allies is within 5 feet of the creature and the ally doesn't have the Incapacitated condition.
- trait_4: Standing Leap
  description: The slime's Long Jump is up to 20 feet and its High Jump is up to 10 feet with or without a running start.

actions:
- action_1: Bouncy Pseudopod
  description: *Melee Attack Roll:* +3, reach 5 ft. *Hit:* 3 (1d4 + 1) Bludgeoning damage. If the target is Medium or larger, the slime is pushed 5 feet away from the target.

---

name: Brown Streak
id: brown-streak
size: Huge
type: Beast
alignment: Unaligned
ac: 14
hp: 76 (9d12 + 18)
speed: 5 ft., Swim 80 ft.
str: 19
dex: 16
con: 15
int: 2
wis: 17
cha: 7
skills: Perception +5
senses: Blindsight 30 ft., Darkvision 60 ft.
languages: None
cr: 4
settings: Big Blue
tags: Condition[Stunned], Damage[Bludgeoning, Piercing, Poison], Light[Bright Light, Dim Light], Saving Throw[Constitution], Tribute
flavor: The **Brown Streak** is a legendary **[[monsters:lumaray|Lumaray]]**, known mainly for its distinctly dull brown color, unlike the vibrant blues and greens of other lumarays. As if to compensate for its unfortunate moniker and sorry appearance, it boasts impressive size and frightening speed, which have earned it a place in the harrowing tales of sailors.

traits:
- trait_1: Agile Movement
  description: Opportunity Attacks have Disadvantage against the ray.
- trait_2: Illumination
  description: The ray sheds Bright Light in a 20-foot radius and Dim Light for an additional 20 feet.
- trait_3: Water Breathing
  description: The ray can breathe only underwater.

actions:
- action_1: Multiattack
  description: The ray makes two Sting attacks.
- action_2: Sting
  description: *Melee Attack Roll:* +6, reach 5 ft. *Hit:* 11 (2d6 + 4) Piercing damage plus 5 (1d10) Poison damage.
- action_3: Ram
  description: *Melee Attack Roll:* +6, reach 5 ft. *Hit:* 21 (4d8 + 4) Bludgeoning damage, and the ray takes 3 (1d6) Bludgeoning damage. If the ray moved 20+ feet straight toward the target immediately before the hit, the target must succeed on a DC 14 Constitution saving throw or have the Stunned condition until the end of its next turn.

---

name: Giant Smoldering Rat
id: giant-smoldering-rat
size: Huge
type: Beast
alignment: Unaligned
ac: 11 + the spell's level 
hp: 50 + 10 for each spell level above 4
speed: 40 ft., Climb 40 ft.
str: 18
dex: 16
con: 17
int: 4
wis: 14
cha: 5
resistances: Cold (Frostfire only), Fire (Hellfire only), Necrotic (Soulfire only), Poison
immunities: Charmed, Frightened, Poisoned
senses: Darkvision 60 ft.
languages: Understands the languages you know
cr: None
tags: Area[Emanation], Buff, Damage[Cold, Fire, Necrotic, Piercing], Debuff

traits:
- trait_1: Fire Aura
  description: At the end of each of the rat's turns, each creature (other than you) in a 5-foot Emanation originating from the rat takes 1d10 Cold (Frostfire only), Fire (Hellfire only), or Necrotic (Soulfire only) damage.
- trait_2: Pack Tactics
  description: The rat has Advantage on an attack roll against a creature if at least one of the rat's allies is within 5 feet of the creature and the ally doesn't have the Incapacitated condition.

actions:
- action_1: Multiattack
  description: The rat makes a number of Bite attacks equal to half this spell's level (round down).
- action_2: Bite
  description: *Melee Attack Roll:* Bonus equals your spell attack modifier, reach 5 ft. *Hit:* 1d4 + 4 + the spell's level Piercing damage plus 1d4 Cold (Frostfire only), Fire (Hellfire only), or Necrotic (Soulfire only) damage. The target also suffers one of the following effects, based on the rat's chosen type of fire:

  **Frostfire.** The target's Speed is reduced by 10 feet until the start of the rat's next turn.

  **Hellfire.** The target takes an extra 1d4 Fire damage, and the attack ignores Resistance to Fire damage.

  **Soulfire.** The target can't regain Hit Points until the start of the rat's next turn.

---

name: Greedy Bird
id: greedy-bird
size: Large
type: Fiend (Yaoguai)
alignment: Chaotic Evil
ac: 17
hp: 95 (10d10 + 40)
speed: 30 ft., Fly 50 ft.
str: 21
dex: 14
con: 19
int: 8
wis: 12
cha: 5
skills: Athletics +8
resistances: Fire, Necrotic, Poison
immunities: Poisoned
senses: Darkvision 120 ft.
languages: Understands Common but can't speak
cr: 5
settings: Jingyu City
tags: Condition[Grappled], Damage[Acid, Necrotic], Saving Throw[Strength]
flavor: The **[[monsters:bird-of-disaster|Bird of Disaster]]** is accompanied by a flock of its own brood, hatched out of grotesque eggs formed from chunks of its own flesh. Inheriting their father's worst traits, the flock ravages the land and people without restraint alongside the **[[monsters:bird-of-disaster|Bird of Disaster]]**.

traits:
- trait_1: Abduct
  description: The bird needn't spend extra movement to move a creature it is grappling.
- trait_2: Demonic Servant
  description: The bird is always under the effect of the *Dominate Monster* spell from the **[[monsters:bird-of-disaster|Bird of Disaster]]**.

actions:
- action_1: Multiattack
  description: The bird makes two attacks, using Tentacle Maw or Chew in any combination.
- action_2: Tentacle Maw
  description: *Melee Attack Roll:* +8, reach 5 ft. *Hit:* 14 (2d8 + 5) Necrotic damage, and the target has the Grappled condition (escape DC 18) from one of three tentacles.
- action_3: Chew
  description: *Strength Saving Throw:* DC 16, one creature Grappled by the bird. *Failure:* 10 (3d6) Acid damage and 10 (3d6) Necrotic damage. *Success:* Half damage.

---

name: Haze
id: haze
size: Large
type: Fiend (Demon), Giant
alignment: "Lawful Good"
ac: 18
hp: 172 (15d10 + 90)
speed: 40 ft.
str: 30
dex: 14
con: 23
int: 21
wis: 8
cha: 18
saves: Str, Con, Wis
skills: Athletics +15, Intimidation +9, Investigation +10, Sleight of Hand +12, Survival +4
immunities: Cold, Fire, Poison; Poisoned
gear: Bag of Holding, +3 Maul, Enspelled Glaive (*Conjure Minor Elementals*), Flame Tongue Shortsword, Enspelled Plate Armor (*Shield*), Scimitar of Speed
senses: Blindsight 30 ft.
languages: Common
cr: 16
settings: Jingyu City
tags: Buff, Condition[Prone], Damage[Bludgeoning, Cold, Fire, Piercing, Slashing], Debuff, Healing, Saving Throw[Strength, Dexterity, Constitution], Summon, Teleportation, Tribute
flavor: **Haze**, the Divine Sword Thief of Ganglin, is Jingyu City's greediest man, lusting after both wealth and power. He will dive headlong into life-threatening situations for a few coins or the mere prospect of obtaining loot, and he will spend every waking moment of his life theorizing how to perform the most optimal set of moves in a battle. After being arrested following an attempt to sell drugs to high schoolers, a fateful encounter led him down a demonic Dao, and he embraced it wholeheartedly.

traits:
- trait_1: Action Surge (1/Day)
  description: On his turn, Haze can take one additional action; he can't use Spellcasting more than once in a turn. Immediately before or after taking this action, Haze can teleport up to 30 feet to an unoccupied space he can see.
- trait_2: Legendary Resistance (2/Day)
  description: If Haze fails a saving throw, he can choose to succeed instead.
- trait_3: Magic Resistance
  description: Haze has Advantage on saving throws against spells and other magical effects.

actions:
- action_1: Multiattack
  description: Haze makes three attacks, using his weapons in any combination. He can replace one attack with a use of (A) Sword Thief's Touch or (B) Spellcasting to cast one spell.
- action_2: +3 Maul
  description: *Melee Attack Roll:* +18, reach 10 ft. *Hit:* 20 (2d6 + 13) Bludgeoning damage, 5 (1d10) Fire damage, and 3 (1d6) Cold damage. The target must succeed on a DC 23 Constitution saving throw or have the Prone condition.
- action_3: Enspelled Glaive
  description: *Melee Attack Roll:* +15, reach 15 ft. *Hit:* 15 (1d10 + 10) Slashing damage, 5 (1d10) Fire damage, and 3 (1d6) Cold damage. *Miss:* The target takes 10 Slashing damage.
- action_4: Flame Tongue Shortsword
  description: *Melee Attack Roll:* +15, reach 10 ft. *Hit:* 13 (1d6 + 10) Piercing damage, 12 (2d6 + 1d10) Fire damage, and 3 (1d6) Cold damage. Haze has Advantage on his next attack roll against the target before the end of the current turn.
- action_5: Scimitar of Speed
  description: *Melee Attack Roll:* +17, reach 10 ft. *Hit:* 15 (1d6 + 12) Slashing damage, 5 (1d10) Fire damage, and 3 (1d6) Cold damage. Immediately after the hit, Haze can make one extra Flame Tongue Shortsword attack. Haze can make this extra attack only once per turn on his turn.
- action_6: Sword Thief's Touch
  description: *Strength or Dexterity Saving Throw (target's choice):* DC 23, one creature Haze can see within 10 feet. *Failure:* Haze takes one weapon carried by the target and can immediately put it in his Bag of Holding.
- action_7: Spellcasting
  description: Haze casts one of the following spells, requiring no Material components and using Intelligence as the spellcasting ability (spell save DC 18):
  
**At Will:** *Detect Magic*, *Detect Thoughts*, *Dispel Magic*, *Invisibility*, *Prestidigitation*

**1/Day Each:** *Dimension Door*, *Fireball* (level 4 version), *Lightning Bolt* (level 4 version)

**6/Day:** *Conjure Minor Elementals* (using the Enspelled Glaive)
- action_8: Origin Soul-Devouring Art
  description: Haze devours the soul of a creature that has died within the last hour. He regains Hit Points equal to ten times the target's level or Challenge Rating. In addition, if the target has a higher level or Challenge Rating than Haze, he may grow stronger, gaining new abilities and increasing his Challenge Rating at the DM's discretion.

bonus_actions:
- bonus_action_1: Quick Attack
  description: Haze makes one Scimitar of Speed attack.
- bonus_action_2: Second Wind (2/Day)
  description: Haze regains 21 (1d10 + 16) Hit Points and can move up to his Speed without provoking Opportunity Attacks.

reactions:
- reaction_1: Enspelled Protection (6/Day)
  description: Haze casts *Shield* using the Enspelled Plate Armor in response to the spell's trigger, using the same spellcasting ability as Spellcasting.
- reaction_2: Defensive Sorcery (3/Day)
  description: Haze casts *Counterspell* in response to the spell's trigger, using the same spellcasting ability as Spellcasting.
- reaction_3: Polearm Sentinel
  description: *Trigger:* A creature Haze can see moves into a space within 15 feet of him while he is holding the Enspelled Glaive. *Response:* Haze makes one Enspelled Glaive attack against the triggering creature. On a hit, the creature's Speed becomes 0 until the end of the current turn.

intro_legendary_actions: *Legendary Action Uses: 3. Immediately after another creature's turn, Haze can expend a use to take one of the following actions. Haze regains all expended uses at the start of each of his turns.*
legendary_actions:
- legendary_action_1: Strike
  description: Haze makes one attack using one of his weapons.
- legendary_action_2: Tactical Retreat
  description: Haze teleports to an unoccupied space he can see within 30 feet.

---

name: Hellfire Skith
id: hellfire-skith
size: Medium
type: Monstrosity (Skith)
alignment: Unaligned
ac: 16
hp: 52 (7d8 + 21)
speed: 30 ft., Climb 30 ft., Swim 30 ft.
str: 17
dex: 16
con: 17
int: 3
wis: 12
cha: 7
resistances: Cold, Poison
immunities: Fire; Charmed
senses: Darkvision 60 ft.
languages: None
cr: 3
settings: Big Blue
tags: Buff, Condition[Grappled], Damage[Bludgeoning, Fire, Piercing], Light[Bright Light, Dim Light]
flavor: Skiths are scorpion-like sea monsters that scurry within dark spaces beneath the Big Blue. They live in swarms, usually originating from one or more skith queens, who are their mothers. Their hard shells make them tricky for many weapons to pierce, but the chinks in their armor yield to vulnerable flesh.

traits:
- trait_1: Amphibious
  description: The skith can breathe air and water.
- trait_2: Illumination
  description: The skith sheds Bright Light in a 15-foot radius and Dim Light for an additional 15 feet.

actions:
- action_1: Multiattack
  description: The skith makes two attacks, using Hellfire Pincer or Hellfire Stinger in any combination.
- action_2: Hellfire Pincer
  description: *Melee Attack Roll:* +5, reach 5 ft. *Hit:* 7 (1d8 + 3) Bludgeoning damage plus 4 (1d8) Fire damage. If the target is a Medium or smaller creature, it has the Grappled condition (escape DC 13) from one of two claws. A Grappled target takes 4 (1d8) Fire damage at the start of each of its turns.
- action_3: Hellfire Stinger
  description: *Melee Attack Roll:* +5 (with Advantage if the target is Grappled by the skith), reach 10 ft. *Hit:* 9 (1d12 + 3) Piercing damage plus 4 (1d8) Fire damage.

---

name: Hungry Bird
id: hungry-bird
size: Huge
type: Fiend (Yaoguai)
alignment: Chaotic Evil
ac: 13
hp: 121 (9d12 + 63)
speed: 30 ft., Fly 10 ft.
str: 21
dex: 6
con: 24
int: 8
wis: 12
cha: 5
resistances: Fire, Necrotic
immunities: Poison; Poisoned
senses: Darkvision 120 ft.
languages: Understands Common but can't speak
cr: 6
settings: Jingyu City
tags: Area[Cone], Condition[Blinded, Grappled, Prone, Restrained], Damage[Bludgeoning, Necrotic, Poison], Debuff, Healing, Saving Throw[Strength, Constitution]
flavor: The **[[monsters:bird-of-disaster|Bird of Disaster]]** is accompanied by a flock of its own brood, hatched out of grotesque eggs formed from chunks of its own flesh. Inheriting their father's worst traits, the flock ravages the land and people without restraint alongside the **[[monsters:bird-of-disaster|Bird of Disaster]]**.

traits:
- trait_1: Demonic Servant
  description: The bird is always under the effect of the *Dominate Monster* spell from the **[[monsters:bird-of-disaster|Bird of Disaster]]**.
- trait_2: Magic Resistance
  description: The bird has Advantage on saving throws against spells and other magical effects.
- trait_3: Regeneration
  description: The bird regains 10 Hit Points at the start of each of its turns if it has at least 1 Hit Point. If the bird takes Radiant damage or damage from a [[items:cold-iron-weapon|Cold Iron Weapon]] or piece of [[items:cold-iron-ammunition|Cold Iron Ammunition]], this trait doesn't function on the bird's next turn. This trait also doesn't function if the bird has 0 Hit Points.

actions:
- action_1: Multiattack
  description: The bird makes one Bite attack and uses Belch. It can replace the Bite attack with a use of Swallow.
- action_2: Bite
  description: *Melee Attack Roll:* +8, reach 5 ft. *Hit:* 16 (2d10 + 5) Bludgeoning damage and 11 (2d10) Necrotic damage, and the target has the Grappled condition (escape DC 16).
- action_3: Belch
  description: *Constitution Saving Throw:* DC 18, each creature in a 15-foot Cone. *Failure:* 14 (4d6) Poison damage, and the target can't take Reactions until the end of its next turn. In addition, on its next turn, the target can either move, take an action, or take a Bonus Action; it gets only one of the three. *Success:* Half damage only.
- action_4: Swallow
  description: *Strength Saving Throw:* DC 18, one Large or smaller creature Grappled by the bird. *Failure:* The target is swallowed. A swallowed creature has the Blinded and Restrained conditions and can't teleport, it has Total Cover against attacks and other effects outside the bird. At the start of each of the bird's turns, the swallowed creature takes 21 (6d6) Necrotic damage and the bird regains 10 Hit Points. The bird can have only one creature swallowed at a time.

  If the bird takes 15 damage or more on a single turn from a creature inside it, the bird must succeed on a DC 20 Constitution saving throw at the end of that turn or regurgitate the swallowed creature, which falls in a space within 10 feet of the bird and has the Prone condition. If the bird dies, the swallowed creature no longer has the Restrained condition and can escape from the corpse using 20 feet of movement, exiting Prone.

---

name: Khiam
id: khiam
size: Medium
type: Humanoid (Orc)
alignment: Neutral Evil
ac: 18
hp: 105 (14d8 + 42)
speed: 30 ft.
str: 18
dex: 14
con: 17
int: 7
wis: 16
cha: 10
skills: Athletics +7, Stealth +5
gear: Greatsword, Plate Armor
senses: Darkvision 120 ft.
languages: Common, Orc
cr: 6
settings: Erisia
tags: Buff, Damage[Force, Slashing], Teleportation, Tribute
flavor: **Khiam** and **[[monsters:nahk|Nahk]]** are Orc bandit brothers whose primary strategy is to lie in wait along countryside roads and ambush passing wagons. Both brothers are overqualified for their station, with **Khiam** being a talented, self-taught illusionist and **[[monsters:nahk|Nahk]]** being a practiced expert with many weapons. However, neither is very smart, so they don't even realize they could do better with their skills.

traits:
- trait_1: Bloodied Frenzy
  description: While Bloodied, Khiam has Advantage on attack rolls.

actions:
- action_1: Multiattack
  description: Khiam makes three Greatsword attacks. He can replace one attack with a use of Spellcasting to cast *Mirror Image*.
- action_2: Greatsword
  description: *Melee Attack Roll:* +7, reach 30 ft. *Hit:* 11 (2d6 + 4) Slashing damage plus 4 (1d8) Force damage. *Miss:* The target takes 4 Slashing damage.
- action_3: Spellcasting
  description: Khiam casts one of the following spells, requiring no Material components and using Wisdom as the spellcasting ability (spell save DC 14):
  
**At Will:** *Detect Magic*, *Mage Hand*, *Minor Illusion*

**1/Day Each:** *Invisibility*, *Mirror Image*, *Project Image*

bonus_actions:
- bonus_action_1: Echo Rush (3/Day)
  description: Khiam teleports to an unoccupied space he can see within 30 feet. Immediately before or after teleporting, Khiam makes one Greatsword attack.

---

name: Lumaray
id: lumaray
size: Large
type: Beast
alignment: Unaligned
ac: 12
hp: 15 (2d10 + 4)
speed: 5 ft., Swim 40 ft.
str: 16
dex: 12
con: 14
int: 2
wis: 16
cha: 7
skills: Perception +5
senses: Blindsight 30 ft., Darkvision 60 ft.
languages: None
cr: 0.25
settings: Big Blue, Erisia
tags: Damage[Piercing, Poison], Light[Bright Light, Dim Light]
flavor: Every night, **Lumarays** come out to hunt en masse, lighting up the shallow waters of the oceans with their bodies. They use bioluminescence to attract food, confuse predators, and communicate with other lumarays. When morning comes, they retreat down to benthic waters, where they rest for the day.

traits:
- trait_1: Illumination
  description: The ray sheds Bright Light in a 15-foot radius and Dim Light for an additional 15 feet.
- trait_2: Water Breathing
  description: The ray can breathe only underwater.

actions:
- action_1: Sting
  description: *Melee Attack Roll:* +5, reach 5 ft. *Hit:* 5 (1d4 + 3) Piercing damage plus 4 (1d8) Poison damage.

---

name: Nahk
id: nahk
size: Medium
type: Humanoid (Orc)
alignment: Neutral Evil
ac: 17
hp: 110 (17d8 + 34)
speed: 30 ft.
str: 18
dex: 18
con: 15
int: 7
wis: 16
cha: 10
skills: Perception +7
gear: Handaxes (2), Half Plate Armor, Longbow, Scimitar, Warhammer
senses: Darkvision 120 ft.
languages: Common, Orc
cr: 6
settings: Erisia
tags: Buff, Damage[Bludgeoning, Force, Piercing, Slashing], Debuff, Forced Movement, Saving Throw[Charisma], Temporary Hit Points, Tribute
flavor: **[[monsters:khiam|Khiam]]** and **Nahk** are Orc bandit brothers whose primary strategy is to lie in wait along countryside roads and ambush passing wagons. Both brothers are overqualified for their station, with **[[monsters:khiam|Khiam]]** being a talented, self-taught illusionist and **Nahk** being a practiced expert with many weapons. However, neither is very smart, so they don't even realize they could do better with their skills.

traits:
- trait_1: Bloodied Frenzy
  description: While Bloodied, Nahk has Advantage on attack rolls.

actions:
- action_1: Multiattack
  description: Nahk makes three attacks, using his weapons in any combination. He can replace one attack with a use of Discern Weakness.
- action_2: Handaxe
  description: *Melee or Ranged Attack Roll:* +7, reach 5 ft. or range 20/60 ft. *Hit:* 7 (1d6 + 4) Slashing damage plus 4 (1d8) Force damage. Nahk has Advantage on his next attack roll against the target before the end of the current turn.
- action_3: Longbow
  description: *Ranged Attack Roll:* +7, range 150/600 ft. *Hit:* 8 (1d8 + 4) Piercing damage plus 4 (1d8) Force damage, and the target's Speed decreases by 10 feet until the end of the target's next turn.
- action_4: Scimitar
  description: *Melee Attack Roll:* +7, reach 5 ft. *Hit:* 7 (1d6 + 4) Slashing damage plus 4 (1d8) Force damage. Immediately after the hit, Nahk can make one extra Handaxe attack. Nahk can make this extra attack only once per turn on his turn.
- action_5: Warhammer
  description: *Melee Attack Roll:* +7, reach 5 ft. *Hit:* 7 (1d6 + 4) Bludgeoning damage plus 4 (1d8) Force damage. If the target is a Large or smaller creature, it is pushed up to 10 feet away from Nahk.
- action_6: Discern Weakness
  description: *Charisma Saving Throw:* DC 14, one creature Nahk can see within 30 feet. *Failure:* Nahk knows the target's Immunities, Resistances, or Vulnerabilities, if they have any. For the next minute, the target takes an extra 7 (2d6) Force damage whenever Nahk and his allies hit it with an attack roll.

bonus_actions:
- bonus_action_1: Adrenaline Rush (3/Day)
  description: Khiam gains 6 Temporary Hit Points and takes the Dash action.

reactions:
- reaction_1: Counterattack
  description: *Trigger:* Nahk is hit by an attack roll. *Response:* Nahk adds 3 to his AC against that attack, possibly causing it to miss. On a miss, Nahk can make one attack using one of his weapons against the attacker.

---

name: Stone Sentinel
id: stone-sentinel
size: Large
type: Construct (Stone Lion)
alignment: Lawful Neutral
ac: 18
hp: 114 (12d10 + 48)
speed: 40 ft., Can't Swim
str: 20
dex: 16
con: 19
int: 8
wis: 10
cha: 6
resistances: Piercing, Slashing
immunities: Poison, Psychic; Charmed, Deafened, Exhaustion, Frightened, Paralyzed, Petrified, Restrained
senses: Tremorsense 40 ft.
languages: Common; telepathy 300 ft. (only with **[[monsters:stone-warden|Stone Wardens]]** and other **Stone Sentinels**)
cr: 6
settings: Jingyu City
tags: Buff, Condition[Prone], Damage[Bludgeoning], Forced Movement, Saving Throw[Dexterity]
flavor: Stone lions guard the gates of ancient temples with unwavering vigilance. However, due to the primitive magic that animates them, there are many ways to circumvent their watch. The simplest method is simply to stay out of their range of Tremorsense, since they are completely blind beyond that.

traits:
- trait_1: Blind
  description: The stone lion has the Blinded condition.
- trait_2: Immutable Form
  description: The stone lion can't shape-shift.
- trait_3: Pack Tactics
  description: The stone lion has Advantage on an attack roll against a creature if at least one of the stone lion's allies is within 5 feet of the creature and the ally doesn't have the Incapacitated condition.

actions:
- action_1: Multiattack
  description: The stone lion makes one Rend attack and one Stone Cudgel attack.
- action_2: Rend
  description: *Melee Attack Roll:* +8, reach 5 ft. *Hit:* 16 (2d10 + 5) Bludgeoning damage.
- action_3: Stone Cudgel
  description: *Melee or Ranged Attack Roll:* +8, reach 5 ft. or range 30/90 ft. *Hit:* 18 (3d8 + 5) Bludgeoning damage, and the target has the Prone condition. If the target already has the Prone condition, the attack deals an extra 9 (2d8) Bludgeoning damage. *Hit or Miss:* The cudgel magically returns to the stone lion's mouth immediately after a ranged attack.
- action_4: Deadly Leap
  description: The stone lion spends 5 feet of movement to jump to a space within 15 feet that contains one or more Large or smaller creatures. *Dexterity Saving Throw:* DC 16, each creature in the stone lion's destination space. *Failure:* 19 (3d12) Bludgeoning damage, and the target has the Prone condition. *Success:* Half damage, and the target is pushed 5 feet straight away from the stone lion.

---

name: Stone Warden
id: stone-warden
size: Large
type: Construct (Stone Lion)
alignment: Lawful Neutral
ac: 20
hp: 123 (13d10 + 52)
speed: 40 ft., Can't Swim
str: 17
dex: 14
con: 19
int: 14
wis: 20
cha: 6
skills: Perception +8
resistances: Piercing, Slashing
immunities: Poison, Psychic; Charmed, Deafened, Exhaustion, Frightened, Paralyzed, Petrified, Restrained
senses: Tremorsense 120 ft.
languages: Common; telepathy 300 ft. (only with **[[monsters:stone-sentinel|Stone Sentinels]]** and other **Stone Wardens**)
cr: 8
settings: Jingyu City
tags: Buff, Damage[Bludgeoning, Force], Debuff
flavor: Stone lions guard the gates of ancient temples with unwavering vigilance. However, due to the primitive magic that animates them, there are many ways to circumvent their watch. The simplest method is simply to stay out of their range of Tremorsense, since they are completely blind beyond that.

traits:
- trait_1: Blind
  description: The stone lion has the Blinded condition.
- trait_2: Immutable Form
  description: The stone lion can't shape-shift.
- trait_3: Magic Resistance
  description: The stone lion has Advantage on saving throws against spells and other magical effects.
- trait_4: Pack Tactics
  description: The stone lion has Advantage on an attack roll against a creature if at least one of the stone lion's allies is within 5 feet of the creature and the ally doesn't have the Incapacitated condition.

actions:
- action_1: Multiattack
  description: The stone lion makes two attacks, using Castigation Ray or Rend in any combination.
- action_2: Castigation Ray
  description: *Ranged Attack Roll:* +8, range 90 ft. *Hit:* 32 (6d8 + 5) Force damage, and the target's Speed is halved until the end of its next turn.
- action_3: Rend
  description: *Melee Attack Roll:* +6, reach 5 ft. *Hit:* 14 (2d10 + 3) Bludgeoning damage plus 9 (2d8) Force damage.
- action_4: Spellcasting
  description: The stone lion casts one of the following spells, requiring no Material components and using Wisdom as the spellcasting ability (spell save DC 16):
  
**At Will:** *Elementalism*, *Mage Hand*, *Mending*

**1/Day Each:** *Disintegrate* (no sight required; the stone lion only needs to detect the target with its senses), *Move Earth*, *Stone Shape*

---

name: Violent Bird
id: violent-bird
size: Medium
type: Fiend (Yaoguai)
alignment: Chaotic Evil
ac: 13
hp: 55 (10d8 + 10)
speed: 50 ft., Fly 50 ft.
str: 17
dex: 15
con: 12
int: 8
wis: 12
cha: 5
resistances: Fire, Necrotic, Poison
immunities: Poisoned
senses: Darkvision 120 ft.
languages: Understands Common but can't speak
cr: 3
settings: Jingyu City
tags: Buff, Damage[Piercing, Slashing], Debuff
flavor: The **[[monsters:bird-of-disaster|Bird of Disaster]]** is accompanied by a flock of its own brood, hatched out of grotesque eggs formed from chunks of its own flesh. Inheriting their father's worst traits, the flock ravages the land and people without restraint alongside the **[[monsters:bird-of-disaster|Bird of Disaster]]**.

traits:
- trait_1: Demonic Servant
  description: The bird is always under the effect of the *Dominate Monster* spell from the **[[monsters:bird-of-disaster|Bird of Disaster]]**.
- trait_2: Pack Tactics
  description: The bird has Advantage on an attack roll against a creature if at least one of the bird's allies is within 5 feet of the creature and the ally doesn't have the Incapacitated condition.

actions:
- action_1: Multiattack
  description: The bird makes three attacks, using Beak or Talons in any combination.
- action_2: Beak
  description: *Melee Attack Roll:* +5, reach 5 ft. *Hit:* 7 (1d8 + 3) Piercing damage, or 8 (1d10 + 3) Piercing damage if the target is Bloodied.
- action_3: Talons
  description: *Melee Attack Roll:* +5, reach 5 ft. *Hit:* 6 (1d6 + 3) Slashing damage, and the target can't regain Hit Points until the start of the bird's next turn.

---

name: Wuthering Blob
id: wuthering-blob
size: Large
type: Elemental (Titan)
alignment: Chaotic Evil
ac: 14
hp: 68 (8d10 + 24)
speed: 30 ft., Swim 60 ft.
str: 16
dex: 9
con: 16
int: 7
wis: 11
cha: 8
resistances: Fire, Lightning, Thunder
immunities: Acid, Poison; Blinded, Charmed, Deafened, Exhaustion, Frightened, Grappled, Paralyzed, Poisoned, Prone, Restrained, Stunned, Unconscious
senses: Darkvision 60 ft.
languages: Primordial
cr: 4
settings: Erisia
tags: Area[Emanation], Condition[Invisible], Damage[Acid], Debuff, Saving Throw[Dexterity]
flavor: Once upon a time, like a sudden storm, the **[[monsters:wuthering-wight|Wuthering Wight]]** appeared and laid waste to the land and seas. As it continued to ravage, it grew stronger until it became an unstoppable force of nature. However, a certain young man refused to despair. He journeyed across the world in search of an answer to this cataclysm, desperate to find it before the wight reached his hometown, Squallhaven. He was fortunate enough to find the Shrine of Gluttony, which housed the [[items:chalice-of-abundance|Chalice of Abundance]], a mythical Artifact that could store and dispense an infinite amount of liquid. Then, alongside faithful companions he had made along the journey, the young man returned to Squallhaven in the nick of time. Just as the **[[monsters:wuthering-wight|Wuthering Wight]]** towered over the coast, ready to devour the seaside town, the young man vanquished and sealed the wight inside the [[items:chalice-of-abundance|Chalice of Abundance]]. Henceforth, tales of Perseus the Vanquisher would be sung in taverns all across the world. As for the wight, legends say that it still slumbers miles beneath the waters off the coast of Squallhaven, awaiting the day when its chalice prison tips over and spills an ancient apocalypse out into the world again.

traits:
- trait_1: Death Burst
  description: The blob explodes when it dies. *Dexterity Saving Throw:* DC 13, each creature in a 10-foot Emanation originating from the blob. *Failure:* 17 (5d6) Acid damage. *Success:* Half damage.
- trait_2: Freeze
  description: If the blob takes Cold damage, its Speed decreases by 20 feet until the end of its next turn.
- trait_3: Water Form
  description: The blob can enter an enemy's space and stop there. It can move through a space as narrow as 1 inch without expending extra movement to do so. In addition, the blob has the Invisible condition while fully immersed in water.
- trait_4: Wight's Fragment
  description: The blob is always under the effect of the *Dominate Monster* spell from the **[[monsters:wuthering-wight|Wuthering Wight]]**, ignoring the blob's Immunity to the Charmed condition. In addition, the blob perceives through the **[[monsters:wuthering-wight|Wuthering Wight's]]** senses as well as its own, gaining the benefits of any special senses the wight has.

actions:
- action_1: Slam
  description: *Melee Attack Roll:* +5, reach 10 ft. *Hit:* 17 (4d6 + 3) Acid damage.
- action_2: Spellcasting
  description: The blob casts one of the following spells, requiring no Material components and using Constitution as the spellcasting ability (spell save DC 13):
  
**At Will:** *Acid Splash*, *Enlarge/Reduce* (no Concentration required; self only)

**3/Day:** *Melf's Acid Arrow*

---

name: Wuthering Drake
id: wuthering-drake
size: Large
type: Elemental (Titan)
alignment: Chaotic Evil
ac: 19
hp: 225 (18d10 + 126)
speed: 40 ft., Climb 40 ft., Swim 80 ft.
str: 26
dex: 14
con: 24
int: 7
wis: 11
cha: 8
saves: Dex, Wis
resistances: Fire, Lightning, Thunder
immunities: Acid, Poison; Blinded, Charmed, Deafened, Exhaustion, Frightened, Paralyzed, Poisoned, Stunned, Unconscious
senses: Blindsight 30 ft., Darkvision 120 ft.
languages: Primordial
cr: 12
settings: Erisia
tags: Area[Cone], Condition[Invisible], Damage[Slashing, Thunder], Debuff, Forced Movement, Saving Throw[Strength]
flavor: Once upon a time, like a sudden storm, the **[[monsters:wuthering-wight|Wuthering Wight]]** appeared and laid waste to the land and seas. As it continued to ravage, it grew stronger until it became an unstoppable force of nature. However, a certain young man refused to despair. He journeyed across the world in search of an answer to this cataclysm, desperate to find it before the wight reached his hometown, Squallhaven. He was fortunate enough to find the Shrine of Gluttony, which housed the [[items:chalice-of-abundance|Chalice of Abundance]], a mythical Artifact that could store and dispense an infinite amount of liquid. Then, alongside faithful companions he had made along the journey, the young man returned to Squallhaven in the nick of time. Just as the **[[monsters:wuthering-wight|Wuthering Wight]]** towered over the coast, ready to devour the seaside town, the young man vanquished and sealed the wight inside the [[items:chalice-of-abundance|Chalice of Abundance]]. Henceforth, tales of Perseus the Vanquisher would be sung in taverns all across the world. As for the wight, legends say that it still slumbers miles beneath the waters off the coast of Squallhaven, awaiting the day when its chalice prison tips over and spills an ancient apocalypse out into the world again.

traits:
- trait_1: Freeze
  description: If the drake takes Cold damage, its Speed decreases by 20 feet until the end of its next turn.
- trait_2: Water Form
  description: The drake can enter an enemy's space and stop there. It can move through a space as narrow as 1 inch without expending extra movement to do so. In addition, the drake has the Invisible condition while fully immersed in water.
- trait_3: Wight's Fragment
  description: The drake is always under the effect of the *Dominate Monster* spell from the **[[monsters:wuthering-wight|Wuthering Wight]]**, ignoring the drake's Immunity to the Charmed condition. In addition, the drake perceives through the **[[monsters:wuthering-wight|Wuthering Wight's]]** senses as well as its own, gaining the benefits of any special senses the wight has.

actions:
- action_1: Multiattack
  description: The drake makes three Storm Rend attacks. It can replace one attack with a use of Spellcasting to cast *Thunderwave* (level 4 version).
- action_2: Storm Rend
  description: *Melee Attack Roll:* +12, reach 10 ft. *Hit:* 18 (3d6 + 8) Slashing damage plus 7 (2d6) Thunder damage.
- action_3: Squall Breath (Recharge 5–6)
  description: *Strength Saving Throw:* DC 19, each creature in a 60-foot Cone. *Failure:* 49 (14d6) Thunder damage, and the target is pushed 40 feet away. *Success:* Half damage only.
- action_4: Spellcasting
  description: The drake casts one of the following spells, requiring no Material components and using Constitution as the spellcasting ability (spell save DC 19):
  
**At Will:** *Enlarge/Reduce* (no Concentration required; self only), *Gust of Wind*, *Thunderwave* (level 4 version)

**1/Day Each:** *Cloudkill*, *Stinking Cloud*

---

name: Wuthering Serpent
id: wuthering-serpent
size: Large
type: Elemental (Titan)
alignment: Chaotic Evil
ac: 17
hp: 133 (14d10 + 56)
speed: 40 ft., Fly 40 ft. (hover), Swim 80 ft.
str: 18
dex: 17
con: 19
int: 7
wis: 11
cha: 8
resistances: Fire, Lightning, Thunder
immunities: Acid, Poison; Blinded, Charmed, Deafened, Exhaustion, Frightened, Paralyzed, Poisoned, Stunned, Unconscious
senses: Darkvision 60 ft.
languages: Primordial
cr: 8
settings: Erisia
tags: Condition[Invisible], Damage[Lightning, Piercing], Debuff
flavor: Once upon a time, like a sudden storm, the **[[monsters:wuthering-wight|Wuthering Wight]]** appeared and laid waste to the land and seas. As it continued to ravage, it grew stronger until it became an unstoppable force of nature. However, a certain young man refused to despair. He journeyed across the world in search of an answer to this cataclysm, desperate to find it before the wight reached his hometown, Squallhaven. He was fortunate enough to find the Shrine of Gluttony, which housed the [[items:chalice-of-abundance|Chalice of Abundance]], a mythical Artifact that could store and dispense an infinite amount of liquid. Then, alongside faithful companions he had made along the journey, the young man returned to Squallhaven in the nick of time. Just as the **[[monsters:wuthering-wight|Wuthering Wight]]** towered over the coast, ready to devour the seaside town, the young man vanquished and sealed the wight inside the [[items:chalice-of-abundance|Chalice of Abundance]]. Henceforth, tales of Perseus the Vanquisher would be sung in taverns all across the world. As for the wight, legends say that it still slumbers miles beneath the waters off the coast of Squallhaven, awaiting the day when its chalice prison tips over and spills an ancient apocalypse out into the world again.

traits:
- trait_1: Freeze
  description: If the serpent takes Cold damage, its Speed decreases by 20 feet until the end of its next turn.
- trait_2: Water Form
  description: The serpent can enter an enemy's space and stop there. It can move through a space as narrow as 1 inch without expending extra movement to do so. In addition, the serpent has the Invisible condition while fully immersed in water.
- trait_3: Wight's Fragment
  description: The serpent is always under the effect of the *Dominate Monster* spell from the **[[monsters:wuthering-wight|Wuthering Wight]]**, ignoring the serpent's Immunity to the Charmed condition. In addition, the serpent perceives through the **[[monsters:wuthering-wight|Wuthering Wight's]]** senses as well as its own, gaining the benefits of any special senses the wight has.

actions:
- action_1: Multiattack
  description: The serpent makes three attacks, using Bite or Thunderstrike in any combination. It can replace one attack with a use of Spellcasting to cast *Witch Bolt*.
- action_2: Bite
  description: *Melee Attack Roll:* +7, reach 10 ft. *Hit:* 7 (1d6 + 4) Piercing damage plus 14 (4d6) Lightning damage.
- action_3: Thunderstrike
  description: *Ranged Attack Roll:* +6, range 60 ft. *Hit:* 21 (6d6) Lightning damage.
- action_4: Spellcasting
  description: The serpent casts one of the following spells, requiring no Material components and using Constitution as the spellcasting ability (spell save DC 15):
  
**At Will:** *Enlarge/Reduce* (no Concentration required; self only), *Lesser Restoration*, *Shocking Grasp*, *Witch Bolt*

**2/Day Each:** *Hold Person* (level 3 version), *Lightning Bolt* (level 4 version)

---

name: Wuthering Wight
id: wuthering-wight
size: Gargantuan
type: Elemental (Titan)
alignment: Chaotic Evil
ac: 18
hp: 287 (14d20 + 140)
speed: 80 ft., Fly 80 ft. (hover), Swim 80 ft.
str: 30
dex: 11
con: 30
int: 7
wis: 11
cha: 8
saves: Dex, Int, Wis, Cha
immunities: Acid, Cold, Fire, Lightning, Poison, Thunder; Blinded, Charmed, Deafened, Exhaustion, Frightened, Grappled, Paralyzed, Petrified, Poisoned, Prone, Restrained, Stunned, Unconscious
senses: Truesight 150 ft.
languages: Primordial
cr: 25
settings: Erisia
tags: Area[Cone, Cube, Cylinder, Emanation], Buff, Condition[Charmed, Deafened, Grappled, Paralyzed, Poisoned, Prone, Restrained], Damage[Acid, Bludgeoning, Cold, Lightning, Thunder], Debuff, Forced Movement, Obscured Area[Heavily Obscured], Revival, Saving Throw[Constitution, Dexterity, Strength], Summon, Temporary Hit Points, Tribute
flavor: Once upon a time, like a sudden storm, the **Wuthering Wight** appeared and laid waste to the land and seas. As it continued to ravage, it grew stronger until it became an unstoppable force of nature. However, a certain young man refused to despair. He journeyed across the world in search of an answer to this cataclysm, desperate to find it before the wight reached his hometown, Squallhaven. He was fortunate enough to find the Shrine of Gluttony, which housed the [[items:chalice-of-abundance|Chalice of Abundance]], a mythical Artifact that could store and dispense an infinite amount of liquid. Then, alongside faithful companions he had made along the journey, the young man returned to Squallhaven in the nick of time. Just as the **Wuthering Wight** towered over the coast, ready to devour the seaside town, the young man vanquished and sealed the wight inside the [[items:chalice-of-abundance|Chalice of Abundance]]. Henceforth, tales of Perseus the Vanquisher would be sung in taverns all across the world. As for the wight, legends say that it still slumbers miles beneath the waters off the coast of Squallhaven, awaiting the day when its chalice prison tips over and spills an ancient apocalypse out into the world again.

traits:
- trait_1: Apocalypse Manifest
  description: The region around the wight is warped by its presence, creating the following effects:

  **Living Storm.** The wight can cast the *Control Weather* spell (no action required), requiring no spell components or Concentration and using Constitution as the spellcasting ability. When cast in this way, the spell only affects the weather within 1 mile of the wight.

  **Foul Water.** Water sources within 1 mile of the wight are supernaturally fouled while in that area. Creatures other than the wight and its allies that drink such water must succeed on a DC 20 Constitution saving throw or have the Poisoned condition for 1 hour.

  **Ocean Tyrant.** The wight exerts its dominance over marine wildlife in its domain. All Beasts and Monstrosities with a Swim Speed within 1 mile of the wight have the Charmed condition while in that area.
- trait_2: Legendary Awakening (2/Day)
  description: When the wight is reduced to 0 Hit Points or dies, it can regain all its Hit Points and enter an Awakened state that lasts for 8 hours. The state starts at stage 1, and if the wight uses this trait while in the state, the state's duration resets and its stage increases by 1, up to a maximum stage of 2. The Awakened state grants the wight access to new abilities in its stat block depending on the state's current stage.
- trait_3: Legendary Resistance (4/Day)
  description: If the wight fails a saving throw, it can choose to succeed instead.
- trait_4: Siege Monster
  description: The wight deals double damage to objects and structures.
- trait_5: Water Form
  description: The wight can enter an enemy's space and stop there. It can move through a space as narrow as 1 inch without expending extra movement to do so.

actions:
- action_1: Multiattack
  description: The wight makes two Wrathful Storm attacks, uses Wuthering Vortex, uses Whiteout Hailstorm (Awakened Stage 1+ only), and uses Cataclysmic Bolt (Awakened Stage 2 only).
- action_2: Wrathful Storm
  description: *Melee or Ranged Attack Roll:* +18, reach 30 ft. or range 150 ft. *Hit:* 19 (2d8 + 10) Acid damage plus 9 (2d8) Cold damage. If the target is a Huge or smaller creature, it is moved up to 20 feet in any direction. If the target is moved into the air, it is suspended there, unable to descend with its movement unless it has a Fly Speed. It falls at the end of the wight's next turn unless it is hit by this attack again.
- action_3: Wuthering Vortex
  description: *Constitution Saving Throw:* DC 26, one Huge or smaller creature within 30 feet. *Failure:* 23 (3d8 + 10) Thunder damage, and the target has the Grappled condition (escape DC 20). Until the grapple ends, the target has the Deafened condition, can't cast spells with a Verbal component, and takes 9 (2d8) Thunder damage at the start of each of the wight's turns. *Success:* Half damage only.
- action_4: Whiteout Hailstorm (Awakened Stage 1+ only)
  description: A thick storm of snow and hail fills a 30-foot Cube originating from a point the wight can see within 150 feet. The storm lasts for 1 minute or until the wight uses Whiteout Hailstorm again. The storm is Heavily Obscured and Difficult Terrain, and exposed flames in it are doused. *Constitution Saving Throw:* DC 26, each creature that enters the storm for the first time on a turn or starts its turn there. *Failure:* 13 (3d8) Bludgeoning damage and 13 (3d8) Cold damage, and the target loses Concentration. *Success:* Half damage only.
- action_5: Cataclysmic Bolt (Awakened Stage 2 only)
  description: *Dexterity Saving Throw:* DC 26, each creature in a 15-foot-radius, 60-foot-high Cylinder centered on a point the wight can see within 150 feet. *Failure:* 33 (6d10) Lightning damage, and the target has the Paralyzed condition until the end of its next turn or until it is hit by an attack roll. *Success:* Half damage only.

intro_charged_actions: *At the end of each of its turns and at Initiatives 20 and 10, the wight can take one of the following actions.*
charged_actions:
- charged_action_1: Tsunami
  description: *Strength Saving Throw (start of the wight's next turn or Initiative when the action was taken):* DC 26, each creature in a 300-foot Cone. *Failure:* 70 (20d6) Bludgeoning damage and 70 (20d6) Cold damage, and the target is pushed 300 feet in the direction of the Cone. *Success:* Half damage, and the target is pushed 150 feet in the direction of the Cone. *Failure or Success:* The target has the Prone condition.
- charged_action_2: Waterspouts (Awakened Stage 1+ only)
  description: The wight conjures spinning waterspouts at three different points it can see within 150 feet, maintaining them until the start of its next turn, then moves each waterspout up to 80 feet in straight lines. *Dexterity Saving Throw (immediately and whenever a creature enters the area or ends its turn there before the start of the wight's next turn or Initiative when the action was taken):* DC 26, each creature in a 30-foot-radius, 120-foot-high Cylinder centered on each point. *Failure:* 42 (12d6) Bludgeoning damage, and the target is pulled straight toward the center of the Cylinder, ending in an unoccupied space as close to the center as possible. *Success:* Half damage only. A creature in the area of more than one Cylinder is affected only once, and a creature makes this save only once per turn.

  *Strength Saving Throw (start of the wight's next turn or Initiative when the action was taken):* DC 26, each creature in a Cylinder's path. *Failure:* 42 (12d6) Bludgeoning damage, and the target is pulled straight toward the center of the Cylinder, ending in an unoccupied space as close to the center as possible. Then, the target is moved along the Cylinder's path, remaining in the same relative space in the Cylinder until the Cylinder stops moving or the target can no longer be moved. *Success:* Half damage only. A creature in the area of more than one Cylinder is affected only once.
- charged_action_3: Typhoon (1/Day) (Awakened Stage 2 only)
  description: The wight gains a number of Temporary Hit Points equal to 60 times the number of player characters in the current combat. These Temporary Hit Points last until the start of the wight's next turn or Initiative when the action was taken. If the wight runs out of these Temporary Hit Points, this action is interrupted. *Interrupt:* The wight has the Paralyzed condition until the start of the turn 1 round from when the interruption occurred (or 6 seconds), ignoring the wight's Immunity to the Paralyzed condition.

  *Strength Saving Throw (start of the wight's next turn):* DC 26, each creature in a 1500-foot Emanation originating from the wight. *Failure:* 260 (40d12) Bludgeoning damage, and the target is moved up to 500 feet in any direction. *Success:* Half damage, and the target is moved up to 250 feet in any direction.

intro_legendary_actions: *Legendary Action Uses: 4. Immediately after another creature's turn, the wight can expend a use to take one of the following actions. The wight regains all expended uses at the start of each of its turns.*
legendary_actions:
- legendary_action_1: Derecho
  description: The wight moves up to its Speed, Fly Speed, or Swim Speed without provoking Opportunity Attacks.
- legendary_action_2: Drown
  description: *Strength Saving Throw:* DC 26, each creature completely in the wight's space. *Failure:* The target has the Grappled condition (escape DC 20). While Grappled, the target is suffocating, can't cast spells with a Verbal component, and has the Restrained condition.
- legendary_action_3: Hurricane
  description: The wight makes one Wrathful Storm attack.
- legendary_action_4: Summon Condensation (Awakened Stage 1+ only)
  description: The wight condenses a part of its body, causing a random creature to appear in an unoccupied space within 30 feet of it. To determine the creature that appears, roll 1d6. 1: **[[monsters:wuthering-drake|Wuthering Drake]]**, 2–3: **[[monsters:wuthering-serpent|Wuthering Serpent]]**, 4–6: **[[monsters:wuthering-blob|Wuthering Blob]]**. The creature rolls its own Initiative, but it doesn't act until the next round. The wight can't take this action more than two times before the start of its next turn.

  The wight perceives through the creature's senses as well as its own, gaining the benefits of any special senses the creature has.

  A maximum of six creatures summoned in this way can be active at a time; attempting to summon a fourth fails; the wight can't take this action again until one of the three dies. When the wight dies, any creature summoned in this way also dies.

---
