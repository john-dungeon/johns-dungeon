name: Asura
id: asura-1
description: Asuras are the celestial goliaths of Chayu. They carry themselves with the regal, imposing presence of the demigods spoken of in human myths, and with towering physiques, brightly colored skin, and six arms, they hardly need to do anything to reinforce those legends.

Asuras tend to be ambitious individuals, and that ambition takes many forms. Sometimes, it manifests violently, turning them into conquerors. Other times, it turns inward, making them deeply philosophical artists and scholars. Still others chase mastery of the mystical arts, bending the world to their will through sorcery.
age: Up to about 2,000 years on average
type: Celestial, Humanoid
size: Medium (about 6–8 feet tall)
speed: 35 feet
settings: Chayu
tags: Area[Sphere], Bonus[Ability Check, Attack, Saving Throw], Buff, Obscured Area[Heavily Obscured], Resistance[Radiant], Teleportation
traits:
- trait_1: Asura's Ambition
  description: When you reach character level 3, you choose one of the following benefits, representing your ambition; you can use the chosen benefit a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest:

  **Conquest.** When you take the Attack action on your turn, you can make one extra attack or Unarmed Strike as part of that Attack action. You can use this benefit only once per turn.

  **Erudition.** As a Bonus Action, you can magically transmit knowledge to a willing creature you can see within 15 feet. That creature can add your Proficiency Bonus to the next D20 Test it makes within the next minute.

  **Sorcery.** As a Bonus Action, you can teleport to an unoccupied space you can see within 30 feet. When you do so, you can also leave a magical mist that fills a 10-foot-radius Sphere centered on the space you left. The Sphere is Heavily Obscured and lasts until the end of your next turn.
- trait_2: Celestial Resilience
  description: You have Resistance to Radiant damage. You also have Advantage on saving throws you make to avoid or end the Charmed condition.
- trait_3: Powerful Build
  description: You have Advantage on any ability check you make to end the Grappled condition. You also count as one size larger when determining your carrying capacity.
- trait_4: Six Arms
  description: You have two extra pairs of arms, totaling six arms. Each of these arms functions as a normal arm. For example, you can use any of your arms to hold a Shield, wield a weapon, or perform the Somatic components of a spell.

---

name: Asura-Type War Machine
id: asura-type-war-machine-1
description: Forged in the depths of Vermilion Technologies's underground military research facilities, the Asura-Type War Machine is a cutting-edge weapon against humanity. Armed with pulse thrusters and blasters, the strongest batteries the megacorporation has to offer, and more arms than necessary, the war machine is akin to an all-terrain tank with fantastic fuel efficiency and the mobility to navigate a dense, super-urban cityscape. Whomever Vermilion Technologies deploys these against, they may as well be already dead.
age: Up to about 100 years without maintenance on average; otherwise functionally immortal
type: Construct, Humanoid
size: Medium (about 4–8 feet tall), Small (about 3–4 feet tall)
speed: 30 feet
evolution: true
note_evolution: Evolves from a Level 9+ [[species:automaton-1|Intelligent Construct]]
settings: Jingyu City
tags: Bonus[Armor Class], Forced Movement, Healing, Immunity[Poison, Poisoned], Special Sense[Darkvision], Special Speed[Fly], Spellcaster
traits:
- trait_1: Arcane Maintenance
  description: You can be targeted with the *Mending* spell. When the spell is cast on you, you can expend one of your Hit Point Dice, roll the die, and regain a number of Hit Points equal to the roll plus your Constitution modifier (minimum of 1 Hit Point). You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.
- trait_2: Construct Nature
  description: You have Immunity to Poison damage and the Poisoned condition.
- trait_3: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_4: Integrated Protection
  description: You gain a +1 bonus to your Armor Class. In addition, armor you have donned can't be removed against your will while you're alive.
- trait_5: Pulse Cannon
  description: You know the *Eldritch Blast* cantrip. When you cast the spell, you can push a target 5 feet away from you on a hit. Intelligence is your spellcasting ability for it.
- trait_6: Sentry's Rest
  description: You don't need to sleep, and magic can't put you to sleep. You can finish a Long Rest in 2 hours if you spend those hours in an inactive, motionless state. During this time, you appear inert but remain conscious.
- trait_7: Six Arms
  description: You have two extra pairs of arms, totaling six arms. Each of these arms functions as a normal arm. For example, you can use any of your arms to hold a Shield, wield a weapon, or perform the Somatic components of a spell.
- trait_8: Thruster Flight
  description: You can activate your pulse thrusters to give yourself temporary flight. As a Bonus Action, you activate your thrusters for 10 minutes or until you deactivate them (no action required) or have the Incapacitated condition. During that time, you have a Fly Speed equal to your Speed. Your thrusters have no effect other than granting you a Fly Speed. Once you use this trait, you can't use it again until you finish a Long Rest.
- trait_9: Tireless
  description: You don't gain Exhaustion levels from dehydration, malnutrition, or suffocation.

---

name: Automaton
alt: Intelligent Construct
id: automaton-1
description: Beneath Solachia, tucked away in the darkest corners of the city where not even devils roam, automatons labor to keep the unwaking city functioning. They have no say in their circumstances, though lacking wills of their own, most wouldn't have an opinion even if given the chance. Sometimes, however, an automaton gains an ego, whether through possession by a lost soul, the collective suffering of the city's denizens condensing into one, or some other cause.

