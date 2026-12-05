name: Dwarf
description: Dwarves are the denizens of the earth, born and raised in the deep, dark underground. They are perfectly adapted to subterranean life, with superb night vision and the ability to sense things by the vibrations they make in the ground. Due to the wealth of resources found underground, dwarves have also developed a robust artisan culture and are known all across Erisia for their craftsmanship.

Dwarves are short and stout, built for navigating small subterranean crevices. Among men and women alike, dwarves are muscular and often sport robust beards. They use their small size and great strength to bore tunnels through the earth by hand, mining it for its precious minerals and magical materials.

### Trivia: Eternal Grudge

Dwarves and elves share a mutual grudge that spans millennia, lasting so long because of both species’ long lifespans. Though its origins have long been forgotten, few find the feud surprising. Dwarves champion mastery over stone and steel, determined to shape the world in their image, while elves revere the untouched beauty of the natural world, even worshiping it in folk religions. Such opposing ideals have fueled conflict for generations, whatever first ignited it. Several attempts have been made to unite the two species in harmony, but no truce has ever lasted longer than a few years.
age: Up to about 240 years on average
type: Humanoid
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

name: Troll
description: Trolls are tribal folk who possess robust physiques and extreme regenerative abilities. Being more resilient than almost any other species, trolls have established homes in nearly every biome in Erisia, except for extremely hot environments like the Sea of Fire. In the past, hartens and trolls had a strained relationship, as hartens would indiscriminately attack trolls, mistaking them for monsters due to their immense stature, imposing appearances, and monstrous regeneration. However, since trolls are resilient and relatively patient, tensions eventually smoothed over. Nowadays, trolls are generally known for their work as wandering shamans in harten societies, using bizarre blood rites to tell and shift fortunes.

Trolls are tall individuals, typically with lean builds rather than muscular ones. They typically have green skin tones, but also other cool colors such as blue or purple. At a glance, they might resemble orcs. However, their most distinguishing features are their giant tusks, which curve far out of their lower jaws like an elephant’s tusks. To trolls, the longer one’s tusks, the more noble the individual. Special care is given to these tusks, which are often also adorned with jewelry and painted designs.

### Trivia: Yaksin Haji

Due to their regenerative abilities, trolls rarely die from external causes. Instead, their bodies have an invisible internal timer. Once a troll approaches the end of this timer, their regenerative abilities begin to fail them. Wounds begin to close in strange ways, forming unusual and often extremely painful growths, and large-scale regeneration may even result in the budding of new limbs. As a result, unlike their younger selves, older trolls often work hard to preserve their bodies, despite being just as strong as they were in their primes. However, injuries are inevitable, and an old troll will eventually suffer crippling pain as its body fails. Thus, troll culture has developed a funerary rite of fire, called Yaksin Haji, in which an individual is given an anaesthetic extract from the frostroot flower and burned on an altar to grant them a peaceful death.
age: Up to about 300 years on average
type: Giant, Humanoid
size: Medium (about 6–8 feet tall)
speed: 35 feet
settings: Erisia
tags: Buff, Healing, Monstrous, Resistance[Poison], Special Sense[Darkvision]
traits:
- trait_1: Darkvision
  description: You have Darkvision with a range of 60 feet.
- trait_2: Powerful Build
  description: You have Advantage on any ability check you make to end the Grappled condition. You also count as one size larger when determining your carrying capacity.
- trait_3: Regeneration
  description: While you’re Bloodied, you regain Hit Points equal to your Proficiency Bonus at the start of each of your turns. If you take Acid or Fire damage, this trait doesn’t function on your next turn. This trait also doesn’t function if you have 0 Hit Points and are not Stable.
- trait_4: Troll Resilience
  description: You have Resistance to Poison damage. You also have Advantage on saving throws you make to avoid or end the Poisoned condition.
- trait_5: Vital Surge
  description: As a Bonus Action, you can roll a number of d4s equal to two times your Proficiency Bonus. You regain a number of Hit Points equal to the roll’s total. Once you use this trait, you can't do so again until you finish a Long Rest, and your Regeneration trait doesn't function until you finish a Short or Long Rest.

---

name: Beastfolk
description: Ignored, because this species has subspecies.
settings: Erisia

---

name: Bearfolk
description: Big, strong, and fond of honey.
type: Humanoid
size: Medium
speed: 30 feet
parent: Beastfolk
settings: Erisia
traits:
- trait_1: Thick Fur
  description: You have Resistance to Cold damage.

---

name: Zombie
description: A species alteration that changes you into an undead.
alteration: true
traits:
- trait_1: Rotting Flesh
  description: You have Vulnerability to Radiant damage.

---

name: Broken Test
description: Two categories at once.
parent: Beastfolk
alteration: true
