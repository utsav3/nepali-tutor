from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.database import Lesson
from app.database import async_session_maker


INITIAL_LESSONS = [
    # Complete Alphabet lessons
    {
        "title": "Nepali Vowels - Part 1 (स्वरहरू)",
        "category": "alphabet",
        "level": 1,
        "order_index": 1,
        "content": """# Nepali Vowels - Part 1 (स्वरहरू)

🎉 Welcome to your first lesson! Let's learn the basic Nepali vowels.

## Short Vowels:
- **अ** (a) - like 'a' in 'father' 
  - Example: अनार (anaar) = pomegranate 🍎
- **इ** (i) - like 'i' in 'sit'
  - Example: इमली (imli) = tamarind
- **उ** (u) - like 'u' in 'put'
  - Example: उल्लू (ullu) = owl 🦉

## Long Vowels:
- **आ** (aa) - like 'aa' in 'father' (longer)
  - Example: आमा (aama) = mother 👩
- **ई** (ii) - like 'ee' in 'see'
  - Example: ईश्वर (ishwar) = god
- **ऊ** (uu) - like 'oo' in 'food'
  - Example: ऊन (un) = wool 🧶

## Fun Activity:
Try saying each vowel 5 times! Can you feel the difference between short and long vowels? 🎵

Remember: Long vowels take more time to say! ⏰"""
    },
    {
        "title": "Nepali Vowels - Part 2 (स्वरहरू)",
        "category": "alphabet",
        "level": 1,
        "order_index": 2,
        "content": """# Nepali Vowels - Part 2 (स्वरहरू)

Great job so far! Now let's learn more vowels. 🌟

## Compound Vowels:
- **ए** (e) - like 'ay' in 'bay'
  - Example: एक (ek) = one 1️⃣
- **ऐ** (ai) - like 'ai' in 'aisle'
  - Example: ऐना (ainaa) = mirror 🪞
- **ओ** (o) - like 'o' in 'go'
  - Example: ओठ (oth) = lips 👄
- **औ** (au) - like 'ow' in 'cow'
  - Example: औषधि (aushadhi) = medicine 💊

## Special Vowels:
- **अं** (am) - nasal sound
  - Example: अंक (anka) = number
- **अः** (ah) - visarga (breathy sound)
  - Example: दुःख (dukha) = sadness

## Challenge Time! 🎯
Can you say all 12 vowels in order? Try it with your AI tutor!

अ आ इ ई उ ऊ ए ऐ ओ औ अं अः"""
    },
    {
        "title": "Ka-Varga Consonants (क वर्ग)",
        "category": "alphabet",
        "level": 2,
        "order_index": 3,
        "content": """# Ka-Varga Consonants (क वर्ग)

Let's learn the first group of consonants! These are called "Ka-Varga" 📚

## Velar Consonants (throat sounds):
- **क** (ka) - like 'k' in 'kite'
  - कमल (kamal) = lotus 🪷
- **ख** (kha) - aspirated 'k' (with breath)
  - खाना (khaanaa) = food 🍽️
- **ग** (ga) - like 'g' in 'go'
  - गाई (gaai) = cow 🐄
- **घ** (gha) - aspirated 'g'
  - घर (ghar) = house 🏠
- **ङ** (nga) - like 'ng' in 'sing'
  - अङ्ग (anga) = body part

## Fun Words to Practice:
- खगोल (khagol) = astronomy ⭐
- गुलाफ (gulaph) = rose 🌹

## Pro Tip! 💡
Aspirated letters (ख, घ) have a breathy "h" sound after them. Try putting your hand in front of your mouth - you should feel air!"""
    },
    {
        "title": "Cha-Varga Consonants (च वर्ग)",
        "category": "alphabet",
        "level": 2,
        "order_index": 4,
        "content": """# Cha-Varga Consonants (च वर्ग)

Time for palatal consonants! (Made with your tongue touching the roof of your mouth) 👅

## Palatal Consonants:
- **च** (cha) - like 'ch' in 'chair'
  - चरा (chara) = bird 🐦
- **छ** (chha) - aspirated 'ch'
  - छाता (chhaataa) = umbrella ☂️
- **ज** (ja) - like 'j' in 'jump'
  - जल (jal) = water 💧
- **झ** (jha) - aspirated 'j'
  - झण्डा (jhandaa) = flag 🚩
- **ञ** (ña) - like 'ny' in 'canyon'
  - अञ्जना (añjanaa) = a name

## Cool Words:
- चम्चा (chamchaa) = spoon 🥄
- जादू (jaadu) = magic ✨
- छाती (chhaati) = chest

Try saying these fast! Can you do it? 🏃‍♂️💨"""
    },
    {
        "title": "Ta-Varga Consonants (ट वर्ग)",
        "category": "alphabet",
        "level": 2,
        "order_index": 5,
        "content": """# Ta-Varga Consonants (ट वर्ग)

Let's learn retroflex consonants! (Tongue curls back) 😛

## Retroflex Consonants:
- **ट** (ṭa) - like 't' but with tongue curled back
  - टमाटर (ṭamaaṭar) = tomato 🍅
- **ठ** (ṭha) - aspirated ट
  - ठूलो (ṭhulo) = big 📏
- **ड** (ḍa) - retroflex 'd'
  - डम्रु (ḍamru) = drum 🥁
- **ढ** (ḍha) - aspirated ड
  - ढोका (ḍhokaa) = door 🚪
- **ण** (ṇa) - retroflex 'n'
  - कण (kaṇa) = particle

## Fun Practice:
- टोपी (ṭopi) = hat 🎩
- डन्डा (ḍanḍaa) = stick 

Remember: Curl your tongue back for these sounds! 🎭"""
    },
    {
        "title": "Ta-Varga Dental Consonants (त वर्ग)",
        "category": "alphabet",
        "level": 2,
        "order_index": 6,
        "content": """# Ta-Varga Dental Consonants (त वर्ग)

Now for dental consonants! (Touch your teeth with tongue) 🦷

## Dental Consonants:
- **त** (ta) - tongue touches teeth
  - तारा (taaraa) = star ⭐
- **थ** (tha) - aspirated त
  - थाल (thaal) = plate 🍽️
- **द** (da) - dental 'd'
  - दाल (daal) = lentils
- **ध** (dha) - aspirated द
  - धनु (dhanu) = bow 🏹
- **न** (na) - like 'n' in 'no'
  - नाक (naak) = nose 👃

## Popular Words:
- दिन (din) = day ☀️
- रात (raat) = night 🌙
- तीन (tin) = three 3️⃣

Challenge: What's the difference between ट and त? Ask your AI tutor! 🤖"""
    },
    {
        "title": "Pa-Varga Consonants (प वर्ग)",
        "category": "alphabet",
        "level": 2,
        "order_index": 7,
        "content": """# Pa-Varga Consonants (प वर्ग)

Labial consonants time! (Use your lips) 👄

## Labial Consonants:
- **प** (pa) - like 'p' in 'pat'
  - पानी (paani) = water 💧
- **फ** (pha) - aspirated 'p'
  - फूल (phul) = flower 🌸
- **ब** (ba) - like 'b' in 'bat'
  - बाघ (baagh) = tiger 🐅
- **भ** (bha) - aspirated 'b'
  - भात (bhaat) = cooked rice 🍚
- **म** (ma) - like 'm' in 'mom'
  - माया (maayaa) = love ❤️

## Sweet Words:
- पेट (peṭ) = stomach 
- बाबा (baabaa) = father 👨
- माला (maalaa) = garland 🌺

You're almost done with consonants! 🎊"""
    },
    {
        "title": "Ya-Ra-La-Va Consonants (य-र-ल-व)",
        "category": "alphabet",
        "level": 2,
        "order_index": 8,
        "content": """# Ya-Ra-La-Va Consonants

Semi-vowels and liquids! These flow smoothly. 🌊

## Semi-Vowels:
- **य** (ya) - like 'y' in 'yes'
  - युवा (yuvaa) = youth 👦
- **र** (ra) - rolled 'r' (trill it!)
  - रङ (raṅ) = color 🎨
- **ल** (la) - like 'l' in 'love'
  - लामो (laamo) = long 📏
- **व** (va) - like 'v' or 'w'
  - वन (van) = forest 🌲

## Common Words:
- यो (yo) = this ☝️
- राम्रो (raamro) = good 👍
- लाल (laal) = red 🔴

Pro tip: Roll your र like a Spanish 'r'! Rrrrr! 🎵"""
    },
    {
        "title": "Sha-Sa-Ha Consonants (श-स-ह)",
        "category": "alphabet",
        "level": 2,
        "order_index": 9,
        "content": """# Sha-Sa-Ha Consonants

The sibilants and aspirate! Final consonant group! 🎉

## Sibilants:
- **श** (sha) - like 'sh' in 'ship'
  - शान्ति (shaanti) = peace ☮️
- **ष** (ṣa) - retroflex 'sh'
  - षड्यन्त्र (ṣaḍyantra) = conspiracy
- **स** (sa) - like 's' in 'sun'
  - साथी (saathi) = friend 👫
- **ह** (ha) - like 'h' in 'hello'
  - हात (haat) = hand ✋

## Special Consonants:
- **क्ष** (kṣa) - combination क् + ष
  - क्षमा (kṣamaa) = forgiveness
- **त्र** (tra) - combination त् + र
  - मित्र (mitra) = friend
- **ज्ञ** (gya) - combination ज् + ञ
  - ज्ञान (gyaan) = knowledge 📚

🎊 Congratulations! You learned all 36 Nepali consonants! You're amazing! 🌟"""
    },
    {
        "title": "All 36 Nepali Consonants Reference",
        "category": "alphabet",
        "level": 3,
        "order_index": 10,
        "content": """# All 36 Nepali Consonants (व्यञ्जनहरू)

Complete reference guide to ALL Nepali consonants! 📚✨

## क-वर्ग (Ka-varga) - 5 consonants:
**क** (ka) - कमल (kamal) = lotus
**ख** (kha) - खाना (khaanaa) = food
**ग** (ga) - गाई (gaai) = cow
**घ** (gha) - घर (ghar) = house
**ङ** (nga) - अङ्ग (anga) = body part

## च-वर्ग (Cha-varga) - 5 consonants:
**च** (cha) - चरा (chara) = bird
**छ** (chha) - छाता (chhaataa) = umbrella
**ज** (ja) - जल (jal) = water
**झ** (jha) - झण्डा (jhandaa) = flag
**ञ** (ña) - अञ्जना (añjanaa) = name

## ट-वर्ग (Retroflex Ta-varga) - 5 consonants:
**ट** (ṭa) - टमाटर (ṭamaaṭar) = tomato
**ठ** (ṭha) - ठूलो (ṭhulo) = big
**ड** (ḍa) - डम्रु (ḍamru) = drum
**ढ** (ḍha) - ढोका (ḍhokaa) = door
**ण** (ṇa) - कण (kaṇa) = particle

## त-वर्ग (Dental Ta-varga) - 5 consonants:
**त** (ta) - तारा (taaraa) = star
**थ** (tha) - थाल (thaal) = plate
**द** (da) - दाल (daal) = lentils
**ध** (dha) - धनु (dhanu) = bow
**न** (na) - नाक (naak) = nose

## प-वर्ग (Pa-varga) - 5 consonants:
**प** (pa) - पानी (paani) = water
**फ** (pha) - फूल (phul) = flower
**ब** (ba) - बाघ (baagh) = tiger
**भ** (bha) - भात (bhaat) = rice
**म** (ma) - माया (maayaa) = love

## अन्तस्थ (Antastha - Semi-vowels) - 4 consonants:
**य** (ya) - युवा (yuvaa) = youth
**र** (ra) - रङ (raṅ) = color
**ल** (la) - लामो (laamo) = long
**व** (va) - वन (van) = forest

## ऊष्म (Ushma - Sibilants) - 4 consonants:
**श** (sha) - शान्ति (shaanti) = peace
**ष** (ṣa) - षड्यन्त्र (ṣaḍyantra) = conspiracy
**स** (sa) - साथी (saathi) = friend
**ह** (ha) - हात (haat) = hand

## संयुक्त अक्षर (Conjunct Consonants) - 3 common:
**क्ष** (kṣa) - क्षमा (kṣamaa) = forgiveness
**त्र** (tra) - मित्र (mitra) = friend
**ज्ञ** (gya) - ज्ञान (gyaan) = knowledge

---

## Complete List in Order:
क ख ग घ ङ (5)
च छ ज झ ञ (5)
ट ठ ड ढ ण (5)
त थ द ध न (5)
प फ ब भ म (5)
य र ल व (4)
श ष स ह (4)
क्ष त्र ज्ञ (3)

**Total: 36 consonants + 3 conjuncts = 39!** 🎉

🏆 You now know the complete Nepali consonant system! Print this as your reference guide! 📄"""
    },
    
    # Numbers
    {
        "title": "Numbers 1-10 (संख्याहरू)",
        "category": "numbers",
        "level": 1,
        "order_index": 11,
        "content": """# Numbers 1-10 (संख्याहरू)

Let's count in Nepali! 🔢

## Numbers (Nepali Script):
१. एक (ek) - one 1️⃣
२. दुई (dui) - two 2️⃣
३. तीन (tin) - three 3️⃣
४. चार (chaar) - four 4️⃣
५. पाँच (paanch) - five 5️⃣
६. छ (chha) - six 6️⃣
७. सात (saat) - seven 7️⃣
८. आठ (aath) - eight 8️⃣
९. नौ (nau) - nine 9️⃣
१०. दस (das) - ten 🔟

## Fun Practice Game: 🎮
Count your fingers! Count toys around you!
- म एक सेब देख्छु (ma ek seb dekhchhu) = I see one apple
- म दुई कुर्सी देख्छु (ma dui kursi dekhchhu) = I see two chairs

Can you count to 10 backwards? Try it! 🎯"""
    },
    {
        "title": "Numbers 11-20 (संख्याहरू)",
        "category": "numbers",
        "level": 1,
        "order_index": 12,
        "content": """# Numbers 11-20 (संख्याहरू)

Ready for bigger numbers? Let's go! 🚀

## Numbers 11-20:
११. एघार (eghaar) - eleven
१२. बाह्र (baahra) - twelve
१३. तेह्र (tehra) - thirteen
१४. चौध (chaudha) - fourteen
१५. पन्ध्र (pandhra) - fifteen
१६. सोह्र (sohra) - sixteen
१७. सत्र (satra) - seventeen
१८. अठार (aṭhāra) - eighteen
१९. उन्नाइस (unnaais) - nineteen
२०. बीस (bis) - twenty

## Pattern Recognition: 🧩
Notice how many end in similar sounds?
- तेह्र (tehra), चौध (chaudha), पन्ध्र (pandhra)

Try counting from 1 to 20! Time yourself! ⏱️"""
    },
    {
        "title": "Numbers 20-100 (संख्याहरू)",
        "category": "numbers",
        "level": 2,
        "order_index": 13,
        "content": """# Big Numbers (संख्याहरू)

Let's learn to count by tens! 💯

## Tens:
२०. बीस (bis) - twenty
३०. तीस (tis) - thirty
४०. चालीस (chaalis) - forty
५०. पचास (pachaas) - fifty
६०. साठी (saathi) - sixty
७०. सत्तरी (sattari) - seventy
८०. अस्सी (assi) - eighty
९०. नब्बे (nabbe) - ninety
१००. एक सय (ek saya) - one hundred 💯

## How to make other numbers:
- २१ = एक्काइस (ekkais) = 21
- २२ = बाइस (baais) = 22
- २५ = पच्चीस (pachchis) = 25

## Challenge: 🎯
How old are you in Nepali? Can you say it? 
- म ___ वर्षको छु (ma ___ varshako chhu) = I am ___ years old"""
    },
    {
        "title": "Complete Nepali Alphabet Chart",
        "category": "alphabet",
        "level": 3,
        "order_index": 10,
        "content": """# Complete Nepali Alphabet Chart 📋

Your complete reference guide! 🌟

## All Vowels (स्वरहरू) - 12 Total:

**Short Vowels:**
- अ (a) - आ (ā)
- इ (i) - ई (ī) 
- उ (u) - ऊ (ū)

**Compound Vowels:**
- ए (e) - ऐ (ai)
- ओ (o) - औ (au)

**Special:**
- अं (aṃ) - अः (aḥ)

## All Consonants (व्यञ्जनहरू) - 36 Total:

**क-वर्ग (Ka-varga):**
क ख ग घ ङ
(ka kha ga gha ṅa)

**च-वर्ग (Cha-varga):**
च छ ज झ ञ
(cha chha ja jha ña)

**ट-वर्ग (Retroflex Ta-varga):**
ट ठ ड ढ ण
(ṭa ṭha ḍa ḍha ṇa)

**त-वर्ग (Dental Ta-varga):**
त थ द ध न
(ta tha da dha na)

**प-वर्ग (Pa-varga):**
प फ ब भ म
(pa pha ba bha ma)

**Semi-vowels:**
य र ल व
(ya ra la va)

**Sibilants & Aspirate:**
श ष स ह
(śa ṣa sa ha)

**Conjuncts (Common combinations):**
क्ष (kṣa) = क् + ष
त्र (tra) = त् + र
ज्ञ (jña) = ज् + ञ

## Vowel Signs (मात्राहरू):
When vowels are added to consonants:
- का (kā) - कि (ki) - की (kī)
- कु (ku) - कू (kū)
- के (ke) - कै (kai)
- को (ko) - कौ (kau)

## Numbers (Devanagari):
० १ २ ३ ४ ५ ६ ७ ८ ९
(0 1 2 3 4 5 6 7 8 9)

🎯 **You've learned all 48 letters of the Nepali alphabet! You're amazing!** 🏆

Print this page as your reference guide! 📄"""
    },
    
    # Stories Section
    {
        "title": "The Clever Monkey (चालाक बाँदर)",
        "category": "stories",
        "level": 1,
        "order_index": 13,
        "content": """# The Clever Monkey 🐵 (चालाक बाँदर)

Listen to this fun Nepali story! 📚

## Story in Nepali:
एक पटक, एउटा बाँदर र गोरिल्ला साथी थिए।
(ek paṭak, euṭā bāndar ra gorillā sāthī thie.)

बाँदरले भन्यो, "म धेरै चालाक छु!"
(bāndarle bhanyo, "ma dherai chālak chhu!")

गोरिल्लाले भन्यो, "म धेरै बलियो छु!"
(gorillāle bhanyo, "ma dherai baliyo chhu!")

एक दिन, तिनीहरूले केरा फेला पारे।
(ek din, tinīharūle kerā phelā pāre.)

तर केरा अग्लो रुखमा थियो!
(tara kerā aglo rukhamā thiyo!)

गोरिल्लाले रुख हल्लायो। तर केरा झरेन।
(gorillāle rukh hallāyo. tara kerā jharena.)

बाँदरले चढ्यो र केरा ल्यायो! 🍌
(bāndarle chaḍhyo ra kerā lyāyo!)

## English Translation:
Once, a monkey and a gorilla were friends.
The monkey said, "I am very clever!"
The gorilla said, "I am very strong!"
One day, they found bananas.
But the bananas were on a tall tree!
The gorilla shook the tree. But the banana didn't fall.
The monkey climbed and brought the banana!

## Moral: 
बुद्धि बलभन्दा ठूलो हुन्छ।
(buddhi balbhandā ṭhūlo hunchha.)
Brain is greater than brawn! 🧠 > 💪

## New Words:
- साथी (sāthī) = friend
- चालाक (chālak) = clever
- बलियो (baliyo) = strong
- रुख (rukh) = tree
- केरा (kerā) = banana"""
    },
    {
        "title": "The Honest Woodcutter (इमान्दार काठे)",
        "category": "stories",
        "level": 2,
        "order_index": 14,
        "content": """# The Honest Woodcutter 🪓 (इमान्दार काठे)

A beautiful Nepali moral story! ✨

## Story in Nepali:
एक पटक, एउटा गरीब काठे थियो।
(ek paṭak, euṭā garīb kāṭhe thiyo.)

ऊ जंगलमा काठ काट्दै थियो। 🌲
(ū jaṅgalamā kāṭh kāṭdai thiyo.)

अचानक, उसको बन्चरो नदीमा खस्यो! 💧
(achānak, usko bancharo nadīmā khasyo!)

ऊ धेरै दुःखी भयो र रुन थाल्यो। 😢
(ū dherai duḥkhī bhayo ra run thālyo.)

पानीको देवता देखा परे। ✨
(pānīko devatā dekhā pare.)

देवताले भने, "किन रुँदैछौ?"
(devatāle bhane, "kina rũdaichau?")

काठेले आफ्नो समस्या बताए।
(kāṭhele āphno samasyā batāe.)

देवताले सुनको बन्चरो देखाए। 🥇
(devatāle sunko bancharo dekhāe.)

"के यो तिम्रो हो?" देवताले सोधे।
("ke yo timro ho?" devatāle sodhe.)

"होइन, मेरो होइन।" काठेले भने।
("haina, mero haina." kāṭhele bhane.)

देवताले चाँदीको बन्चरो देखाए। 🥈
(devatāle chāndīko bancharo dekhāe.)

"होइन, मेरो होइन।" काठेले फेरि भने।
("haina, mero haina." kāṭhele pheri bhane.)

तब देवताले उसको आफ्नै बन्चरो देखाए। 
(taba devatāle usko āphnai bancharo dekhāe.)

"हो! यो मेरो हो!" काठे खुसी भयो। 😊
("ho! yo mero ho!" kāṭhe khusī bhayo.)

देवता प्रभावित भए। उनले सबै तीनवटा बन्चरो दिए! 🎁
(devatā prabhāvit bhae. unale sabai tīnvaṭā bancharo die!)

## Moral:
इमान्दारीको फल मीठो हुन्छ।
(imāndārīko phal mīṭho hunchha.)
Honesty brings sweet rewards! 🌟

## New Words:
- इमान्दार (imāndār) = honest
- गरीब (garīb) = poor
- बन्चरो (bancharo) = axe
- नदी (nadī) = river
- देवता (devatā) = god/deity
- सुन (sun) = gold
- चाँदी (chāndī) = silver"""
    },
    {
        "title": "The Thirsty Crow (तिर्खाएको काग)",
        "category": "stories",
        "level": 1,
        "order_index": 15,
        "content": """# The Thirsty Crow 🦅 (तिर्खाएको काग)

A classic story with a Nepali twist! 💡

## Story in Nepali:
गर्मीको दिन थियो। ☀️
(garmīko din thiyo.)

एउटा काग धेरै तिर्खाएको थियो। 🦅
(euṭā kāg dherai tirkhāeko thiyo.)

उसले पानी खोज्यो तर पाएन।
(usle pānī khojyo tara pāena.)

अन्तमा, उसले एउटा घैँटो भेट्टायो! 🏺
(antamā, usle euṭā ghaĩṭo bheṭṭāyo!)

तर पानी तल थियो। चुच्चोले पुगेन! 
(tara pānī tala thiyo. chuchchole pugena!)

काग सोच्न थाल्यो... 🤔
(kāg sochn thālyo...)

उसले एउटा विचार आयो! 💡
(usle euṭā vichār āyo!)

उसले ढुङ्गाहरू ल्यायो। 🪨
(usle ḍhuṅgāharū lyāyo.)

एक एक गरेर घैँटोमा हाल्यो।
(ek ek garera ghaĩṭomā hālyo.)

बिस्तारै पानी माथि आयो! 💧
(bistārai pānī māthi āyo!)

कागले पानी पियो र खुसी भयो! 😊🎉
(kāgle pānī piyo ra khusī bhayo!)

## English Translation:
It was a hot summer day.
A crow was very thirsty.
He searched for water but couldn't find any.
Finally, he found a pot!
But the water was at the bottom. His beak couldn't reach!
The crow started thinking...
He got an idea!
He brought stones.
One by one, he dropped them in the pot.
Slowly, the water rose up!
The crow drank water and was happy!

## Moral:
आवश्यकता आविष्कारकी आमा हो।
(āvaśyakatā āviṣkārakī āmā ho.)
Necessity is the mother of invention! 🎯

## New Words:
- तिर्खाएको (tirkhāeko) = thirsty
- काग (kāg) = crow
- घैँटो (ghaĩṭo) = pot
- ढुङ्गा (ḍhuṅgā) = stone
- चुच्चो (chuchcho) = beak"""
    },
    
    # Common words
    {
        "title": "Greetings & Basic Phrases",
        "category": "phrases",
        "level": 1,
        "order_index": 16,
        "content": """# Greetings & Basic Phrases (अभिवादन)

Learn how to greet people in Nepali! Let's be polite and friendly! 🙏

## Essential Greetings:
- **नमस्ते** (namaste) - Hello/Goodbye 🙏
  - Use anytime, anywhere!
- **शुभ प्रभात** (shubha prabhat) - Good morning ☀️
- **शुभ दिन** (shubha din) - Good day ☀️
- **शुभ साँझ** (shubha sāñjh) - Good evening 🌆
- **शुभ रात्रि** (shubha rātri) - Good night 🌙

## Polite Phrases:
- **धन्यवाद** (dhanyabād) - Thank you 🙏
- **माफ गर्नुहोस्** (māf garnuhos) - Sorry/Excuse me
- **स्वागत छ** (swāgat chha) - Welcome 🎊
- **कृपया** (kṛipayā) - Please
- **होइन, धन्यवाद** (hoina, dhanyabād) - No, thank you

## Conversations:
**Question:** तिमी कस्तो छौ? (timi kasto chhau?)
**Answer:** म राम्रो छु! (ma rāmro chhu!) - I'm good!

**Question:** तिम्रो नाम के हो? (timro nām ke ho?)
**Answer:** मेरो नाम ___ हो। (mero nām ___ ho.)

## Practice Game: 🎮
Greet 5 people today in Nepali! 
Check them off: ☐☐☐☐☐"""
    },
    {
        "title": "Body Parts (शरीरका अंगहरू)",
        "category": "words",
        "level": 1,
        "order_index": 17,
        "content": """# Body Parts (शरीरका अंगहरू)

Let's learn body parts! Point to them as you say them! 👉

## Head & Face (टाउको र अनुहार):
- **टाउको** (ṭāuko) - Head
- **कपाल** (kapāl) - Hair 💇
- **आँखा** (ā̃khā) - Eyes 👀
- **नाक** (nāk) - Nose 👃
- **कान** (kān) - Ears 👂
- **मुख** (mukh) - Mouth 👄
- **दाँत** (dā̃t) - Teeth 🦷
- **जिब्रो** (jibro) - Tongue 👅

## Body (शरीर):
- **घाँटी** (ghā̃ṭī) - Neck
- **काँध** (kā̃dh) - Shoulder
- **हात** (hāt) - Hand/Arm ✋
- **औंला** (auñlā) - Finger ☝️
- **छाती** (chhātī) - Chest
- **पेट** (peṭ) - Stomach
- **ढाड** (ḍhāḍ) - Back
- **खुट्टा** (khuṭṭā) - Leg/Foot 🦵

## Fun Game: 👆
Touch your body parts as you say them!
"यो मेरो ___ हो" (yo mero ___ ho) = This is my ___

Can you do it fast? Race with a friend! 🏃‍♂️"""
    },
    {
        "title": "Emotions & Feelings (भावनाहरू)",
        "category": "words",
        "level": 1,
        "order_index": 18,
        "content": """# Emotions & Feelings (भावनाहरू)

How do you feel today? Let's express it in Nepali! 😊

## Happy Feelings:
- **खुसी** (khusī) - Happy 😊
- **उत्साहित** (utsāhit) - Excited 🤩
- **प्रसन्न** (prasanna) - Pleased 😌
- **रमाइलो** (ramāilo) - Fun/Enjoyable 🎉

## Sad Feelings:
- **दुःखी** (duḥkhī) - Sad 😢
- **रुवाइ** (ruvāi) - Crying 😭
- **एक्लो** (eklo) - Lonely 😔
- **बोर** (bor) - Bored 😑

## Strong Feelings:
- **रिसाएको** (risāeko) - Angry 😠
- **डराएको** (ḍarāeko) - Scared 😨
- **थकित** (thakit) - Tired 😴
- **आश्चर्यचकित** (āścharyachakit) - Surprised 😲

## Expressing Yourself:
- म खुसी छु। (ma khusī chhu.) = I am happy.
- म दुःखी छु। (ma duḥkhī chhu.) = I am sad.
- म थकित छु। (ma thakit chhu.) = I am tired.

## Activity: 🎭
Make faces for each emotion! Can your family guess which one?"""
    },
    {
        "title": "Weather & Nature (मौसम र प्रकृति)",
        "category": "words",
        "level": 2,
        "order_index": 19,
        "content": """# Weather & Nature (मौसम र प्रकृति)

Let's talk about the weather! 🌤️

## Weather (मौसम):
- **घाम** (ghām) - Sun/Sunny ☀️
- **वर्षा** (varṣā) - Rain 🌧️
- **हिउँ** (hiũ) - Snow ❄️
- **चिसो** (chiso) - Cold 🥶
- **तातो** (tāto) - Hot 🥵
- **हावा** (hāvā) - Wind 💨
- **बादल** (bādal) - Cloud ☁️
- **आँधी** (ā̃dhī) - Storm ⛈️

## Nature (प्रकृति):
- **आकाश** (ākāś) - Sky 🌌
- **पहाड** (pahāḍ) - Mountain 🏔️
- **नदी** (nadī) - River 💧
- **समुद्र** (samudr) - Ocean 🌊
- **जंगल** (jaṅgal) - Forest 🌲
- **फूल** (phūl) - Flower 🌸
- **रुख** (rukh) - Tree 🌳
- **घाँस** (ghā̃s) - Grass 🌱

## Seasons (ऋतुहरू):
- **वसन्त** (vasanta) - Spring 🌸
- **गर्मी** (garmī) - Summer ☀️
- **शरद** (śarad) - Autumn 🍂
- **हिउँद** (hiũda) - Winter ❄️

## Say It:
आज मौसम कस्तो छ? (āja mausam kasto chha?)
= How's the weather today?"""
    },
    {
        "title": "Action Words (क्रिया शब्दहरू)",
        "category": "words",
        "level": 2,
        "order_index": 20,
        "content": """# Action Words (क्रिया शब्दहरू)

Let's learn verbs! Act them out as you learn! 🎭

## Daily Actions:
- **खानु** (khānu) - to eat 🍽️
- **पिउनु** (piũnu) - to drink 🥤
- **सुत्नु** (sutnu) - to sleep 😴
- **उठ्नु** (uṭhnu) - to wake up ⏰
- **नुहाउनु** (nuhāũnu) - to bathe 🚿
- **लगाउनु** (lagāunu) - to wear 👕
- **हिँड्नु** (hĩḍnu) - to walk 🚶

## Fun Actions:
- **दौडनु** (dauḍanu) - to run 🏃
- **उफ्रनु** (uphranu) - to jump 🦘
- **नाच्नु** (nāchnu) - to dance 💃
- **गाउनु** (gāunu) - to sing 🎤
- **खेल्नु** (khelnu) - to play ⚽
- **पढ्नु** (paḍhnu) - to read 📖
- **लेख्नु** (lekhnu) - to write ✍️

## Communication:
- **बोल्नु** (bolnu) - to speak 🗣️
- **सुन्नु** (sunnu) - to listen 👂
- **हेर्नु** (hernu) - to see/look 👀
- **हाँस्नु** (hā̃snu) - to laugh 😂
- **रुनु** (runu) - to cry 😢

## In Sentences:
- म खान्छु। (ma khānchhu.) = I eat.
- म खेल्छु। (ma khelchhu.) = I play.
- म पढ्छु। (ma paḍhchhu.) = I read.

## Challenge: 🎯
Act out 5 actions and have someone guess in Nepali!"""
    },
    
    # Colors
    {
        "title": "Colors (रङहरू)",
        "category": "colors",
        "level": 1,
        "order_index": 21,
        "content": """# Colors (रङहरू)

Let's make our world colorful! 🎨🌈

## Primary & Basic Colors:
- **रातो** (rāto) - Red 🔴
  - टमाटर रातो (ṭamāṭar rāto) = tomato is red
- **नीलो** (nīlo) - Blue 🔵
  - आकाश नीलो (ākāś nīlo) = sky is blue
- **हरियो** (hariyo) - Green 🟢
  - घाँस हरियो (ghā̃s hariyo) = grass is green

## More Colors:
- **पहेंलो** (pahe̐lo) - Yellow 🟡
- **सुन्तला** (suntalā) - Orange 🟠
- **बैजनी** (baijanī) - Purple 🟣
- **गुलाबी** (gulābī) - Pink 🌸
- **खैरो** (khairo) - Brown 🟤

## Light & Dark:
- **सेतो** (seto) - White ⚪
- **कालो** (kālo) - Black ⚫
- **खरानी** (kharānī) - Gray

## Fun Game: 🎮
"यो के रङ हो?" (yo ke raṅ ho?) = What color is this?

Color Hunt: Find 3 red things, 3 blue things, 3 green things in your room! 🔍"""
    },
    
    # Family
    {
        "title": "Family Members (परिवार)",
        "category": "family",
        "level": 1,
        "order_index": 22,
        "content": """# Family Members (परिवार)

Family is everything! Let's learn about family in Nepali! 👨‍👩‍👧‍👦💕

## Parents (आमाबुवा):
- **आमा** (āmā) - Mother 👩
- **बुबा** (bubā) - Father 👨
- **आमाबुबा** (āmābubā) - Parents

## Siblings (दाजुभाइ/दिदीबहिनी):
**Older than you:**
- **दाजु** (dāju) - Older brother 👨
- **दिदी** (didī) - Older sister 👧

**Younger than you:**
- **भाइ** (bhāi) - Younger brother 👦
- **बहिनी** (bahinī) - Younger sister 👧

## Grandparents (बाजेबज्यै):
- **बाजे** (bāje) - Grandfather 👴
- **बज्यै** (bajyai) - Grandmother 👵
- **हजुरबुबा** (hajurbubā) - Grandfather (formal)
- **हजुरआमा** (hajurāmā) - Grandmother (formal)

## Extended Family:
- **काका** (kākā) - Uncle (father's younger brother)
- **काकी** (kākī) - Aunt (father's younger brother's wife)
- **फुपू** (phupū) - Aunt (father's sister)
- **मामा** (māmā) - Uncle (mother's brother) 
- **माइजु** (māiju) - Aunt (mother's sister)

## Cousins:
- **दाजु/भाइ** - (male cousins, same as siblings)
- **दिदी/बहिनी** - (female cousins, same as siblings)

## Special Note:
In Nepali, we respect age order! That's why we have different words for older and younger siblings! 🙏

## Activity: 🎨
Draw your family tree and label everyone in Nepali!"""
    },
    
    # Animals
    {
        "title": "Animals (जनावरहरू)",
        "category": "animals",
        "level": 1,
        "order_index": 23,
        "content": """# Animals (जनावरहरू)

Welcome to the animal kingdom! 🦁🐘 Let's learn animal names!

## Pets (पाल्तू जनावर):
- **कुकुर** (kukur) - Dog 🐕
  - Sound: भुक भुक (bhuk bhuk) = woof woof
- **बिरालो** (birālo) - Cat 🐱
  - Sound: म्याउँ म्याउँ (myāũ myāũ) = meow meow
- **चरा** (charā) - Bird 🐦
- **माछा** (māchhā) - Fish 🐟
- **खरायो** (kharāyo) - Rabbit 🐰

## Farm Animals (खेतका जनावर):
- **गाई** (gāi) - Cow 🐄
  - Sound: हम्बा (hambā) = moo
- **भैंसी** (bhaĩsī) - Buffalo 🐃
- **बाख्रा** (bākhrā) - Goat 🐐
- **भेडा** (bheḍā) - Sheep 🐑
- **सुँगुर** (sũgur) - Pig 🐷
- **कुखुरा** (kukhurā) - Chicken 🐔
- **घोडा** (ghoḍā) - Horse 🐴

## Wild Animals (जङ्गली जनावर):
- **हात्ती** (hāttī) - Elephant 🐘
- **बाघ** (bāgh) - Tiger 🐅
- **सिंह** (siṃha) - Lion 🦁
- **गैंडा** (gaĩḍā) - Rhinoceros 🦏
- **भालु** (bhālu) - Bear 🐻
- **बाँदर** (bā̃dar) - Monkey 🐵
- **हिरण** (hiraṇ) - Deer 🦌
- **गोरिल्ला** (gorillā) - Gorilla 🦍

## Small Creatures (साना जीव):
- **उकुस** (ukus) - Louse/Bug 🐜
- **भुण्डा** (bhuṇḍā) - Fly 🪰
- **लामखुट्टे** (lāmkhuṭṭe) - Mosquito 🦟
- **पुतली** (putalī) - Butterfly 🦋
- **माकुरा** (mākurā) - Spider 🕷️

## Fun Activity: 🎭
Make animal sounds in Nepali!
- कुकुर के भन्छ? (kukur ke bhanchha?) = What does a dog say?
- भुक भुक! (bhuk bhuk!) = Woof woof!"""
    },
    
    # Food
    {
        "title": "Food & Meals (खाना र खाजा)",
        "category": "food",
        "level": 1,
        "order_index": 24,
        "content": """# Food & Meals (खाना र खाजा)

Everyone loves food! Let's learn about Nepali cuisine! 🍛😋

## Staple Foods (मुख्य खाना):
- **भात** (bhāt) - Cooked rice 🍚
- **दाल** (dāl) - Lentils 🥘
- **रोटी** (roṭī) - Bread 🫓
- **तरकारी** (tarkārī) - Vegetables/Curry 🥬

## Dal Bhat (National Dish):
**दाल भात** (dāl bhāt) - Rice and lentils 🍛
This is what Nepali people eat every day! It gives us energy!

## Nepali Special Foods:
- **मोमो** (momo) - Dumplings (so yummy!) 🥟
- **सेल रोटी** (sel roṭī) - Sweet rice bread 🍩
- **चाउ चाउ** (chāu chāu) - Noodles 🍜
- **चाट** (chāṭ) - Spicy snack mix
- **समोसा** (samosā) - Fried pastry 🥟
- **जेरी** (jerī) - Sweet fried bread

## Drinks (पेय पदार्थ):
- **पानी** (pānī) - Water 💧
- **दूध** (dūdh) - Milk 🥛
- **चिया** (chiyā) - Tea ☕
- **जुस** (jus) - Juice 🧃
- **लस्सी** (lassī) - Yogurt drink

## Fruits (फलफूल):
- **स्याउ** (syāu) - Apple 🍎
- **केरा** (kerā) - Banana 🍌
- **सुन्तला** (suntalā) - Orange 🍊
- **आँप** (ā̃p) - Mango 🥭
- **अंगूर** (aṅgūr) - Grapes 🍇

## Snacks (खाजा):
- **चकलेट** (chakalețṭ) - Chocolate 🍫
- **बिस्कुट** (biskuț) - Biscuit/Cookie 🍪
- **आइसक्रिम** (āisakrim) - Ice cream 🍦

## At the Table:
- भोक लाग्यो (bhok lāgyo) = I'm hungry
- मिठो छ! (miṭho chha!) = It's delicious!
- धन्यवाद (dhanyabād) = Thank you (after meal)

## Fun Challenge: 👨‍🍳
Help cook Dal Bhat at home and say all ingredients in Nepali!"""
    },
    
    # More Stories
    {
        "title": "The Lion and the Mouse (सिंह र मुसा)",
        "category": "stories",
        "level": 2,
        "order_index": 25,
        "content": """# The Lion and the Mouse 🦁🐭

A classic tale of kindness and gratitude!

## Story in Nepali:

एक दिन, एउटा मुसा सिंहको घाँटीमा दौडियो। 🐭
(ek din, euṭā musā siṅhako ghā̃ṭīmā dauḍiyo.)

सिंह उठ्यो र मुसालाई समात्यो! 🦁
(siṅha uṭhyo ra musālāi samātyo!)

"कृपया मलाई छोडिदिनुहोस्!" मुसाले भन्यो।
("kṛpayā malāī chhoḍidinuhos!" musāle bhanyo.)

"म तपाईंलाई कुनै दिन मद्दत गर्नेछु।" 
("ma tapāīlāī kunai din maddat garnechhu.")

सिंह हाँस्यो र मुसालाई छोड्यो। 😄
(siṅha hā̃syo ra musālāī chhoḍyo.)

केही दिनपछि, सिंह जालमा फस्यो! 🕸️
(kehi dinapachchhi, siṅha jālamā phasyo!)

मुसाले सुन्यो र दौडेर आयो! 🏃
(musāle sunyo ra dauḍera āyo!)

उसले जाल काट्यो र सिंहलाई बचायो! ✂️
(usle jāla kāṭyo ra siṅhalāī bachāyo!)

"तपाईं ठीक हुनुहुन्थ्यो," सिंहले भन्यो।
("tapāī ṭhīk hunuhunthyo," siṅhale bhanyo.)

"सानो मित्र पनि महान् हुन सक्छ!" 💪
("sāno mitra pani mahān hun sakchha!")

## English Translation:
One day, a mouse ran over a lion's neck.
The lion woke up and caught the mouse!
"Please let me go!" said the mouse.
"I will help you someday."
The lion laughed and released the mouse.
A few days later, the lion got trapped in a net!
The mouse heard and came running!
He cut the net and saved the lion!
"You were right," said the lion.
"Even a small friend can be great!"

## Moral:
साना काम पनि महत्वपूर्ण हुन्छन्।
(sānā kām pani mahatvapūrṇa hunchan.)
Small acts of kindness matter! 🌟

## New Words:
- मुसा (musā) = mouse
- सिंह (siṅha) = lion  
- जाल (jāla) = net
- बचाउनु (bachāunu) = to save
- मित्र (mitra) = friend"""
    },
    {
        "title": "The Hardworking Ant (मेहनती कमिला)",
        "category": "stories",
        "level": 2,
        "order_index": 26,
        "content": """# The Hardworking Ant 🐜

Learn about planning and hard work!

## Story in Nepali:

गर्मीको दिन थियो। ☀️
(garmīko din thiyo.)

कमिला खाना जम्मा गर्दै थियो। 🐜
(kamilā khānā jamma gardai thiyo.)

फट्याङ्ग्रो गाउँदै र नाच्दै थियो! 🦗🎵
(phatyāṅgro gāũdai ra nāchdai thiyo!)

"किन यति धेरै काम गर्छौ?" फट्याङ्ग्रोले सोध्यो।
("kina yati dherai kām garchhau?" phatyāṅgrole sodhyo.)

"जाडो आउँदैछ," कमिलाले भन्यो।
("jāḍo āũdaichha," kamilāle bhanyo.)

"हामीले खाना सङ्ग्रह गर्नुपर्छ।" 📦
("hāmīle khānā saṅgraha garnuparchha.")

फट्याङ्ग्रो हाँस्यो र खेल्न गयो। 😄
(phatyāṅgro hā̃syo ra khelna gayo.)

जाडो आयो। ❄️
(jāḍo āyo.)

कमिलासँग धेरै खाना थियो। 🍚
(kamilāsã̄ga dherai khānā thiyo.)

तर फट्याङ्ग्रोसँग केही थिएन। 😢
(tara phatyāṅgrosã̄ga kehi thiena.)

फट्याङ्ग्रो भोकै थियो।
(phatyāṅgro bhokai thiyo.)

"कृपया मलाई मद्दत गर्नुहोस्," उसले भन्यो।
("kṛpayā malāī maddat garnuhos," usle bhanyo.)

कमिलाले उसलाई खाना दियो। ❤️
(kamilāle uslāī khānā diyo.)

"अब देखि म पनि मेहनत गर्नेछु!" 💪
("aba dekhi ma pani mehanat garnechhu!")

## English Translation:
It was a summer day.
The ant was collecting food.
The grasshopper was singing and dancing!
"Why do you work so much?" asked the grasshopper.
"Winter is coming," said the ant.
"We must store food."
The grasshopper laughed and went to play.
Winter came.
The ant had lots of food.
But the grasshopper had nothing.
The grasshopper was hungry.
"Please help me," he said.
The ant gave him food.
"From now on, I will work hard too!"

## Moral:
समयमा काम गर, भोलि सुख पा।
(samayamā kām gara, bholi sukh pā.)
Work in time, enjoy tomorrow! ⏰

## New Words:
- कमिला (kamilā) = ant
- फट्याङ्ग्रो (phatyāṅgro) = grasshopper
- जाडो (jāḍo) = winter
- गर्मी (garmī) = summer
- मेहनत (mehanat) = hard work"""
    },
    {
        "title": "The Golden Egg (सुनको अण्डा)",
        "category": "stories",
        "level": 2,
        "order_index": 27,
        "content": """# The Golden Egg 🥚✨

A lesson about greed!

## Story in Nepali:

एक किसानसँग एउटा हाँस थियो। 🦆
(eka kisānasã̄ga euṭā hā̃sa thiyo.)

हरेक दिन, हाँसले सुनको अण्डा दिन्थ्यो! 🥚⭐
(hareka din, hā̃sale sunako aṇḍā dinthyo!)

किसान खुसी थियो। 😊
(kisāna khusī thiyo.)

तर उसलाई धेरै चाहियो। 🤔
(tara uslāī dherai chāhiyo.)

"म सबै सुन एकैचोटि लिन्छु!" 💭
("ma sabai suna ekaiчhoṭi linchhu!")

उसले हाँसलाई मार्यो। 😢
(usle hā̃salāī māryo.)

तर भित्र केही थिएन! 😮
(tara bhitra kehi thiena!)

केवल साधारण हाँस थियो।
(kewal sādhāraṇa hā̃sa thiyo.)

अब उससँग केही थिएन। 😭
(aba usasã̄ga kehi thiena.)

## English Translation:
A farmer had a goose.
Every day, the goose laid a golden egg!
The farmer was happy.
But he wanted more.
"I will take all the gold at once!"
He killed the goose.
But there was nothing inside!
It was just a regular goose.
Now he had nothing.

## Moral:
लोभले सब गुमाउँछ।
(lobhale saba gumāũchha.)
Greed makes you lose everything! ⚠️

## New Words:
- हाँस (hā̃sa) = goose
- किसान (kisāna) = farmer
- सुन (suna) = gold
- अण्डा (aṇḍā) = egg
- लोभ (lobha) = greed"""
    },
    {
        "title": "School Vocabulary (स्कूलका शब्दहरू)",
        "category": "vocabulary",
        "level": 1,
        "order_index": 28,
        "content": """# School Vocabulary 🏫

Learn words you use at school every day!

## In the Classroom:
- **कक्षा** (kakṣā) - Classroom 🚪
- **शिक्षक** (śikṣaka) - Teacher (male) 👨‍🏫
- **शिक्षिका** (śikṣikā) - Teacher (female) 👩‍🏫
- **विद्यार्थी** (vidyārthī) - Student 📚
- **साथी** (sāthī) - Friend 👫
- **कुर्सी** (kursī) - Chair 🪑
- **टेबल** (ṭebala) - Table/Desk
- **झ्याल** (jhyāla) - Window 🪟
- **ढोका** (ḍhokā) - Door 🚪

## School Supplies:
- **कलम** (kalama) - Pen ✒️
- **पेन्सिल** (pensila) - Pencil ✏️
- **रबर** (rabara) - Eraser
- **किताब** (kitāba) - Book 📖
- **कापी** (kāpī) - Notebook 📓
- **झोला** (jholā) - Bag 🎒
- **रङ** (raṅa) - Color 🎨
- **कैँची** (kaĩchī) - Scissors ✂️
- **गोन्द** (gonda) - Glue

## Actions at School:
- **पढ्नु** (paḍhnu) - To read 📖
- **लेख्नु** (lekhnu) - To write ✍️
- **सुन्नु** (sunnu) - To listen 👂
- **बोल्नु** (bolnu) - To speak 🗣️
- **खेल्नु** (khelnu) - To play ⚽
- **सिक्नु** (siknu) - To learn 🎓

## Phrases:
- हाजिर! (hājira!) = Present! (during attendance)
- गृहकार्य (gṛhakārya) = Homework 📝
- परीक्षा (parīkṣā) = Exam/Test 📄
- अवकाश (avakāśa) = Holiday/Break 🎉
- खाजा समय (khājā samaya) = Snack time 🍱

## Fun Activity:
Walk around your school and name 10 things in Nepali! 🎯"""
    },
    {
        "title": "Hobbies & Activities (शौक)",
        "category": "vocabulary",
        "level": 2,
        "order_index": 29,
        "content": """# Hobbies & Activities 🎨⚽

Talk about what you love to do!

## Sports (खेलकुद):
- **फुटबल** (phuṭabala) - Football/Soccer ⚽
- **क्रिकेट** (krikeṭ) - Cricket 🏏
- **दौड** (dauḍa) - Running 🏃
- **पौडी** (pauḍī) - Swimming 🏊
- **साइकल** (sāikala) - Cycling 🚴
- **भलिबल** (bhalibala) - Volleyball 🏐
- **बास्केटबल** (bāskeṭabala) - Basketball 🏀

## Creative Activities:
- **चित्र कोर्नु** (chitra kornu) - Drawing 🎨
- **गाउनु** (gāunu) - Singing 🎤
- **नाच्नु** (nāchnu) - Dancing 💃
- **बजाउनु** (bajāunu) - Playing (instrument) 🎸
- **फोटो खिच्नु** (phoṭo khichnu) - Photography 📸

## Indoor Activities:
- **पढ्नु** (paḍhnu) - Reading 📚
- **खेल खेल्नु** (khela khelnu) - Playing games 🎮
- **पजल** (pajala) - Puzzle 🧩
- **चेस** (chesa) - Chess ♟️
- **कार्ड खेल** (kārḍa khela) - Card games 🃏

## Outdoor Fun:
- **पार्कमा जानु** (pārkamā jānu) - Going to park 🌳
- **पतङ्ग उडाउनु** (pataṅga uḍāunu) - Flying kites 🪁
- **बगैँचामा काम** (bagaĩchāmā kāma) - Gardening 🌱
- **पिकनिक** (piknika) - Picnic 🧺

## Expressing Preference:
- मलाई _____ मन पर्छ (malāī _____ mana parchha) = I like _____
- म _____ खेल्न रुचाउँछु (ma _____ khelna ruchāũchhu) = I prefer playing _____
- मेरो मनपर्ने (mero manaparne) = My favorite
- रोचक (rochaka) = Interesting
- रमाइलो (ramāilo) = Fun

## Fun Challenge:
Tell your family about your three favorite hobbies in Nepali! 🌟"""
    },
    {
        "title": "Daily Routines (दैनिक क्रियाकलाप)",
        "category": "vocabulary",
        "level": 2,
        "order_index": 30,
        "content": """# Daily Routines ⏰

Learn to talk about your day!

## Morning Routine (बिहानको दिनचर्या):
- **उठ्नु** (uṭhnu) - To wake up 😴➡️😊
- **दाँत माज्नु** (dā̃ta mājnu) - To brush teeth 🪥
- **नुहाउनु** (nuhāunu) - To bathe 🚿
- **लुगा लाउनु** (lugā lāunu) - To wear clothes 👕
- **कपाल काढ्नु** (kapāla kāḍhnu) - To comb hair 💇
- **बिहानको खाजा** (bihānako khājā) - Breakfast 🍳
- **स्कूल जानु** (skūla jānu) - To go to school 🏫

## Afternoon (दिउँसो):
- **घर आउनु** (ghara āunu) - To come home 🏠
- **खाना खानु** (khānā khānu) - To eat lunch 🍽️
- **गृहकार्य गर्नु** (gṛhakārya garnu) - To do homework 📝
- **खेल्नु** (khelnu) - To play 🎮
- **विश्राम गर्नु** (viśrāma garnu) - To rest 😌

## Evening (साँझ):
- **स्नाक** (snāka) - Snack 🍪
- **पार्कमा जानु** (pārkamā jānu) - Go to park 🌳
- **टिभी हेर्नु** (ṭibhī hernu) - Watch TV 📺
- **किताब पढ्नु** (kitāba paḍhnu) - Read books 📚

## Night (रात):
- **बेलुकाको खाना** (belukāko khānā) - Dinner 🍛
- **दाँत माज्नु** (dā̃ta mājnu) - Brush teeth 🪥
- **सुत्नु** (sutnu) - To sleep 😴

## Time Expressions:
- बिहान (bihāna) = Morning 🌅
- दिउँसो (diũso) = Afternoon ☀️
- साँझ (sā̃jha) = Evening 🌆
- रात (rāta) = Night 🌙
- हरेक दिन (hareka dina) = Every day
- कहिलेकाहीँ (kahilekāhī̃) = Sometimes

## Sample Sentences:
म बिहान ७ बजे उठ्छु। (ma bihāna 7 baje uṭhchhu.) = I wake up at 7 AM.
म स्कूल बसमा जान्छु। (ma skūla basamā jānchhu.) = I go to school by bus.
म साँझ खेल्छु। (ma sā̃jha khelchhu.) = I play in the evening.

## Practice:
Describe your daily routine to a friend in Nepali! ⭐"""
    },
    {
        "title": "Nepali Festivals (नेपाली चाडपर्वहरू)",
        "category": "culture",
        "level": 2,
        "order_index": 31,
        "content": """# Nepali Festivals 🎉

Celebrate Nepali culture and traditions!

## Major Festivals:

### Dashain (दशैं) 🎊
The biggest festival in Nepal!
- 15 days long
- Celebrates victory of good over evil
- Flying kites 🪁
- Tika and Jamara
- Family gatherings
- New clothes
- **Phrase**: शुभ दशैं! (śubha daśaĩ!) = Happy Dashain!

### Tihar (तिहार) 🪔
Festival of lights!
- 5 days long
- Worship different animals each day
- Day 1: Crow (काग)
- Day 2: Dog (कुकुर) 🐕
- Day 3: Cow (गाई) 🐄
- Day 4: Ox
- Day 5: Brothers (भाइटीका)
- Lights everywhere! ✨
- **Phrase**: शुभ दीपावली! (śubha dīpāvalī!) = Happy Tihar!

### Holi (होली) 🌈
Festival of colors!
- Play with colors
- Water balloons
- Music and dance 💃
- Sweet treats
- **Phrase**: होली को शुभकामना! (holī ko śubhakāmanā!)

### Teej (तीज) 👗
Women's festival!
- Red saris
- Songs and dances
- Fasting
- Beautiful decorations

### Buddha Jayanti (बुद्ध जयन्ती) 🕉️
Buddha's birthday
- Visit Buddhist temples
- Prayers and meditation
- Peace celebrations ☮️

### Maghe Sankranti (माघे सङ्क्रान्ति)
- Special foods:
  - तिल को लड्डु (tila ko laḍḍu) - Sesame laddu
  - घिउ (ghiu) - Ghee
  - खिचडी (khicha ḍī) - Special rice dish

## Cultural Words:
- चाडपर्व (chāḍaparva) = Festival
- मेला (melā) = Fair 🎡
- संगीत (saṅgīta) = Music 🎵
- नृत्य (nṛtya) = Dance
- भोज (bhoja) = Feast 🍽️
- पूजा (pūjā) = Prayer/Worship 🙏
- आशीर्वाद (āśīrvāda) = Blessing

## Festival Foods:
- सेल रोटी (sela roṭī) - Traditional bread
- लड्डु (laḍḍu) - Sweet balls
- जलेबी (jalebī) - Sweet orange spirals  
- समोसा (samosā) - Savory pastry

## Fun Activity:
Which festival is your favorite? Learn its special words! 🌟"""
    },
    {
        "title": "Transportation (यातायात)",
        "category": "vocabulary",
        "level": 1,
        "order_index": 32,
        "content": """# Transportation 🚗🚌

How do you go places?

## Vehicles (सवारी साधन):
- **बस** (basa) - Bus 🚌
- **कार** (kāra) - Car 🚗
- **जिप** (jipa) - Jeep
- **मोटरसाइकल** (moṭarasāikala) - Motorcycle 🏍️
- **साइकल** (sāikala) - Bicycle 🚲
- **स्कुटर** (skuṭara) - Scooter 🛵
- **ट्याक्सी** (ṭyāksī) - Taxi 🚕
- **रिक्सा** (riksā) - Rickshaw
- **ट्रक** (ṭraka) - Truck 🚚
- **जहाज** (jahāja) - Airplane ✈️
- **हेलिकप्टर** (helikapṭara) - Helicopter 🚁

## Places:
- **बस स्टप** (basa sṭapa) - Bus stop
- **सडक** (saḍaka) - Road/Street 🛣️
- **पार्किङ** (pārkiṅa) - Parking 🅿️
- **ट्राफिक** (ṭrāphika) - Traffic 🚦
- **पुल** (pula) - Bridge 🌉
- **विमानस्थल** (vimānasthala) - Airport

## Actions:
- **चढ्नु** (chaḍhnu) - To board/ride 🏃
- **ओर्लनु** (orlanu) - To get off
- **चलाउनु** (chalāunu) - To drive 🚗
- **रोक्नु** (roknu) - To stop 🛑
- **जानु** (jānu) - To go ➡️
- **आउनु** (āunu) - To come ⬅️

## Directions:
- **सिधा** (sidhā) - Straight ⬆️
- **दायाँ** (dāyā̃) - Right ➡️
- **बायाँ** (bāyā̃) - Left ⬅️
- **अगाडि** (agāḍi) - Forward/Ahead
- **पछाडि** (pachhāḍi) - Behind/Back
- **नजिक** (najika) - Near
- **टाढा** (ṭāḍhā) - Far

## Useful Phrases:
- कहाँ जानुहुन्छ? (kahā̃ jānuhunchha?) = Where are you going?
- यो बस _____ जान्छ? (yo basa _____ jānchha?) = Does this bus go to _____?
- कति पैसा? (kati paisā?) = How much money?
- रोक्नुहोस्! (roknuhos!) = Stop!

## Fun Challenge:
How many vehicles can you spot on your way to school? Count in Nepali! 🎯"""
    },
    {
        "title": "Nature & Environment (प्रकृति)",
        "category": "vocabulary",
        "level": 2,
        "order_index": 33,
        "content": """# Nature & Environment 🌿

Connect with nature in Nepali!

## Natural Features:
- **पहाड** (pahāḍa) - Mountain 🏔️
- **खोला** (kholā) - River 🏞️
- **ताल** (tāla) - Lake
- **जङ्गल** (jaṅgala) - Forest 🌲
- **समुद्र** (samudra) - Ocean 🌊
- **आकाश** (ākāśa) - Sky ☁️
- **बादल** (bādala) - Cloud ☁️
- **पानी** (pānī) - Water 💧
- **माटो** (māṭo) - Soil/Earth 
- **ढुङ्गा** (ḍhuṅgā) - Stone/Rock 🪨

## Plants (बोटबिरुवा):
- **रूख** (rūkha) - Tree 🌳
- **फूल** (phūla) - Flower 🌸
- **घाँस** (ghā̃sa) - Grass 🌱
- **पात** (pāta) - Leaf 🍃
- **हाँगा** (hā̃gā) - Branch
- **जरा** (jarā) - Root
- **बीउ** (bīu) - Seed 🌰

## Animals (जनावर):
- **चरा** (charā) - Bird 🦜
- **पुतली** (putalī) - Butterfly 🦋
- **मौरी** (maurī) - Bee 🐝
- **माछा** (māchhā) - Fish 🐟
- **भ्यागुता** (bhyāgutā) - Frog 🐸
- **सर्प** (sarpa) - Snake 🐍
- **गोही** (gohī) - Crocodile 🐊
- **बाँदर** (bā̃dara) - Monkey 🐵
- **हात्ती** (hāttī) - Elephant 🐘
- **गैंडा** (gaĩḍā) - Rhinoceros 🦏

## Weather (मौसम):
- **घाम** (ghāma) - Sun/Sunny ☀️
- **वर्षा** (varṣā) - Rain 🌧️
- **हिउँ** (hiũ) - Snow ❄️
- **चट्याङ** (chaṭyāṅa) - Lightning ⚡
- **हावा** (hāvā) - Wind 💨
- **तूफान** (tūphāna) - Storm 🌪️

## Seasons (ऋतुहरू):
- **बसन्त** (basanta) - Spring 🌸
- **गर्मी** (garmī) - Summer ☀️
- **वर्षा** (varṣā) - Monsoon 🌧️
- **शरद** (śarada) - Autumn 🍂
- **हिउँद** (hiũda) - Winter ❄️

## Environmental Words:
- **सफा** (saphā) - Clean ✨
- **फोहोर** (phohora) - Dirty
- **प्रदूषण** (pradūṣaṇa) - Pollution
- **वातावरण** (vātāvaraṇa) = Environment
- **रीसाइकल** (rīsāikala) - Recycle ♻️

## Protect Nature:
- वृक्ष रोपौं (vṛkṣa ropau̇) = Let's plant trees! 🌱
- पानी बचाऔं (pānī bachāauĩ) = Let's save water! 💧
- प्रकृति संरक्षण (prakṛti saṅrakṣaṇa) = Nature conservation 🌍

## Fun Activity:
Take a nature walk and name 15 things you see in Nepali! 🎯"""
    },
    {
        "title": "At the Doctor (डाक्टरकहाँ)",
        "category": "phrases",
        "level": 2,
        "order_index": 34,
        "content": """# At the Doctor 👨‍⚕️

Learn health-related words!

## Body Parts (शरीरका अङ्गहरू):
- **टाउको** (ṭāuko) - Head 🧑
- **आँखा** (ā̃khā) - Eyes 👁️
- **नाक** (nāka) - Nose 👃
- **कान** (kāna) - Ear 👂
- **मुख** (mukha) - Mouth 👄
- **दाँत** (dā̃ta) - Teeth 🦷
- **घाँटी** (ghā̃ṭī) - Neck/Throat
- **छाती** (chhātī) - Chest
- **पेट** (peṭa) - Stomach 
- **हात** (hāta) - Hand/Arm ✋
- **खुट्टा** (khuṭṭā) - Leg/Foot 🦶
- **औंला** (auĩlā) - Finger/Toe

## Common Ailments:
- **रुघाखोकी** (rughākhokī) - Cold/Cough 🤧
- **ज्वरो** (jvoro) - Fever 🤒
- **पेट दुख्नु** (peṭa dukhnu) - Stomach ache
- **टाउको दुख्नु** (ṭāuko dukhnu) - Headache 😣
- **घाँटी दुख्नु** (ghā̃ṭī dukhnu) - Sore throat
- **चोट** (choṭa) - Injury/Wound 🩹
- **एलर्जी** (alarjī) - Allergy

## At the Hospital:
- **अस्पताल** (aspatāla) - Hospital 🏥
- **डाक्टर** (ḍākṭara) - Doctor 👨‍⚕️
- **नर्स** (narsa) - Nurse 👩‍⚕️
- **औषधि** (auṣadhi) - Medicine 💊
- **सुई** (suī) - Injection/Needle 💉
- **जाँच** (jā̃cha) - Checkup
- **उपचार** (upachāra) - Treatment

## Useful Phrases:
- मलाई बिरामी छ। (malāī birāmī chha.) = I am sick.
- मलाई पेट दुख्छ। (malāī peṭa dukhchha.) = My stomach hurts.
- मलाई ज्वरो आएको छ। (malāī jvoro āeko chha.) = I have fever.
- मलाई डाक्टर चाहिन्छ। (malāī ḍākṭara chāhinchha.) = I need a doctor.

## Staying Healthy:
- **स्वस्थ** (svastha) - Healthy 💪
- **व्यायाम** (vyāyāma) - Exercise 🏃
- **पौष्टिक खाना** (pauṣṭika khānā) - Nutritious food 🥗
- **विश्राम** (viśrāma) - Rest 😴

## Get Well Wishes:
- छिटो निको होस्! (chh īṭo niko hos!) = Get well soon!
- स्वस्थ रहनुहोस्! (svastha rahnuhos!) = Stay healthy!

## Remember:
Listen to your body and tell adults when you don't feel well! 🌟"""
    },
    {
        "title": "Shopping & Market (बजार)",
        "category": "phrases",
        "level": 2,
        "order_index": 35,
        "content": """# Shopping & Market 🛍️

Learn to shop in Nepali!

## Shops (पसलहरू):
- **किराना पसल** (kirānā pasala) - Grocery store 🏪
- **कपडा पसल** (kapaḍā pasala) - Clothes shop 👕
- **जुत्ता पसल** (juttā pasala) - Shoe shop 👟
- **किताब पसल** (kitāba pasala) - Book store 📚
- **फूल पसल** (phūla pasala) - Flower shop 🌸
- **फार्मेसी** (phārmesī) - Pharmacy 💊

## Shopping Words:
- **किन्नु** (kinnu) - To buy 💰
- **बेच्नु** (bechnu) - To sell
- **मोल** (mola) - Price/Cost
- **महँगो** (mahã̄go) - Expensive 💸
- **सस्तो** (sasto) - Cheap
- **छुट** (chhuṭa) - Discount
- **झोला** (jholā) - Bag 🛍️
- **पैसा** (paisā) - Money 💵

## Useful Questions:
- **यो कति को हो?** (yo kati ko ho?) = How much is this?
- **अलि सस्तो हुन्छ?** (ali sasto hunchha?) = Can it be cheaper?
- **यो छ?** (yo chha?) = Do you have this?
- **अर्को रङ छ?** (arko raṅa chha?) = Do you have another color?
- **मलाई _____ चाहिन्छ।** (malāī _____ chāhinchha.) = I need _____.

## Numbers for Shopping:
- **एक सय** (eka saya) = 100
- **दुई सय** (duī saya) = 200
- **पाँच सय** (pā̃cha saya) = 500
- **एक हजार** (eka hajāra) = 1000

## Nepali Currency:
- **रुपैयाँ** (rupaiyā̃) - Rupee (NPR)
- **पैसा** (paisā) - Money/Paisa

## Phrases:
- धन्यवाद! (dhanyabāda!) = Thank you!
- फेरि आउनुहोला! (pheri āunuhōlā!) = Please come again!
- बिल दिनुहोस्। (bila dinuhos.) = Please give the bill.

## Vegetables (तरकारी):
- **टमाटर** (ṭamāṭara) - Tomato 🍅
- **प्याज** (pyāja) - Onion 🧅
- **आलु** (ālu) - Potato 🥔
- **काउली** (kāulī) - Cauliflower
- **बन्दा** (bandā) - Cabbage 🥬
- **करेला** (karelā) - Bitter gourd
- **भेण्डी** (bheṇḍī) - Okra

## Fun Activity:
Role play shopping with family - be the shopkeeper or customer! 🎭"""
    }
]


async def seed_lessons():
    """Seed the database with initial lessons"""
    async with async_session_maker() as session:
        # Check if lessons already exist
        result = await session.execute(select(Lesson))
        existing_lessons = result.scalars().all()
        
        if existing_lessons:
            print("Lessons already exist in database. Skipping seed.")
            return
        
        # Add lessons
        for lesson_data in INITIAL_LESSONS:
            lesson = Lesson(**lesson_data)
            session.add(lesson)
        
        await session.commit()
        print(f"Successfully seeded {len(INITIAL_LESSONS)} lessons!")


if __name__ == "__main__":
    import asyncio
    asyncio.run(seed_lessons())