### Setting-Specific Variant (Jingyu City): Intelligent Construct

Intelligent constructs are machines equipped with level 3 or higher artificial intelligence, making them capable of feeling emotions. They are typically humanoid, but can vary widely in build and function, depending on their intended purpose. Ever since the worldwide recognition of intelligent constructs as sovereign individuals, construct rights have been a subject of social debate. Unfortunately, intelligent constructs are still often treated like objects.

Most intelligent constructs are equipped with an inherent understanding of Binary, the language of computers. Binary can be spoken both verbally and electronically and consists of rapid "beeps" and "boops", which represent "0" and "1", respectively.
age: Up to about 10 years without maintenance on average; otherwise functionally immortal
type: Construct, Humanoid
size: Medium (about 4–8 feet tall), Small (about 3–4 feet tall)
speed: 30 feet
settings: Jingyu City, Solachia
tags: Bonus[Armor Class], Healing, Immunity[Poison, Poisoned], Special Sense[Darkvision]
traits:
- trait_1: Arcane Maintenance
  description: You can be targeted with the *Mending* spell. When the spell is cast on you, you can expend one of your Hit Point Dice, roll the die, and regain a number of Hit Points equal to the roll plus your Constitution modifier (minimum of 1 Hit Point). You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.
- trait_2: Construct Nature
  description: You have Immunity to Poison damage and the Poisoned condition.
- trait_3: Darkvision
  description: You have Darkvision with a range of 60 feet.
- trait_4: Integrated Protection
  description: You gain a +1 bonus to your Armor Class. In addition, armor you have donned can't be removed against your will while you're alive.
- trait_5: Sentry's Rest
  description: You don't need to sleep, and magic can't put you to sleep. You can finish a Long Rest in 6 hours if you spend those hours in an inactive, motionless state. During this time, you appear inert but remain conscious.
- trait_6: Tireless
  description: You don't gain Exhaustion levels from dehydration, malnutrition, or suffocation.

---

name: Centaur
id: centaur-1
description: Being half-man, half-horse, centaurs are fleet-footed individuals who rule the Bronzen Prairie and other flatlands across Erisia. The centaurs of the Bronzen Prairie typically belong to one of two tribes: the Kerantes or the Pyrikai. The former is a tribe of nomadic hunter-gatherers who live in concord with nature and its spirits, seldom interacting with settled civilizations. The latter is a raider tribe made up of powerful warriors who live by pillaging villages, robbing caravans, and holding hostages for ransom. Erisians' perception of centaurs is often soured as a consequence of this one tribe's way of life.

Centaurs resemble muscular elves in their upper bodies, while their lower bodies resemble the full bodies of horses. This means that they sport a total of six limbs: two arms and four legs. They are usually smaller than the average horse, though they can run just as fast and are just as sturdy as their bestial lookalikes.

### Trivia: Tempest Trials

A culture shared by all centaurs, regardless of their tribe, is their immense respect for speed. The faster an individual can run, the greater their prestige. Many centaur ceremonies, such as chieftain succession rituals, revolve around racing through the Bronzen Prairies at lightning pace. Common conflicts are also resolved with racing. Unlike other civilizations, which might resolve grudges with duels, centaurs will challenge others in Tempest Trials, in which two individuals race each other to prove a point. These contests often become public spectacles, and the winner of the race not only wins the argument but also gains respect in the eyes of their fellow tribesmen.
age: Up to about 80 years on average
type: Fey, Humanoid
size: Medium (about 6–8 feet tall)
speed: 40 feet
settings: Erisia
tags: Buff, Condition[Prone], Damage[Bludgeoning], Debuff, Forced Movement, Proficiency[Skill], Saving Throw[Strength]
traits:
- trait_1: Charge Attack
  description: If you move at least 10 feet in a straight line toward a target immediately before hitting it with a melee attack roll as part of the Attack action, you can force the target to make a Strength saving throw (DC 8 plus your Strength modifier and Proficiency Bonus), provided the target is no more than one size larger than you. On a failed save, the target is either pushed up to 10 feet away from you or has the Prone condition (your choice). You can use this benefit only once per turn.
- trait_2: Equine Build
  description: Due to your unusual body shape, you can only wear clothing and armor fitted for creatures with your body shape, but you can still wield weapons and manipulate objects normally. In addition, while you're climbing, each foot of movement costs 4 extra feet (9 extra feet in Difficult Terrain) instead of the normal amount.

  You have Advantage on any ability check you make to end the Grappled condition, and you don't have to spend extra movement to move a creature Grappled by you if the creature is your size or smaller. You also count as one size larger when determining your carrying capacity and for the purpose of mounting other creatures and acting as a mount. When another creature mounts you, you act as an independent mount.
- trait_3: Hooves
  description: You have hooves, which you can use to make Unarmed Strikes. When you use your Unarmed Strike and take the Damage option with your hooves, you deal Bludgeoning damage equal to 1d6 plus your Strength modifier instead of dealing the normal damage for your Unarmed Strike.
- trait_4: Natural Prowess
  description: You gain proficiency in one of the following skills of your choice: Acrobatics, Animal Handling, Athletics, or Survival.

---

name: Demon
id: demon-1
description: Demons are a species of powerful curse-wielding hunters, born with an innate talent for magic and deceptive appearances, which they use with terrifying efficiency to hunt and eat humans. Demons were once solitary predators, but have learned over the centuries that cooperation with one another makes them more effective hunters and have thus organized powerful alliances. One such alliance evolved into the Demonic Empire and now threatens to destroy the known world.

The longer a demon lives, the stronger it becomes as it accumulates more mana in its body. At the end of every 100 years, a demon reaches the end of its life cycle. It enters a cocoon and begins metamorphosis to evolve into a stronger form. Demon hunters seek to take advantage of this time when demons are vulnerable to exterminate them, but demons have learned to hide their cocoons well.

The appearances of demons vary greatly, though they seem to imitate the features of local non-demons, such as having pointed ears like elves or fur like beastfolk. However, demons do have characteristic traits, namely their horns and unusually colored eyes. Most demons are female, but even the males tend to appear feminine. The weakest and strongest demons alike often possess more monstrous appearances, while those in between tend to resemble other humans more closely.

### Trivia: Predatory Evolution

Scholars of the Tower of Arcana believe that demons are predators that have evolved specifically to hunt humans. The tower's leading theory is that the demons' feminine appearances help them dissuade human attackers and exploit the empathy of their human prey. The weakest demons, being unfit, have monstrous appearances that hinder their kind's deceptive hunting tactics. However, the strongest demons do not need to rely on deception to hunt, and so they can survive despite their monstrous appearances.
age: Up to about 100 years on average per life cycle
type: Humanoid, Monstrosity
size: Medium (about 4–8 feet tall), Small (about 2–4 feet tall)
speed: 35 feet
settings: Erisia
tags: Healing, Monstrous, Proficiency[Skill], Special Sense[Darkvision], Spellcaster
traits:
- trait_1: Abyssal Hunger
  description: As a Magic action, you can roll a number of d6s equal to your Proficiency Bonus and regain a number of Hit Points equal to the roll's total.

  Alternatively, you can spend 10 minutes to consume a dead creature. To be eligible, the creature must not be a Construct or an Undead, and it must be at least your size but no more than one size larger than you. When you finish consuming the creature, you can roll a number of d6s equal to the creature's Challenge Rating (round up) (or its level if it doesn't have a Challenge Rating). You regain a number of Hit Points equal to the roll's total. Consuming a creature in this way provides enough nourishment to sustain you for three days.

  Once you use this trait, you can't use it again until you finish a Long Rest.
- trait_2: Curse Magic
  description: When you reach character level 3, you learn the *Hex* spell and always have it prepared. You can cast it once without a spell slot, and you regain the ability to cast it in that way when you finish a Short or Long Rest. You can also cast the spell using any spell slots you have of the appropriate level. Charisma is your spellcasting ability for it.
- trait_3: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_4: Deceitful Instincts
  description: You have proficiency in one of the following skills of your choice: Deception, Insight, Intimidation, Performance, or Persuasion.
- trait_5: Unsettling Presence
  description: You know the *Thaumaturgy* cantrip. Charisma is your spellcasting ability for it.

---

name: Dragonkin
id: dragonkin-1
description: Dragonkin, as their name suggests, are the humanoid descendants of Erisia's mighty elemental dragons. Like their ancestors, they are naturally powerful, wielding authority over the elements and an imposing presence befitting their heritage. Their extraordinary longevity also enables them to learn and master a wide range of skills and magics throughout their lives. Recognizing this threat, the Demon Lord made an effort to wipe out all dragonkin, leaving only a few in the world.

Pure dragonkin resemble miniature bipedal dragons, characterized by colorful scales, thick-boned horns, reptilian eyes, a powerful tail, and a pair of membranous wings on their backs. However, since the Demon Lord's purge, it has become far more common to see half-dragonkin than pure-blooded ones, though it's still rare to see either. Half-dragonkin possess horns, scales, and other features similar to those of their pure-blooded counterparts, but have human-like faces and more fleshy skin, rather than reptilian faces and scaly skin.

### Trivia: Founder of Modern Magic

Dragonkin have an innate affinity for magic and possess a great library of experience due to their extraordinary longevity, so it's only natural that one of their kind would eventually invent magic studies. The modern magic system was founded thousands of years ago by Managoras, a half-dragonkin and Erisia's first mage scholar. Prior magic had been based on folk rituals and pure instinct, and was generally treated as esotericism. However, Managoras learned many arcane secrets over the years and revolutionized magic by systematically compiling her knowledge into a field of study. She would then erect the Tower of Arcana, where she would teach magic to others for centuries before her passing.
age: Up to about 800 years on average
type: Dragon, Humanoid
size: Medium (about 4–8 feet tall), Small (about 2–4 feet tall)
speed: 30 feet, Fly equal to your Speed
settings: Erisia
tags: Area[Cone, Line], Condition[Blinded, Frightened, Prone], Damage[Acid, Cold, Fire, Psychic, Radiant, Thunder], Debuff, Forced Movement, Resistance[Acid, Cold, Fire, Psychic, Radiant, Thunder], Saving Throw[Dexterity], Shape-Shifter, Special Sense[Darkvision], Special Speed[Fly]
traits:
- trait_1: Draconic Lineage
  description: You are part of a lineage of elemental dragons. Choose a lineage from the Draconic Lineages table. Your choice affects your Breath Weapon and Damage Resistance traits as well as your appearance.

### Draconic Lineages

| Lineage | Damage Type | Breath Weapon Effect |
| :--- | :--- | :--- |
| Earth Dragon | Acid | The creature has the Prone condition. |
| Fire Dragon | Fire | The creature takes an extra 1d10 Fire damage. |
| Light Dragon | Radiant | The creature has the Blinded condition until the start of your next turn. |
| Shadow Dragon | Psychic | The creature drops whatever it is holding and has the Frightened condition until the start of your next turn. |
| Water Dragon | Cold | The creature's Speed is reduced by 30 feet until the start of your next turn. |
| Wind Dragon | Thunder | The creature is pushed up to 15 feet away. |
{: .catalog }
- trait_2: Breath Weapon
  description: When you take the Attack action on your turn, you can replace one of your attacks with an exhalation of magical energy in either a 15-foot Cone or a 30-foot Line that is 5 feet wide (choose the shape each time). Each creature in that area must make a Dexterity saving throw (DC 8 plus your Constitution modifier and Proficiency Bonus). On a failed save, a creature takes 1d10 damage of a certain type and suffers an additional effect, both determined by your Draconic Lineage trait. On a successful save, a creature takes half as much damage. This damage increases by 1d10 when you reach character levels 5 (2d10), 11 (3d10), and 17 (4d10).

  You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.
- trait_3: Damage Resistance
  description: You have Resistance to the damage type determined by your Draconic Lineage trait.
- trait_4: Darkvision
  description: You have Darkvision with a range of 60 feet.
- trait_5: Flight
  description: When you reach character level 5, your wings become strong enough to lift you off the ground. You have a Fly Speed equal to your Speed. You can't use this Fly Speed if you're wearing Medium or Heavy armor.
- trait_6: Visage
  description: As a Magic action, you can shape-shift into a Humanoid form called your visage, or back to your true form. Your visage has a specific appearance that you choose when you select this species, including your coloration, height and weight, hair length, and sex. While transformed, your Flight trait doesn't function. Transforming with this trait doesn't change your clothing, equipment, or game statistics.

---

name: Dwarf
id: dwarf-1
description: Dwarves are the denizens of the earth, born and raised in the deep, dark underground. They are perfectly adapted to subterranean life, with superb night vision and the ability to sense things by the vibrations they make in the ground. Due to the wealth of resources found underground, dwarves have also developed a robust artisan culture and are known all across Erisia for their craftsmanship.

Dwarves are short and stout, built for navigating small subterranean crevices. Among men and women alike, dwarves are muscular and often sport robust beards. They use their small size and great strength to bore tunnels through the earth by hand, mining it for its precious minerals and magical materials.

### Trivia: Eternal Grudge

Dwarves and elves share a mutual grudge that spans millennia, lasting so long because of both species' long lifespans. Though its origins have long been forgotten, few find the feud surprising. Dwarves champion mastery over stone and steel, determined to shape the world in their image, while elves revere the untouched beauty of the natural world, even worshiping it in folk religions. Such opposing ideals have fueled conflict for generations, whatever first ignited it. Several attempts have been made to unite the two species in harmony, but no truce has ever lasted longer than a few years.
age: Up to about 240 years on average
type: Humanoid (Dwarf)
size: Medium (about 4–5 feet tall), Small (about 2–4 feet tall)
speed: 30 feet
settings: Erisia
tags: Bonus[Hit Points], Buff, Resistance[Poison], Special Sense[Darkvision, Tremorsense], Special Speed[Burrow]
traits:
- trait_1: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_2: Dwarven Resilience
  description: You have Resistance to Poison damage. You also have Advantage on saving throws you make to avoid or end the Poisoned condition.
- trait_3: Dwarven Toughness
  description: Your Hit Point maximum increases by 1, and it increases by 1 again whenever you gain a level.
- trait_4: Earth Boring
  description: As a Bonus Action, you can bolster yourself with the power to bore through earth for 10 minutes. For the duration, you gain Tremorsense with a range of 60 feet and a Burrow Speed equal to half your Speed. When you burrow, you leave a 5-foot-diameter tunnel in your wake. In addition, you can burrow through solid rock, though only at a rate of 5 feet per minute.

  You can use this Bonus Action a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.
- trait_5: Powerful Build
  description: You have Advantage on any ability check you make to end the Grappled condition. You also count as one size larger when determining your carrying capacity.

---

name: Elf
id: elf-1
description: Elves are the aloof and lofty people of the forests and the stars, being born blessed with longevity and a natural affinity for magic. Many elves live in Eldarya, the Elder Woods, where they share homes among the treetops with animals and nature spirits, with whom they live in harmony. As a result of this lifestyle, elves have garnered a strange reputation in Erisia as “tree-huggers”, or so dwarven adventurers say.

According to legends, the primeval elves were not inherently magical beings. Instead, they used spirit magic and were the first spirit contractors, entering pacts with nature spirits and harnessing their powers at an age predating even the Imperial Era. As the relationship between spirits and elves deepened, elves became more intertwined with magic, eventually even passing on their patron spirits' powers to their children. In the current era, light elves inherently wield the might of the Sun and dark elves the power of the Moon. However, elven mages will still often seek a contract with a spirit in pursuit of greater magical power.

Elves are lean, lack body hair, and possess long, pointed ears. They possess conventionally beautiful appearances, having ethereal faces and delicate features. Light elves have light, warmer skin tones, ranging from peach to bronze in color. Meanwhile, dark elves have darker, cooler skin tones, ranging from browns to dark blues and purples.

### Trivia: Nature Spirits

Nature spirits are avatars of physical aspects of the world, such as lakes, mountains, and forests. A nature spirit manifests when nature roots itself in the world and grows an ego. They channel magical energy from their surroundings, growing stronger as they consolidate their identities and root themselves deeper into their fixture in the world. Nature spirits die only when their physical aspects cease to be. Elves, having formed strong symbiotic relationships with nature spirits over generations, are keen on protecting nature from outsiders in an effort to preserve their spirit allies.
age: Up to about 320 years on average
type: Humanoid (Elf)
size: Medium (about 4–7 feet tall), Small (about 2–4 feet tall)
speed: 30 feet
settings: Erisia
tags: Bonus[Damage], Buff, Damage[Force, Psychic, Radiant], Debuff, Forced Movement, Light[Bright Light, Dim Light], Proficiency[Skill], Resistance[Psychic, Radiant], Special Sense[Darkvision], Spellcaster, Temporary Hit Points
traits:
- trait_1: Elven Lineage
  description: You are part of a lineage that is embraced by nature spirits. Choose a lineage from the Elven Lineages table. You gain the level 1 benefit of that lineage. Your choice also affects your Channel Spirits and Darkvision traits as well as your appearance.

  When you reach character levels 3 and 5, you learn a higher-level spell, as shown on the table. You always have that spell prepared. You can cast it once without a spell slot, and you regain the ability to cast it in that way when you finish a Long Rest. You can also cast the spell using any spell slots you have of the appropriate level.

  Intelligence, Wisdom, or Charisma is your spellcasting ability for the spells you cast with this trait (choose the ability when you select the lineage).

### Elven Lineages

| Lineage | Level 1 | Level 3 | Level 5 |
| :--- | :--- | :--- | :--- |
| Dark Elf | You have Resistance to Psychic damage. You also know the *Dancing Lights* cantrip. | *Faerie Fire* | *Invisibility* |
| Light Elf | You have Resistance to Radiant damage. You also know the *Light* cantrip. | *Guiding Bolt* | *Misty Step* |
{: .catalog }
- trait_2: Channel Spirits
  description: As a Bonus Action, you can channel spiritual power, taking on a spirit form determined by your Elven Lineage trait. The form lasts for 1 minute or until you end it (no action required). Once you use this trait, you can't use it again until you finish a Long Rest.

  Once on each of your turns before the form ends, you can deal extra damage to one target when you deal damage to it with an attack or a spell. The extra damage equals your Proficiency Bonus, and the extra damage's type is either Psychic (if you selected the Dark Elf lineage) or Radiant (if you selected the Light Elf lineage).

  **Lunar Spirit (Dark Elf).** Your body darkens and illuminates with a misty veil of sparkling lights, resembling a clear night sky. For the duration, you shed Dim Light in a 10-foot radius, and you can move through creatures as if they were Difficult Terrain, but you take 1d10 Force damage and are moved to the nearest unoccupied space if you end your turn inside a creature. In addition, at the end of each of your turns for the duration, you gain a number of Temporary Hit Points equal to your Proficiency Bonus.

  **Solar Spirit (Light Elf).** Your body glows brightly with a mantle of searing radiance, resembling blistering sunlight. For the duration, you shed Bright Light in a 10-foot radius and Dim Light for an additional 10 feet, and creatures within 10 feet of you can't benefit from the Invisible condition. In addition, at the end of each of your turns for that duration, each creature within 10 feet of you of your choice takes Radiant damage equal to your Proficiency Bonus.
- trait_3: Darkvision
  description: You have Darkvision with a range of 60 feet (if you selected the Light Elf lineage) or 120 feet (if you selected the Dark Elf lineage).
- trait_4: Keen Senses
  description: You have proficiency in one of the following skills of your choice: Insight, Perception, or Survival.

---

name: Ettin
id: ettin-1
description: By nature of being giants, ettins tower over most common folk. However, despite their immense statures, ettins are seldom seen. They use their signature transformation magic to shrink themselves to an unassuming size, which allows them to blend into harten societies and avoid the wary eyes of their diminutive peers. Many people live their entire lives not knowing that their neighbor is an ettin.

It is said that in the Imperial Era, ettins were the pillars of the empire. They served as the grand emperor's advisors and high mages, using their boundless wisdom and powerful magic to maintain the emperor's reign. However, since the fall of the empire, ettin mages have become a rare sight, with their magic disappearing with that era.

Ettins have similar appearances to hartens, except they are multiple times their size, often reaching heights of about 15 feet. Nowadays, ettins spend most of their time shrunken to the size of a harten, blending into harten civilizations and living peaceful lives among the unknowing masses.

### Trivia: Emperor's Decree

There are several theories from the Tower of Arcana about the true reason for the disappearance of ettin magic. One such theory stems from their discoveries in ancient magic, namely a spell called *[[spells:spell-pact|Spell Pact]]*, which magically binds the very life forces of its contractors to a spellbound contract. The tower's wizards theorize that there might have existed a pact between the Grand Emperor and his court mages, which could have led to the sudden vanishment of ettin magic when the empire fell, whether directly or indirectly.
age: Up to about 240 years on average
type: Giant, Humanoid
size: Large (about 9–16 feet tall)
speed: 35 feet
settings: Erisia
tags: Bonus[Damage], Buff, Debuff, Forced Movement, Saving Throw[Strength], Shape-Shifter
traits:
- trait_1: Giant's Strength
  description: You have Advantage on Strength checks and Strength saving throws. In addition, once on each of your turns, you can deal extra damage to a target when you hit it with a Melee weapon or an Unarmed Strike. The extra damage equals your Proficiency Bonus, and the extra damage's type is the same as the weapon's or Unarmed Strike's type.
- trait_2: Large Build
  description: Due to your size, you can only wear clothing and armor fitted for creatures of your size. You can wield weapons and manipulate objects that are made for creatures of a smaller size than you, but you have Disadvantage on any attack rolls and ability checks you make with them.
- trait_3: Mighty Hurl
  description: When you take the Attack action on your turn, you can replace one of your attacks with hurling a creature. Choose a creature within your reach that is at least one size smaller than you. That creature must succeed on a Strength saving throw (DC 8 plus your Strength modifier and Proficiency Bonus) or be moved to an unoccupied space of your choice within a certain distance of you. The distance equals five times your Strength modifier (minimum of 10 feet).

  You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.
- trait_4: Transformation Magic
  description: As a Bonus Action, you can shape-shift to change your size to Medium. This transformation doesn't change your weight, and your Giant's Strength and Large Build traits don't function for its duration. Your transformation ends if you have the Incapacitated condition or die, or if you end it as a Bonus Action, provided you're in a big enough space.
  
  Whenever you finish a Short or Long Rest, you can touch a number of Large or smaller objects up to your Proficiency Bonus, inscribing a rune on each one. To be eligible, an object must be a weapon, a suit of armor, a Shield, a piece of jewelry, or something else you can wear or hold in a hand. Your rune remains on an object until you finish a Short or Long Rest.

  When you shape-shift with this trait, each object inscribed with a rune changes size to match yours; you can wield or manipulate an affected object as normal. This doesn't change an affected object's weight. A piece of ammunition used to make a ranged attack roll with an affected weapon temporarily changes size to match the weapon's. The ammunition returns to normal size immediately after it hits or misses a target. When your transformation ends, each affected object returns to its normal size, provided it's in a big enough space.

---

name: Goblin
id: goblin-1
description: Notorious across all of Erisia, goblins are known as general nuisances to adventurers and the Demonic Empire alike. Adventurers often underestimate goblins, but they are numerous and tricky to pin down in a skirmish. Many inexperienced and unprepared adventurers are quickly overwhelmed by goblin ambush parties, often losing their money, equipment, and even their lives at the hands of creatures they deemed insignificant. Indeed, while the wider world considers goblins primitive and unintelligent, goblins are, in fact, not only cunning but also possess great tenacity and ingenuity rivalling even those of hartens. However, there is some truth behind the prevailing opinion of goblins, as they tend to lack emotional control. They often act on raw impulse, whether it be out of anger, hunger, greed, or some other impetus, sometimes plunging them into dire situations of their own creation.

Goblins possess strong bonds with their communities and often rely on those bonds when individual effort fails. Sometimes, a goblin clan might even be led by a hobgoblin, also known as a goblin king, making them even more coordinated and dangerous to adventurers. It is unknown exactly how hobgoblins come to be, but it has been observed that in times of desperation, a goblin might evolve into a hobgoblin and lead their clan to prosperity, utilizing their enhanced physical abilities and intelligence for the betterment of their community.

Goblins are typically short and lean, possess large, pointed noses and long, pointed ears, and have mouths full of sharp teeth. Their skin color is typically green, but can also be a variety of colors, such as blue, red, yellow, or white. Hobgoblins appear identical to regular goblins, except that they are taller and more muscular, making them obvious in a horde of goblins as they tower over their peers.

### Trivia: Rite of Morkulz

Goblin clans engage in many activities together to strengthen their bonds, but the most important of them all is the Rite of Morkulz, named after the mythical goblin king who supposedly founded it. As part of the annual rite, each member of the clan puts their blood in a bowl, and the bowl is passed around to each clan member to take a sip from. To goblins, the sharing of blood during the rite is akin to forging unbreakable familial bonds.
age: Up to about 20 years on average
type: Humanoid (Goblinoid)
size: Medium (about 4–5 feet tall), Small (about 2–4 feet tall)
speed: 30 feet
settings: Erisia
tags: Bonus[Ability Check, Attack, Saving Throw], Monstrous, Special Sense[Darkvision]
traits:
- trait_1: Coordinated Maneuver
  description: When you hit a creature with an attack roll, you can choose a willing ally within 30 feet of you who can see or hear you. That ally can use its Reaction to move up to half its Speed without provoking Opportunity Attacks from the target of your attack. You can use this benefit only once on each of your turns.

  You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Short or Long Rest.
- trait_2: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_3: Nimble Escape
  description: You can take the Disengage or Hide action as a Bonus Action.
- trait_4: Strength in Unity
  description: If you fail a D20 Test, you can gain a bonus to the roll equal to the number of allies you can see within 30 feet of you who don't have the Incapacitated condition (maximum bonus of +5).

  Once you use this trait, you can't use it again until you finish a Short or Long Rest.

---

name: Hobgoblin
id: hobgoblin-1
description: Hobgoblins arise from times of hardship for the sole purpose of leading their clans to prosperity. Specifically, as determined by the archlich and Demon Lord's royal mage, Igris del Karne, through brutal experimentation, a goblin subject to enough stress has a chance to unlock latent genes in its body, triggering a sudden development in mental and physical capacity as well as the ability to exert limited control over its fellow goblins. This organization of leadership exponentially improves a goblin clan's chance of survival in the short term, but also paints a target on them for adventurers and rival clans.
age: Up to about 60 years on average
type: Humanoid (Goblinoid)
size: Medium (about 4–7 feet tall)
speed: 30 feet
evolution: true
note_evolution: Evolves from a Level 5+ [[species:goblin-1|Goblin]] with 5 Exhaustion levels
settings: Erisia
tags: Bonus[Ability Check, Attack, Saving Throw], Buff, Monstrous, Special Sense[Darkvision], Spellcaster
traits:
- trait_1: Coordinated Maneuver
  description: When you hit a creature with an attack roll, you can choose a willing ally within 30 feet of you who can see or hear you. That ally can use its Reaction to move up to half its Speed without provoking Opportunity Attacks from the target of your attack. You can use this benefit only once on each of your turns.

  You can use this trait a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Short or Long Rest.
- trait_2: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_3: King's Command
  description: You can cast the *Suggestion* spell without requiring spell components or Concentration (no action required), targeting a Goblinoid that isn't a Hobgoblin. Intelligence, Wisdom, or Charisma is your spellcasting ability for it (choose the ability when you evolve into this species).

  Once you use this trait, you can't use it again until you finish a Short or Long Rest.
- trait_4: Nimble Escape
  description: You can take the Disengage or Hide action as a Bonus Action.
- trait_5: One for All
  description: You can take the Help action as a Bonus Action. You can do so a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.

  When you take the Help action with this trait, you can choose one of the following options:

  **Coordinated Attack.** When you take the Help action to assist an ally's attack roll against an enemy, you can take a Reaction to make one attack or Unarmed Strike against that enemy immediately after an ally makes an attack roll against the enemy.

  **Coordinated Effort.** When you take the Help action to assist an ally's ability check, that ally gains a bonus to the next ability check they make before the start of your next turn with the chosen skill or tool. The bonus equals your Proficiency Bonus.
- trait_6: Royal Authority
  description: You have Advantage on saving throws you make to avoid or end the Charmed condition.
- trait_7: Strength in Unity
  description: If you fail a D20 Test, you can gain a bonus to the roll equal to the number of allies you can see within 30 feet of you who don't have the Incapacitated condition (maximum bonus of +5).

  Once you use this trait, you can't use it again until you finish a Short or Long Rest.

---

name: Orc
id: orc-1
description: Orcs make up the majority of the Demonic Empire's citizens, serving as its primary military force. They were originally part of a nomadic Ghor Haruk empire that roamed the world on wyvern-back, led by Ghoran Khan. However, when the Demon Lord invoked a Kai Khorigan and handily defeated Ghoran Khan, nearly the entirety of the khan's empire became absorbed into the Demonic Empire as the price of victory. Several factions refused subservience to the Demon Lord and broke off into clans that now roam various parts of Erisia. The largest of these is the Hari Kar clan, which wanders the Bronzen Prairie.

Orcs respect strength and glory, with warfare being intertwined with their culture. From infancy, orcish children are trained and pushed to the limit to become excellent warriors, and they often grow to become terrifying combatants. Despite their cultural beliefs, orcs do not necessarily look down on the weak, nor are the strong obligated to carry the feeble. Instead, it is expected that the strong help the weak become strong themselves, and only when those weaklings refuse to help themselves are they abandoned by society.

Orcs are tough-bodied, naturally muscular, colorfully skinned individuals with large tusks jutting from their lower jaws. Typically, orcs have green skin, but their skin tones can vary from red to apricot to even pale white.

### Trivia: Kai Khorigan

In orcish culture, might makes right. One manifestation of this belief is their duels of honor, known as Kai Khorigan. For almost any reason, ranging from small slights to bitter grudges to even avoiding punishment for crimes, an orc can invoke a Kai Khorigan and demand a price from another individual. The challenged can, in turn, demand their own price, and the two will duel until one surrenders or can no longer fight. The winner takes their price, whether from the loser or from the loser's family if they died in combat. Technically speaking, an orc can refuse a Kai Khorigan, but doing so paints them as a coward to all of their peers, a social death sentence in orc society.
age: Up to about 60 years on average
type: Humanoid (Orc)
size: Medium (about 5–8 feet tall)
speed: 30 feet
settings: Erisia
tags: Bonus[Damage, Speed], Monstrous, Revival, Special Sense[Darkvision], Temporary Hit Points
traits:
- trait_1: Adrenaline Rush
  description: You can take the Dash action as a Bonus Action. When you do so, you gain a number of Temporary Hit Points equal to your Proficiency Bonus.

  You can use this Bonus Action a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Short or Long Rest.
- trait_2: Blood Rage
  description: While you're Bloodied, your Speed increases by 10 feet. In addition, once on each of your turns while you're Bloodied, you can deal extra damage to a target when you hit it with a Melee weapon or an Unarmed Strike. The extra damage equals your Proficiency Bonus, and the extra damage's type is the same as the weapon's or Unarmed Strike's type.
- trait_3: Darkvision
  description: You have Darkvision with a range of 120 feet.
- trait_4: Relentless Endurance
  description: When you are reduced to 0 Hit Points but not killed outright, you can drop to 1 Hit Point instead. Once you use this trait, you can't do so again until you finish a Long Rest.

---

name: Seelie
id: seelie-1
description: Hailing from the Feywood, seelies are miniature flying tricksters and the quintessential fey. Each one is born when a Feyrose, a special flower that grows exclusively in the Feywood, blooms, emerging from its center when the flower's petals unfurl. Seelies are naturally playful and mischievous, and use their innate magic to play pranks on wandering adventurers in the Feywood.

Seelies have a variety of different appearances, ranging from looking like miniature elves to insect-like humanoids to even plants. One feature shared by all seelies is their insectoid wings, though even these are highly varied. Most seelies have large, colorful wings like butterflies and moths, with patterns unique to each individual, but many have translucent wings resembling those of dragonflies and bees. Regardless, with their child-like appearances and large, beady eyes, seelies are considered cute by many.

### Trivia: Secret Kingdom of Ceflore

Deep in the Feywood exists a hidden kingdom ruled by the Seelie Queen, the magical kingdom of Ceflore. The Seelie Queen and her Vernal Court enforce the secrecy of the kingdom and together work to protect seelies from the dangers that exist beyond the edge of the forest. Thanks to their efforts, little is known about seelies, with many common folk even considering stories about them and the Feywood legend.
age: Up to about 80 years on average
type: Fey, Humanoid
size: Small (about 2–4 feet tall)
speed: 30 feet, Fly equal to your Speed
settings: Erisia
tags: Buff, Condition[Invisible], Special Speed[Fly], Spellcaster
traits:
- trait_1: Fey Ancestry
  description: You have Advantage on saving throws you make to avoid or end the Charmed condition.
- trait_2: Flight
  description: When you reach character level 5, you grow a pair of insectoid wings on your back. You have a Fly Speed equal to your Speed. You can't use this Fly Speed if you're wearing Medium or Heavy armor.
- trait_3: Seelie Magic
  description: You know the *Dancing Lights* and *Druidcraft* cantrips. When you reach certain character levels, you learn the *Faerie Fire* (character level 3) and *Invisibility* (character level 5) spells. You always have those spells prepared. You can cast each of these spells without expending a spell slot. Once you cast either spell in this way, you can't cast that spell in this way again until you finish a Long Rest. You can also cast these spells using spell slots you have of the appropriate level.

  Intelligence, Wisdom, or Charisma is your spellcasting ability for the spells you cast with this trait (choose the ability when you select this species).
- trait_4: Vanishing Trick
  description: Immediately after you take damage, you can take a Reaction to have the Invisible condition until the end of your next turn, or until you make an attack roll, deal damage, or cast a spell. As part of this Reaction, you can move up to half your Speed without provoking Opportunity Attacks.

  You can use this Reaction a number of times equal to your Proficiency Bonus, and you regain all expended uses when you finish a Long Rest.

---

name: Troll
id: troll-1
description: Trolls are tribal folk who possess robust physiques and extreme regenerative abilities. Being more resilient than almost any other species, trolls have established homes in nearly every biome in Erisia, except for extremely hot environments like the Sea of Fire. In the past, hartens and trolls had a strained relationship, as hartens would indiscriminately attack trolls, mistaking them for monsters due to their immense stature, imposing appearances, and monstrous regeneration. However, since trolls are resilient and relatively patient, tensions eventually smoothed over. Nowadays, trolls are generally known for their work as wandering shamans in harten societies, using bizarre blood rites to tell and shift fortunes.

Trolls are tall individuals, typically with lean builds rather than muscular ones. They typically have green skin tones, but also other cool colors such as blue or purple. At a glance, they might resemble orcs. However, their most distinguishing features are their giant tusks, which curve far out of their lower jaws like an elephant's tusks. To trolls, the longer one's tusks, the more noble the individual. Special care is given to these tusks, which are often also adorned with jewelry and painted designs.

### Trivia: Yaksin Haji

Due to their regenerative abilities, trolls rarely die from external causes. Instead, their bodies have an invisible internal timer. Once a troll approaches the end of this timer, their regenerative abilities begin to fail them. Wounds begin to close in strange ways, forming unusual and often extremely painful growths, and large-scale regeneration may even result in the budding of new limbs. As a result, unlike their younger selves, older trolls often work hard to preserve their bodies, despite being just as strong as they were in their primes. However, injuries are inevitable, and an old troll will eventually suffer crippling pain as its body fails. Thus, troll culture has developed a funerary rite of fire, called Yaksin Haji, in which an individual is given an anaesthetic extract from the frostroot flower and burned on an altar to grant them a peaceful death.
age: Up to about 300 years on average
type: Giant, Humanoid
size: Medium (about 6–8 feet tall)
speed: 35 feet
settings: Erisia
tags: Buff, Healing, Resistance[Poison], Special Sense[Darkvision]
traits:
- trait_1: Darkvision
  description: You have Darkvision with a range of 60 feet.
- trait_2: Powerful Build
  description: You have Advantage on any ability check you make to end the Grappled condition. You also count as one size larger when determining your carrying capacity.
- trait_3: Regeneration
  description: While you're Bloodied, you regain Hit Points equal to your Proficiency Bonus at the start of each of your turns. If you take Acid or Fire damage, this trait doesn't function on your next turn. This trait also doesn't function if you have 0 Hit Points and aren't Stable.
- trait_4: Troll Resilience
  description: You have Resistance to Poison damage. You also have Advantage on saving throws you make to avoid or end the Poisoned condition.
- trait_5: Vital Surge
  description: As a Bonus Action, you can roll a number of d6s equal to two times your Proficiency Bonus and regain a number of Hit Points equal to the roll's total. Once you use this trait, you can't do so again until you finish a Long Rest, and your Regeneration trait doesn't function until you finish a Short or Long Rest.

---
