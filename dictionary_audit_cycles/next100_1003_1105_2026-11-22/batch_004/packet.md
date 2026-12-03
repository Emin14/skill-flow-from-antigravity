# Batch 4: canonical records + isolated Muller 2021 article text

Canonical dataset: /Users/emin/skill-flow-from-antigravity/src/data/oxford_5000.json
Muller raw text: /Users/emin/skill-flow-from-antigravity/tmp/muller_full_text.txt

## 1. agency  (freq 1065, cefr b2)
CANONICAL:
```json
{
 "word": "agency",
 "frequency_rank": 1065,
 "cefr": "b2",
 "phon_br": "/ˈeɪdʒənsi/",
 "phon_n_am": "/ˈeɪdʒənsi/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "агентство",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "орган (учреждение, организация)",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "действие, деятельность",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "средство; содействие, посредничество",
   "examples": [
    {
     "en": "by (or through) the agency (of)",
     "ru": "посредством"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "noun",
   "translation": "сила, фактор",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.28 (end p.28), prev line: '2) вечный, извечный', continuation=True
```
agency [edns] n 1) агентство 2) орган (учреждение, организация) 3) действие, деятельность 4) средство; содействие, посредничество; by (или through) the ~ (of) посредством 5) си ла, фактор ♦ free ~ свобода воли
```
MECHANICAL FLAGS: [{"word": "agency", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "agency", "path": "meanings[0]", "kind": "empty_examples", "value": "агентство"}, {"word": "agency", "path": "meanings[1]", "kind": "empty_examples", "value": "орган (учреждение, организация)"}, {"word": "agency", "path": "meanings[2]", "kind": "empty_examples", "value": "действие, деятельность"}, {"word": "agency", "path": "meanings[4]", "kind": "empty_examples", "value": "сила, фактор"}]

## 2. avoid  (freq 1066, cefr a2)
CANONICAL:
```json
{
 "word": "avoid",
 "frequency_rank": 1066,
 "cefr": "a2",
 "phon_br": "/əˈvɔɪd/",
 "phon_n_am": "/əˈvɔɪd/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "verb",
   "translation": "избегать, сторониться",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "verb",
   "translation": "уклоняться",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "verb",
   "translation": "отменять, аннулировать",
   "examples": [],
   "register": [
    "юридическое"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.59 (end p.59), prev line: 'ное занятие; призвание', continuation=True
```
avoid [vd] v 1) избегать, сторо ниться 2) уклоняться 3) юр. отме нять, аннулировать avoidable [vdbl] a такой, которо го можно избежать; without ~ delay без излишних проволочек avoidance [vdns] n 1) избежание; ~ of strong drink воздержание от упот ребления спиртного 2) упразднение, отмена, аннулирование 3) (обыкн. церк.) вакансия
```
MECHANICAL FLAGS: [{"word": "avoid", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "avoid", "path": "meanings[0]", "kind": "empty_examples", "value": "избегать, сторониться"}, {"word": "avoid", "path": "meanings[1]", "kind": "empty_examples", "value": "уклоняться"}, {"word": "avoid", "path": "meanings[2]", "kind": "empty_examples", "value": "отменять, аннулировать"}]

## 3. camera  (freq 1067, cefr a1)
CANONICAL:
```json
{
 "word": "camera",
 "frequency_rank": 1067,
 "cefr": "a1",
 "phon_br": "/ˈkæmrə/",
 "phon_n_am": "/ˈkæmrə/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "фотоаппарат",
   "examples": [],
   "register": [
    "фотография"
   ],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "киноаппарат, кинокамера",
   "examples": [],
   "register": [
    "кинематография"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "камера",
   "examples": [],
   "register": [
    "телевидение"
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "сводчатое покрытие или помещение",
   "examples": [],
   "register": [
    "строительное"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.119 (end p.119), prev line: 'мея', continuation=True
```
camera [kæmr] n 1) фотоаппарат 2) киноаппарат, кинокамера 3) тлв. камера 4) стр. сводчатое покрытие или помещение ♦ in ~ а) юр. [суд] при закрытых дверях; б) без посто ронних; ~ eye амер. хорошая зри тельная память cameraman [kæmrmæn] n 1) кино оператор 2) фотограф, фоторепор тёр
```
MECHANICAL FLAGS: [{"word": "camera", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "camera", "path": "meanings[0]", "kind": "empty_examples", "value": "фотоаппарат"}, {"word": "camera", "path": "meanings[1]", "kind": "empty_examples", "value": "киноаппарат, кинокамера"}, {"word": "camera", "path": "meanings[2]", "kind": "empty_examples", "value": "камера"}, {"word": "camera", "path": "meanings[3]", "kind": "empty_examples", "value": "сводчатое покрытие или помещение"}]

## 4. cell  (freq 1069, cefr b2)
CANONICAL:
```json
{
 "word": "cell",
 "frequency_rank": 1069,
 "cefr": "b2",
 "phon_br": "/sel/",
 "phon_n_am": "/sel/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "тюремная камера",
   "examples": [
    {
     "en": "condemned cell",
     "ru": "камера смертников"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "келья",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "ячейка; ячея; ячейка",
   "examples": [],
   "register": [
    "политика"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "небольшой монастырь; обитель; скит",
   "examples": [],
   "register": [
    "историческое"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "клетка; клеточка",
   "examples": [],
   "register": [
    "биологическое"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "элемент",
   "examples": [],
   "register": [
    "электротехника"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "могила",
   "examples": [],
   "register": [
    "поэтическое"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "отсек, камера",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "секция крыла",
   "examples": [],
   "register": [
    "авиация"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "помещать в клетку",
   "examples": [],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "находиться в клетке",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "сидеть за решёткой (в тюрьме)",
   "examples": [],
   "register": [],
   "id": 12
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.131 (end p.131), prev line: 'брачия', continuation=True
```
cell [sel] 1. n 1) тюремная камера; condemned ~ камера смертников 2) келья 3) ячейка; ячея; полит. ячейка 4) ист. небольшой монас тырь; обитель; скит 5) биол. клетка; клеточка 6) эл. элемент 7) поэт. мо гила 8) тех. отсек, камера 9) ав. сек ция крыла 2. v 1) помещать в клетку 2) нахо диться в клетке 3) сидеть за решёт кой (в тюрьме) cellar [sel] 1. n 1) подвал; погреб 2) винный погреб; to keep a good ~ иметь хороший запас вин 2. v хранить в подвале, в погребе cellarage [selrd] n 1) подвалы, по греба 2) хранение в подвалах 3) пла та за хранение в подвалах cellarer [selr] n келарь (эконом в монастыре) cellaret [selret] n погребец cellist [telst] n (сокр. от violon cellist) виолончелист cello [tel	] n (pl os [	z]; сокр. от violoncello) виолончель cellophane [selfen] n целлофан ♦ wrapped in ~ неприступный, над менный cellphone ['	] разг. = cellular phone cellular [selj	l] a клеточный, кле точного строения; ячеистый; ~ tissue анат. клетчатка cellular phone [*	'	] n сото вый телефон cellulate [selj	let] a состоящий из клеток; ячеистый cellule [selju:l] n 1) биол. клеточка 2) ав. коробка крыльев cellulite [*%] n целлюлит celluloid [selj	l d] n 1) целлулоид 2) киноплёнка 3) разг. кино; to put smb. on ~ снимать в кино cellulose [selj	l	s] n 1) целлюлоза; клетчатка 2) attr.: ~ nitrate нитро целлюлоза Celsius [selss] 1. a: 11 degrees ~ 11 градусов по Цельсию (= 52° по Фаренгейту) 2. n термометр Цельсия; шкала тер мометра Цельсия Celt [kelt] n кельт
```
MECHANICAL FLAGS: [{"word": "cell", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "cell", "path": "meanings[1]", "kind": "empty_examples", "value": "келья"}, {"word": "cell", "path": "meanings[2]", "kind": "empty_examples", "value": "ячейка; ячея; ячейка"}, {"word": "cell", "path": "meanings[3]", "kind": "empty_examples", "value": "небольшой монастырь; обитель; скит"}, {"word": "cell", "path": "meanings[4]", "kind": "empty_examples", "value": "клетка; клеточка"}, {"word": "cell", "path": "meanings[5]", "kind": "empty_examples", "value": "элемент"}, {"word": "cell", "path": "meanings[6]", "kind": "empty_examples", "value": "могила"}, {"word": "cell", "path": "meanings[7]", "kind": "empty_examples", "value": "отсек, камера"}, {"word": "cell", "path": "meanings[8]", "kind": "empty_examples", "value": "секция крыла"}, {"word": "cell", "path": "meanings[9]", "kind": "empty_examples", "value": "помещать в клетку"}, {"word": "cell", "path": "meanings[10]", "kind": "empty_examples", "value": "находиться в клетке"}, {"word": "cell", "path": "meanings[11]", "kind": "empty_examples", "value": "сидеть за решёткой (в тюрьме)"}]

## 5. coast  (freq 1070, cefr a2)
CANONICAL:
```json
{
 "word": "coast",
 "frequency_rank": 1070,
 "cefr": "a2",
 "phon_br": "/kəʊst/",
 "phon_n_am": "/kəʊst/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "морской берег, побережье",
   "examples": [],
   "register": [
    "морской термин"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "спуск под уклон с выключенным мотором или без педалей",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "спуск с горы на санках",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "снежная горка",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "verb",
   "translation": "спускаться под уклон с выключенным мотором или без педалей",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "делать успехи без особого усилия",
   "examples": [],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "кататься с горы",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "плавать вдоль побережья",
   "examples": [],
   "register": [],
   "id": 8,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.154 (end p.154), prev line: '2) грубеть', continuation=True
```
coast [k	st] 1. n 1) морской берег, побережье 2) спуск под уклон с вы ключенным мотором или без педа лей 3) амер. спуск с горы на санках 4) амер. снежная горка ♦ the ~ is clear путь свободен, препятствий нет 2. v 1) спускаться под уклон с вы ключенным мотором или без педа лей 2) делать успехи без особого усилия 3) амер. кататься с горы 4) плавать вдоль побережья coastal [k	stl] 1. a береговой; ~ traf fic каботажное плавание; ~ command береговая охрана; ~ submarine под водная лодка прибрежного дейст вия 2. n судно береговой охраны coaster [k	st] n 1) каботажное судно 2) подставка для стакана (и т. п.); серебряный поднос (часто на колёсиках) для графина 3) житель берегового района coastguard [k	st:d] n береговая охрана; амер. морская пограничная служба coasting [k	st] 1. pres. p. от coast 2 2. n 1) каботажное судоходство 2) амер. спуск с горы; катанье с гор 3) attr. каботажный; ~ trade кабо тажная торговля coastline [k	stlan] n береговая ли ния coast waiter [k	stwet] n та моженный чиновник, надзирающий за каботажными судами coast warning [k	stw :n] n мор. штормовой сигнал coastwise [k	stwaz] 1. a каботаж ный 2. adv вдоль побережья
```
MECHANICAL FLAGS: [{"word": "coast", "path": "meanings", "kind": "primary_count", "value": [1, 2, 5, 6, 8]}, {"word": "coast", "path": "meanings[0]", "kind": "empty_examples", "value": "морской берег, побережье"}, {"word": "coast", "path": "meanings[1]", "kind": "empty_examples", "value": "спуск под уклон с выключенным мотором или без педалей"}, {"word": "coast", "path": "meanings[2]", "kind": "empty_examples", "value": "спуск с горы на санках"}, {"word": "coast", "path": "meanings[3]", "kind": "empty_examples", "value": "снежная горка"}, {"word": "coast", "path": "meanings[4]", "kind": "empty_examples", "value": "спускаться под уклон с выключенным мотором или без педалей"}, {"word": "coast", "path": "meanings[5]", "kind": "empty_examples", "value": "делать успехи без особого усилия"}, {"word": "coast", "path": "meanings[6]", "kind": "empty_examples", "value": "кататься с горы"}, {"word": "coast", "path": "meanings[7]", "kind": "empty_examples", "value": "плавать вдоль побережья"}]

## 6. drug  (freq 1071, cefr a2)
CANONICAL:
```json
{
 "word": "drug",
 "frequency_rank": 1071,
 "cefr": "a2",
 "phon_br": "/drʌɡ/",
 "phon_n_am": "/drʌɡ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "лекарство, медикамент",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "наркотик",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "неходовой товар; то, что никому не нужно",
   "examples": [
    {
     "en": "a drug on the market",
     "ru": "неходовой товар (залежавшийся на рынке)"
    }
   ],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: лекарственный",
   "examples": [
    {
     "en": "drug plants",
     "ru": "лекарственные растения"
    }
   ],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: наркотический",
   "examples": [
    {
     "en": "the drug habit",
     "ru": "наркомания"
    },
    {
     "en": "drug addict (or taker)",
     "ru": "наркоман"
    }
   ],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "verb",
   "translation": "подмешивать наркотики или яд (в пищу)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "verb",
   "translation": "давать наркотики",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "употреблять наркотики",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "притуплять (чувства)",
   "examples": [],
   "register": [],
   "id": 9
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.256 (end p.257), prev line: 'ная работа', continuation=True
```
drug [dr] 1. n 1) лекарство, меди камент 2) наркотик 3) неходовой товар; то, что никому не нужно (обыкн. ~ in или on the market) 4) attr. лекарственный; ~ plants ле карственные растения 5) attr. нарко тический; ~ addict (или taker) нар коман; the ~ habit наркомания 2. v 1) подмешивать наркотики или яд (в пищу) 2) давать наркотики 3) употреблять наркотики 4) приту плять (чувства) drugget [drt] n драгет (грубая шерстяная материя для полови ков) druggist [drst] n амер. 1) аптека (тж. ~'s) 2) фармацевт druggy [dr] n разг. наркоман drug squad [drskw d] n отряд по борьбе с наркоманией drugstore [drst:] n амер. аптекар ский магазин, торгующий лекар ствами, мороженым, кофе, журнала ми и т. п. Druid 243 duchy Druid [dru:d] n ист. друид, жрец
```
MECHANICAL FLAGS: [{"word": "drug", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "drug", "path": "meanings[0]", "kind": "empty_examples", "value": "лекарство, медикамент"}, {"word": "drug", "path": "meanings[1]", "kind": "empty_examples", "value": "наркотик"}, {"word": "drug", "path": "meanings[5]", "kind": "empty_examples", "value": "подмешивать наркотики или яд (в пищу)"}, {"word": "drug", "path": "meanings[6]", "kind": "empty_examples", "value": "давать наркотики"}, {"word": "drug", "path": "meanings[7]", "kind": "empty_examples", "value": "употреблять наркотики"}, {"word": "drug", "path": "meanings[8]", "kind": "empty_examples", "value": "притуплять (чувства)"}]

## 7. economy  (freq 1072, cefr b1)
CANONICAL:
```json
{
 "word": "economy",
 "frequency_rank": 1072,
 "cefr": "b1",
 "phon_br": "/ɪˈkɒnəmi/",
 "phon_n_am": "/ɪˈkɑːnəmi/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "хозяйство, экономика",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "экономия, бережливость",
   "examples": [],
   "register": [
    "экономика"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "часто при мн. ч.: сэкономленное; сбережения",
   "examples": [
    {
     "en": "little economies",
     "ru": "маленькие сбережения"
    }
   ],
   "register": [
    "британское"
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "структура, организация",
   "examples": [],
   "register": [
    "строительное"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.162 (end p.162), prev line: 'command', continuation=True
```
economy [#, #] n командная экономика CommanderinChief [km:ndr nti:f] n 1) главнокомандующий; командующий войсками округа 2) мор. командующий флотом или отдельной эскадрой commandinchief [km:ndnti:f] n главное командование
```
SOURCE ARTICLE 2: Muller 2021 PDF p.264 (end p.264), prev line: 'номайзер, подогреватель', continuation=True
```
economy [ kn	m ] n 1) хозяйство, экономика 2) экономия, бережли вость 3) (часто pl) сэкономленное; сбережения; little economies малень кие сбережения 4) структура, орга низация economy class [ kn	m kl:s] n тури стический класс (на самолёте)
```
MECHANICAL FLAGS: [{"word": "economy", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "economy", "path": "meanings[0]", "kind": "empty_examples", "value": "хозяйство, экономика"}, {"word": "economy", "path": "meanings[1]", "kind": "empty_examples", "value": "экономия, бережливость"}, {"word": "economy", "path": "meanings[3]", "kind": "empty_examples", "value": "структура, организация"}]

## 8. environment  (freq 1073, cefr a2)
CANONICAL:
```json
{
 "word": "environment",
 "frequency_rank": 1073,
 "cefr": "a2",
 "phon_br": "/ɪnˈvaɪrənmənt/",
 "phon_n_am": "/ɪnˈvaɪrənmənt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "окружение, окружающая обстановка",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "окружающая среда",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.277 (end p.278), prev line: 'r\x07n] v окружать', continuation=True
```
environment [ nva rnm	nt] n 1) ок ружение, окружающая обстановка 2) окружающая среда environmental 264 equality environmental [ nva rnmentl] a книжн. относящийся к окружа ющей среде; относящийся к борьбе с загрязнением окружающей среды; ~ research исследование окружа ющей среды environmentalist [ nva r	nment	l st] n учёный, занимающийся защитой окружающей среды
```
MECHANICAL FLAGS: [{"word": "environment", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "environment", "path": "meanings[0]", "kind": "empty_examples", "value": "окружение, окружающая обстановка"}, {"word": "environment", "path": "meanings[1]", "kind": "empty_examples", "value": "окружающая среда"}]

## 9. executive  (freq 1074, cefr b2)
CANONICAL:
```json
{
 "word": "executive",
 "frequency_rank": 1074,
 "cefr": "b2",
 "phon_br": "/ɪɡˈzekjətɪv/",
 "phon_n_am": "/ɪɡˈzekjətɪv/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "исполнительный; тж. административный; управляющий делами (в органах ООН); старший помощник командира",
   "examples": [
    {
     "en": "executive council",
     "ru": "исполнительный совет"
    },
    {
     "en": "executive committee",
     "ru": "исполнительный комитет"
    },
    {
     "en": "executive secretary",
     "ru": "ответственный секретарь"
    },
    {
     "en": "executive agreement",
     "ru": "договор, заключаемый президентом с иностранным государством и не требующий утверждения сената"
    },
    {
     "en": "executive order",
     "ru": "приказ президента"
    },
    {
     "en": "executive officer",
     "ru": "строевой офицер"
    },
    {
     "en": "executive session",
     "ru": "закрытое заседание (законодательного органа)"
    },
    {
     "en": "to go into executive session",
     "ru": "удаляться на закрытое заседание, совещание"
    }
   ],
   "register": [
    "американский английский",
    "морской термин"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "должностное лицо, руководитель, администратор (фирмы, компании)",
   "examples": [
    {
     "en": "business executives",
     "ru": "представители деловых кругов"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "исполнительная власть, исполнительный орган",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "глава исполнительной власти",
   "examples": [
    {
     "en": "Chief E.",
     "ru": "президент США"
    }
   ],
   "register": [
    "американский английский"
   ],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "начальник штаба (части); помощник командира",
   "examples": [],
   "register": [
    "американский английский",
    "военное"
   ],
   "id": 5,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.286 (end p.286), prev line: '\x04kju:n\t] n палач', continuation=True
```
executive [ zekjt v] 1. a исполни тельный; амер. тж. администра тивный; ~ council амер. исполнитель ный совет; ~ committee исполнитель ный комитет; ~ secretary ответствен ный секретарь; управляющий де лами (в органах ООН); ~ agreement амер. договор, заключаемый прези дентом с иностранным государс твом и не требующий утверждения сената; ~ order амер. приказ прези дента; ~ officer мор. строевой офи цер; амер. старший помощник ко мандира; ~ session амер. закрытое заседание (законодательного орга на); to go into ~ session амер. уда ляться на закрытое заседание, сове щание 2. n 1) должностное лицо, руко водитель, администратор (фирмы, компании); business ~s представите ли деловых кругов 2) (the ~) испол нительная власть, исполнительный орган 3) (E.) амер. глава испол нительной власти; Chief E. прези дент США 4) амер. воен. начальник штаба (части); помощник коман дира
```
MECHANICAL FLAGS: [{"word": "executive", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "executive", "path": "meanings[2]", "kind": "empty_examples", "value": "исполнительная власть, исполнительный орган"}, {"word": "executive", "path": "meanings[4]", "kind": "empty_examples", "value": "начальник штаба (части); помощник командира"}]

## 10. foot  (freq 1075, cefr a1)
CANONICAL:
```json
{
 "word": "foot",
 "frequency_rank": 1075,
 "cefr": "a1",
 "phon_br": "/fʊt/",
 "phon_n_am": "/fʊt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "ступня, нога (ниже щиколотки), лапа",
   "register": [],
   "examples": [
    {
     "en": "from head to foot",
     "ru": "с головы до ног"
    },
    {
     "en": "my left foot hurts",
     "ru": "у меня болит левая ступня"
    }
   ],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "подножие, нижняя часть (горы, страницы)",
   "register": [],
   "examples": [
    {
     "en": "at the foot of the hill",
     "ru": "у подножия холма"
    },
    {
     "en": "at the foot of the page",
     "ru": "внизу страницы"
    }
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "фут (мера длины = 30,48 см)",
   "register": [],
   "examples": [
    {
     "en": "six feet tall",
     "ru": "ростом шесть футов (около 183 см)"
    }
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "ножка (мебели), опора, стойка",
   "register": [],
   "examples": [
    {
     "en": "the foot of the bed",
     "ru": "изножье кровати"
    }
   ]
  },
  {
   "id": 5,
   "partOfSpeech": "noun",
   "translation": "носок (чулка)",
   "register": [],
   "examples": []
  },
  {
   "id": 6,
   "partOfSpeech": "noun",
   "translation": "стопа (в стихе)",
   "register": [
    "литературное"
   ],
   "examples": []
  },
  {
   "id": 7,
   "partOfSpeech": "verb",
   "translation": "идти пешком (в обороте foot it)",
   "register": [
    "разговорное"
   ],
   "examples": [
    {
     "en": "we had to foot it home",
     "ru": "нам пришлось идти домой пешком"
    }
   ]
  },
  {
   "id": 8,
   "partOfSpeech": "verb",
   "translation": "оплачивать (счёт, расходы: foot the bill)",
   "register": [],
   "examples": [
    {
     "en": "who is going to foot the bill?",
     "ru": "кто будет оплачивать счёт?"
    }
   ]
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "on foot",
   "partOfSpeech": "adverb",
   "translation": "пешком",
   "register": [],
   "examples": [
    {
     "en": "I go to work on foot",
     "ru": "я хожу на работу пешком"
    }
   ]
  },
  {
   "id": 2,
   "phrase": "foot the bill",
   "partOfSpeech": "verb",
   "translation": "оплатить счёт, расплатиться",
   "register": [
    "разговорное"
   ],
   "examples": []
  },
  {
   "id": 3,
   "phrase": "put one's feet up",
   "partOfSpeech": "verb",
   "translation": "отдохнуть, расслабиться",
   "register": [
    "разговорное"
   ],
   "examples": []
  },
  {
   "id": 4,
   "phrase": "set foot in",
   "partOfSpeech": "verb",
   "translation": "ступать ногой куда-либо, посещать",
   "register": [],
   "examples": []
  }
 ],
 "forms": {
  "plural": "feet"
 }
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.321 (end p.322), prev line: 'заботное существование', continuation=True
```
foot [ft] 1. (pl feet) 1) ступня; нога (ниже щиколотки); лапа (живот ного); to be on one's feet быть на ногах, оправиться после болезни; перен. стоять на своих ногах, быть самостоятельным, материально обес печенным 2) носок (чулка) 3) осно вание, опора, подножие; the ~ of a staircase основание лестницы 4) нижняя часть, нижний край; at the ~ (of the bed) в ногах (кровати); at the ~ of a page (of a table) в конце страницы (стола) 5) ножка (мебе ли); подножка, стойка 6) шаг, поход ка, поступь; at a ~'s pace шагом; fleet (или swift) of ~ поэт. быстроногий; light (heavy) ~ лёгкая (тяжёлая) по ступь; on ~ пешком; перен. в движе нии, в стадии приготовления; to put one's best ~ forward а) прибавить ша гу, поторопиться; б) делать всё воз можное; to run a good ~ хорошо бе жать (о лошади) 7) (pl часто без из мен.) фут (= 30,48 см); cubic ~ куби ческий фут; a square ~ of land пядь земли 8) прос. стопа 9) воен. уст. пехота 10) (pl s [s]) осадок; подо нки ♦ to be on ~ проектироваться; to put one's feet up бездельничать; to set (или to put, to have) one's ~ on the neck of smb. поработить когол.; to sweep (или carry) smb. off his feet вы звать чейл. восторг; сильно взвол новать, возбудить когол.; to fall on one's feet счастливо отделаться, удач но выйти из трудного положения; to put one's ~ down разг. занять твёр дую позицию; принять твёрдое ре шение; решительно воспротивиться; to put one's ~ in (или into) it разг. footage 308 for влипнуть, обмишулиться; совер шить бестактный поступок; сесть в лужу; to know (или to get, to find, to have, to take) the length of smb.'s ~ узнать чьюл. слабость, раскусить человека; under ~ на земле, под нога ми; my ~ ! (какая) чепуха! как бы не так! 2. v 1) (обыкн. ~ it) идти пешком 2) (обыкн. ~ it) танцевать 3) оплачи вать (расходы); to ~ the bill заплатить по счёту [см. тж. 4)] 4) подытожи вать; подсчитывать; to ~ the bill ис пытывать на себе последствия, рас плачиваться [см. тж. 3)] 5) надвязы вать (чулок) 6) составлять, достигать; his losses ~ up to £ 100 его убыток достигает 100 фунтов (стерлингов) 7) разг. лягать footage [ftd"] n 1) длина или рас стояние в футах 2) количество плён ки, предназначенной для показа, пе редачи и т. п. foot and mouth
```
MECHANICAL FLAGS: [{"word": "foot", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "foot", "path": "meanings[4]", "kind": "empty_examples", "value": "носок (чулка)"}, {"word": "foot", "path": "meanings[5]", "kind": "empty_examples", "value": "стопа (в стихе)"}, {"word": "foot", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "foot the bill"}, {"word": "foot", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "put one's feet up"}, {"word": "foot", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "set foot in"}, {"word": "foot", "path": "meanings[6].translation", "kind": "mixed_latin_in_ru", "value": "идти пешком (в обороте foot it)"}, {"word": "foot", "path": "meanings[7].translation", "kind": "mixed_latin_in_ru", "value": "оплачивать (счёт, расходы: foot the bill)"}]

## 11. hall  (freq 1076, cefr a2)
CANONICAL:
```json
{
 "word": "hall",
 "frequency_rank": 1076,
 "cefr": "a2",
 "phon_br": "/hɔːl/",
 "phon_n_am": "/hɔːl/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "холл; приёмная, вестибюль",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "коридор",
   "examples": [],
   "register": [
    "американизм"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "зал; большая комната",
   "examples": [
    {
     "en": "banqueting hall",
     "ru": "зал для банкетов"
    },
    {
     "en": "servants' hall",
     "ru": "помещение для слуг"
    }
   ],
   "register": []
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "здание, помещение общественного характера",
   "examples": [
    {
     "en": "Surgeons' H.",
     "ru": "помещение ассоциации хирургов"
    }
   ],
   "register": []
  },
  {
   "id": 5,
   "partOfSpeech": "noun",
   "translation": "общежитие при университете",
   "examples": [],
   "register": []
  },
  {
   "id": 6,
   "partOfSpeech": "noun",
   "translation": "столовая университетского колледжа",
   "examples": [],
   "register": []
  },
  {
   "id": 7,
   "partOfSpeech": "noun",
   "translation": "обед в университетской столовой",
   "examples": [],
   "register": []
  },
  {
   "id": 8,
   "partOfSpeech": "noun",
   "translation": "помещичий дом, усадьба",
   "examples": [],
   "register": []
  },
  {
   "id": 9,
   "partOfSpeech": "noun",
   "translation": "чертог",
   "examples": [],
   "register": [
    "поэтическое"
   ]
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.368 (end p.368), prev line: 'запах изо рта', continuation=True
```
hall [h:l] n 1) холл; приёмная, вести бюль 2) амер. коридор 3) зал; боль шая комната; banqueting ~ зал для банкетов; servants' ~ помещение для слуг 4) здание, помещение обще ственного характера; Surgeons' H. помещение ассоциации хирургов 5) общежитие при университете 6) столовая университетского кол леджа 7) обед в университетской столовой 8) помещичий дом, усадь ба 9) поэт. чертог halleluja(h) [hællu:j] n int аллилуйя halliard [hæljd] = halyard hallmark [h:lm:k] 1. n 1) пробирное клеймо, проба 2) отличительный признак; критерий 2. v 1) ставить пробу 2) устанавли вать критерий hallo [hl ] 1. int алло!, привет! 2. n приветствие; приветственный возглас; возглас удивления и т. п. 3. v здороваться; звать, окликать halloo [hlu:] 1. int 1) ату! 2) эй! 2. v 1) криком привлекать внимание 2) натравливать собак 3) подстре кать, науськивать hallow I [hl ] = halloo hallow II [hæl ] 1. n: All ~s = Hal lowmas 2. v 1) освящать 2) почитать, чтить Halloween, Hallowe'en [hæl i:n] n канун Дня Всех Святых Hallowmas [hælmæs] n церк. День Всех Святых (1 ноября) hallucinate [hlu:snet] n 1) вызы вать галлюцинацию 2) галлюцини ровать; страдать галлюцинациями hallucination [hlu:snen] n галлю цинация hallucinatory [hlu:snt	r] a 1) вы зывающий галлюцинации 2) харак теризующийся галлюцинациями hallucinogen [hælu:snd n] n гал люциноген hallway [h:lwe] n 1) амер. коридор 2) прихожая
```
MECHANICAL FLAGS: [{"word": "hall", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "hall", "path": "meanings[0]", "kind": "empty_examples", "value": "холл; приёмная, вестибюль"}, {"word": "hall", "path": "meanings[1]", "kind": "empty_examples", "value": "коридор"}, {"word": "hall", "path": "meanings[4]", "kind": "empty_examples", "value": "общежитие при университете"}, {"word": "hall", "path": "meanings[5]", "kind": "empty_examples", "value": "столовая университетского колледжа"}, {"word": "hall", "path": "meanings[6]", "kind": "empty_examples", "value": "обед в университетской столовой"}, {"word": "hall", "path": "meanings[7]", "kind": "empty_examples", "value": "помещичий дом, усадьба"}, {"word": "hall", "path": "meanings[8]", "kind": "empty_examples", "value": "чертог"}]

## 12. mass  (freq 1077, cefr b2)
CANONICAL:
```json
{
 "word": "mass",
 "frequency_rank": 1077,
 "cefr": "b2",
 "phon_br": "/mæs/",
 "phon_n_am": "/mæs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "масса",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "груда; множество",
   "examples": [
    {
     "en": "in the mass",
     "ru": "в целом"
    },
    {
     "en": "he is a mass of bruises",
     "ru": "он весь в синяках"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "большая часть (чего-либо)",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: народные массы",
   "examples": [],
   "register": [
    "британское"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "масса",
   "examples": [],
   "register": [
    "физика"
   ],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "массирование; сосредоточение; ударная группа",
   "examples": [
    {
     "en": "mass of manreuvre",
     "ru": "манёвренный кулак"
    }
   ],
   "register": [
    "военное"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: массовый",
   "examples": [
    {
     "en": "a mass meeting",
     "ru": "массовый митинг"
    },
    {
     "en": "mass production",
     "ru": "поточное (или серийное) производство"
    }
   ],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "собирать(ся) в кучу",
   "examples": [],
   "register": [
    "собирательное"
   ],
   "id": 8,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "массировать, сосредоточивать",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 9,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.495 (end p.495), prev line: 'Mass, mass I [mæs] n месса, обедня', continuation=True
```
mass II [mæs] 1. n 1) масса 2) груда; множество; in the ~ в целом; he is a ~ of bruises он весь в синяках 3) (the ~) большая часть (чегол.) 4) pl на родные массы 5) физ. масса 6) воен. массирование; сосредоточение; ~ of manœuvre манёвренный кулак; удар ная группа 7) attr. массовый; a ~ meeting массовый митинг; ~ produc tion поточное (или серийное) произ водство 2. v 1) собирать(ся) в кучу 2) воен. массировать, сосредоточивать massacre [mæsk] 1. n резня; из биение, бойня; ~ of St. Bartholomew ист. Варфоломеевская ночь 2. v устраивать резню massage [mæs:] 1. n массаж 2. v массировать, делать массаж massage parlour [mæs:p:l] n 1) массажный салон 2) эвф. бор дель masseur [mæs:] n массажист masseuse [mæs:z] n массажистка massicot [mæskt] n массикот, окись свинца (жёлтая краска) massif [mæsi:f] n горный массив massive [mæsv] a 1) массивный, со лидный; тяжёлый, плотный 2) круп ный, большой 3) массированный, массовый 4) массовый 5) огромный; ~ success грандиозный успех; ~ pro gramme широкая программа mass media [mæsmi:d] = media II, 2) massproduce [mæsprdju:s] v про изводить, выпускать серийно massspectrograph [mæsspektr% r:f] n физ. массспектрограф massspectrometer [mæsspektrmt] n физ. массспектрометр massy [mæs] a солидный, массив ный
```
MECHANICAL FLAGS: [{"word": "mass", "path": "meanings", "kind": "primary_count", "value": [1, 2, 5, 8, 9]}, {"word": "mass", "path": "meanings[0]", "kind": "empty_examples", "value": "масса"}, {"word": "mass", "path": "meanings[2]", "kind": "empty_examples", "value": "большая часть (чего-либо)"}, {"word": "mass", "path": "meanings[3]", "kind": "empty_examples", "value": "при мн. ч.: народные массы"}, {"word": "mass", "path": "meanings[4].translation", "kind": "duplicate_translation", "value": "масса"}, {"word": "mass", "path": "meanings[4]", "kind": "empty_examples", "value": "масса"}, {"word": "mass", "path": "meanings[7]", "kind": "empty_examples", "value": "собирать(ся) в кучу"}, {"word": "mass", "path": "meanings[8]", "kind": "empty_examples", "value": "массировать, сосредоточивать"}]

## 13. meaning  (freq 1078, cefr a1)
CANONICAL:
```json
{
 "word": "meaning",
 "frequency_rank": 1078,
 "cefr": "a1",
 "phon_br": "/ˈmiːnɪŋ/",
 "phon_n_am": "/ˈmiːnɪŋ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "значение; смысл; важность",
   "examples": [
    {
     "en": "with meaning",
     "ru": "многозначительно"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "значащий; (много)значительный, выразительный",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.498 (end p.498), prev line: 'кий человек 2) жадина, скупердяй', continuation=True
```
meaning [mi:n] 1. pres. p. от mean III 2. n значение; смысл; важность; with ~ многозначительно 3. a значащий; (много)значитель ный, выразительный meaningful [mi:nfl] a многозначи тельный, выразительный meaningless [mi:!] a бессмыс ленный meaningly [mi:nl] adv 1) многозна чительно 2) сознательно, нарочно
```
MECHANICAL FLAGS: [{"word": "meaning", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "meaning", "path": "meanings[1]", "kind": "empty_examples", "value": "значащий; (много)значительный, выразительный"}]

## 14. mission  (freq 1079, cefr b2)
CANONICAL:
```json
{
 "word": "mission",
 "frequency_rank": 1079,
 "cefr": "b2",
 "phon_br": "/ɪmˈpɒsəbl/",
 "phon_n_am": "/ɪmˈpɑːsəbl/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "поручение, миссия",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "призвание, предназначение, цель (жизни)",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "командировка, поручение",
   "examples": [],
   "register": [
    "коммерческое"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "(боевая) задача; задание",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "миссия, делегация",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "миссионерская организация",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "миссионерская деятельность",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "миссия, резиденция миссионера",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "сборник миссионерских проповедей",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: миссионерский",
   "examples": [
    {
     "en": "mission style",
     "ru": "стиль (в архитектуре, мебели и т. п.), созданный по образцам старинных испанских католических миссий в Калифорнии"
    }
   ],
   "register": [
    "американский английский"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "посылать с поручением",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "вести миссионерскую работу",
   "examples": [],
   "register": [],
   "id": 12
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.511 (end p.511), prev line: 'павшие', continuation=True
```
mission [m n] 1. n 1) поручение, миссия 2) призвание, предназначе ние, цель (жизни) 3) командировка 4) воен. (боевая) задача; задание 5) миссия, делегация 6) миссио нерская организация 7) миссионер ская деятельность 8) миссия, рези денция миссионера 9) сборник мис сионерских проповедей 10) attr. миссионерский; ~ style амер. стиль (в архитектуре, мебели и т. п.), созданный по образцам старинных испанских католических миссий в Калифорнии 2. v 1) посылать с поручением 2) вести миссионерскую работу missionary [m nr] 1. n 1) миссио нер; проповедник 2) посланец, по сланник 2. a миссионерский missioner [m n] = missionary
```
MECHANICAL FLAGS: [{"word": "mission", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "mission", "path": "meanings[0]", "kind": "empty_examples", "value": "поручение, миссия"}, {"word": "mission", "path": "meanings[1]", "kind": "empty_examples", "value": "призвание, предназначение, цель (жизни)"}, {"word": "mission", "path": "meanings[2]", "kind": "empty_examples", "value": "командировка, поручение"}, {"word": "mission", "path": "meanings[3]", "kind": "empty_examples", "value": "(боевая) задача; задание"}, {"word": "mission", "path": "meanings[4]", "kind": "empty_examples", "value": "миссия, делегация"}, {"word": "mission", "path": "meanings[5]", "kind": "empty_examples", "value": "миссионерская организация"}, {"word": "mission", "path": "meanings[6]", "kind": "empty_examples", "value": "миссионерская деятельность"}, {"word": "mission", "path": "meanings[7]", "kind": "empty_examples", "value": "миссия, резиденция миссионера"}, {"word": "mission", "path": "meanings[8]", "kind": "empty_examples", "value": "сборник миссионерских проповедей"}, {"word": "mission", "path": "meanings[10]", "kind": "empty_examples", "value": "посылать с поручением"}, {"word": "mission", "path": "meanings[11]", "kind": "empty_examples", "value": "вести миссионерскую работу"}]

## 15. nine  (freq 1080, cefr a1)
CANONICAL:
```json
{
 "word": "nine",
 "frequency_rank": 1080,
 "cefr": "a1",
 "phon_br": "/naɪn/",
 "phon_n_am": "/naɪn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "numeral",
   "translation": "девять",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "девятка",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: девятый номер (размер перчаток и т. п.)",
   "examples": [],
   "register": [
    "британское"
   ],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "команда из 9 человек (в бейсболе)",
   "examples": [],
   "register": [
    "американский английский",
    "спортивное",
    "коммерческое"
   ],
   "id": 4,
   "primary": true
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "the N.",
   "partOfSpeech": "noun",
   "translation": "девять",
   "examples": [],
   "register": [
    "мифология",
    "музыка"
   ]
  },
  {
   "id": 2,
   "phrase": "dressed up to the nines",
   "partOfSpeech": "noun",
   "translation": "разодетый в пух и прах",
   "examples": [],
   "register": []
  },
  {
   "phrase": "nine tenths",
   "partOfSpeech": "noun",
   "translation": "почти всё",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "phrase": "up to the nines",
   "partOfSpeech": "noun",
   "translation": "в высшей степени",
   "examples": [],
   "register": [],
   "id": 4
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.536 (end p.537), prev line: 'ный человек', continuation=True
```
nine [nan] 1. num. card. девять ♦ ~ days' wonder злоба дня, кратко временная сенсация; ~ men's morris «мо      (на звание старинной английской иг ры); ~ times out of ten обычно, почти всегда; ~ tenths почти всё 2. n 1) девятка 2) pl девятый номер (размер перчаток и т. п.) 3) амер. спорт. команда из 9 человек (в бейс боле) ♦ the N. миф. девять муз; up to the ~s в высшей степени; to crack smb. up to the ~s превозносить ко гол. до небес; dressed up to the ~s разодетый в пух и прах ninefold [nanfld] 1. a девятикратный 2. adv в девять раз больше ninepins [nanpnz] n pl кегли nineteen [nanti:n] num. card. девят надцать ♦ to talk (или to go) ~ to the dozen говорить без конца, без умол ку, трещать nineteenth [nanti:n] 1. num. ord. девятнадцатый 2. n 1) девятнадцатая часть 2) (the ~) девятнадцатое число nineties [nantz] n pl 1) (the ~) девя ностые годы 2) девяносто лет; воз раст между девяноста и ста годами ninetieth 523 nobby ninetieth [nant] 1. num. ord. девя ностый 2. n девяностая часть ninety [nant] 1. num. card. девя носто; ~one девяносто один; ~two девяносто два и т. д. ♦ ~nine out of a hundred почти всё (или все) 2. n девяносто (единиц, штук)
```
MECHANICAL FLAGS: [{"word": "nine", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "nine", "path": "meanings[0].partOfSpeech", "kind": "unknown_pos", "value": "numeral"}, {"word": "nine", "path": "meanings[0]", "kind": "empty_examples", "value": "девять"}, {"word": "nine", "path": "meanings[1]", "kind": "empty_examples", "value": "девятка"}, {"word": "nine", "path": "meanings[2]", "kind": "empty_examples", "value": "при мн. ч.: девятый номер (размер перчаток и т. п.)"}, {"word": "nine", "path": "meanings[3]", "kind": "empty_examples", "value": "команда из 9 человек (в бейсболе)"}, {"word": "nine", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "the N."}, {"word": "nine", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "dressed up to the nines"}, {"word": "nine", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "nine tenths"}, {"word": "nine", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "up to the nines"}]

## 16. politics  (freq 1081, cefr b1)
CANONICAL:
```json
{
 "word": "politics",
 "frequency_rank": 1081,
 "cefr": "b1",
 "phon_br": "/ˈpɒlətɪks/",
 "phon_n_am": "/ˈpɑːlətɪks/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "политика; политическая жизнь",
   "examples": [],
   "register": [
    "политика"
   ],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "политические убеждения",
   "examples": [
    {
     "en": "what are his politics?",
     "ru": "каковы его политические убеждения?"
    }
   ],
   "register": [
    "политика"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "политическая деятельность",
   "examples": [
    {
     "en": "to go into politics",
     "ru": "посвятить себя политической деятельности"
    }
   ],
   "register": [
    "политика"
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "политические махинации",
   "examples": [],
   "register": [
    "американизм",
    "политика"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.612 (end p.612), prev line: 'politico [p\x05\x03l\x06t\x06k\x05\x04] n разг. политикан', continuation=True
```
politics [pltks] n pl (тж. употр. как sing) 1) политика; политическая жизнь 2) политические убеждения; what are his ~? каковы его политиче ские убеждения? 3) политическая деятельность; to go into ~ посвятить себя политической деятельности 4) амер. политические махинации
```
MECHANICAL FLAGS: [{"word": "politics", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "politics", "path": "meanings[0]", "kind": "empty_examples", "value": "политика; политическая жизнь"}, {"word": "politics", "path": "meanings[3]", "kind": "empty_examples", "value": "политические махинации"}]

## 17. pop  (freq 1082, cefr a2)
CANONICAL:
```json
{
 "word": "pop",
 "frequency_rank": 1082,
 "cefr": "a2",
 "phon_br": "/pɒp/",
 "phon_n_am": "/pɑːp/",
 "lists": {
  "oxford3000": true,
  "oxford5000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "отрывистый звук (хлопушки и т. п.)",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "шипучий напиток",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "выстрел",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "хлопать, выстреливать (о пробке)",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "внезапно спросить, огорошить вопросом",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "поджаривать кукурузные зёрна",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "verb",
   "translation": "трескаться (о каштанах в огне и т. п.)",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "палить, стрелять",
   "examples": [
    {
     "en": "pop off",
     "ru": "палить, стрелять"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "закладывать",
   "examples": [],
   "register": [
    "устаревшее"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "принимать (наркотики т. п.)",
   "examples": [
    {
     "en": "pop up",
     "ru": "неожиданно возникнуть"
    },
    {
     "en": "pop in",
     "ru": "всунуть; внезапно появиться"
    }
   ],
   "register": [
    "разговорное",
    "жаргон"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "adverb",
   "translation": "с шумом, внезапно; внезапно умереть; разориться",
   "examples": [
    {
     "en": "to go pop",
     "ru": "хлопнуть, выстрелить"
    }
   ],
   "register": [],
   "id": 11,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "папа",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "noun",
   "translation": "папаша (в обращении)",
   "examples": [],
   "register": [],
   "id": 13
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "pop in",
   "partOfSpeech": "verb",
   "translation": "всунуть; внезапно появиться",
   "examples": [],
   "register": []
  },
  {
   "id": 2,
   "phrase": "pop off",
   "partOfSpeech": "verb",
   "translation": "умереть (or pop off the hooks); внезапно уйти",
   "examples": [],
   "register": [
    "разговорное",
    "устаревшее"
   ]
  },
  {
   "id": 3,
   "phrase": "pop out",
   "partOfSpeech": "verb",
   "translation": "внезапно удалиться, отправиться; внезапно погаснуть",
   "examples": [],
   "register": [
    "сленг"
   ]
  },
  {
   "id": 4,
   "phrase": "pop up",
   "partOfSpeech": "verb",
   "translation": "неожиданно возникнуть",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "phrase": "to pop the question",
   "partOfSpeech": "verb",
   "translation": "сделать предложение",
   "examples": [],
   "register": [],
   "id": 5
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.614 (end p.614), prev line: 'poove [pu:v] = poof', continuation=True
```
pop I [pp] 1. n 1) отрывистый звук (хлопушки и т. п.) 2) разг. шипучий напиток 3) выстрел 2. v 1) хлопать, выстреливать (о проб ке) 2) разг. внезапно спросить, огоро шить вопросом 3) поджаривать ку курузные зёрна 4) трескаться (о каш танах в огне и т. п.) 5) разг. палить, стрелять (тж. ~ off) 6) уст. заклады вать 7) сл. принимать (наркотик и т. п.) ¬ ~ in а) всунуть; б) внезап но появиться; ~ off разг. а) умереть (тж. ~ off the hooks); б) внезапно уй ти; ~ out а) внезапно удалиться, от правиться; б) внезапно погаснуть; ~ up неожиданно возникнуть ♦ to ~ the question сделать предложение 3. adv с шумом, внезапно; to go ~ a) хлопнуть, выстрелить; б) внезап но умереть; в) разориться 4. int хлоп
```
SOURCE ARTICLE 2: Muller 2021 PDF p.614 (end p.614), prev line: '4. int хлоп', continuation=True
```
pop II [pp] n разг. популярный кон церт
```
SOURCE ARTICLE 3: Muller 2021 PDF p.614 (end p.614), prev line: 'церт', continuation=True
```
pop III [pp] n амер. разг. 1) папа 2) папаша (в обращении) pop art [pp:t] n попарт; искусство в стиле «поп» popcorn [ppk:n] n амер. жареные кукурузные зёрна; попкорн, воздуш ная кукуруза pope I [pp] n 1) (the P.) папа рим ский 2) священник; поп ♦ ~'s eye жирная часть бараньей ноги; ~'s head метла для обметания потолка; ~'s nose разг. гузка (жареной) птицы [ср. parson's nose]; P. Joan название карточной игры pope II [pp] 1. n пах 2. v ударить в пах popery [ppr] n пренебр. папизм, католицизм popeyed [ppad] a разг. 1) пуче глазый, с глазами навыкате 2) с ши роко открытыми глазами, напуган ный, удивлённый pop group [  '" ] n попгруппа popgun [ppn] n 1) пугач (игруш ка) 2) пренебр. плохое ружьё popinjay [ppnde] n 1) фат, хлыщ, щёголь 2) уст. попугай 3) ист. ми шень для стрельбы в виде попугая popish [pp] a пренебр. папист ский poplar [ppl] n тополь; black ~ чёр ный тополь, осокорь poplin [ppln] n поплин (ткань) popliteal [pplti:l] a анат. подко ленный pop music [  #,'"!] n попмузыка poppa [pp] = pop III poppet [ppt] n 1) ласк. крошка, ма лышка (особ. как обращение my ~) 2) тех. задняя бабка станка 3) = pop petvalve poppethead [ppthed] = poppet 2) poppetvalve [pptvælv] n тех. та рельчатый клапан poppied [ppd] a 1) поросший ма ком 2) снотворный, сонный popple [ppl] 1. n плескание, плеск 2. v 1) плескаться, волноваться 2) вскипать, бурлить poppy [pp] n бот. 1) мак 2) attr. ма ковый poppycock [ppkk] n уст. вздор, чепуха pops [pps] a амер. исполняющий классическую и популярную музыку popshop [ppp] n разг. ломбард pop star [  "] n попзвезда popsy [pps] n разг. куколка, красо точка (о молодой женщине) populace [ppjls] n 1) простой на род; массы 2) презр. чернь, сброд popular [ppjl] a 1) народный; ~ majority большинство народа, насе ления; ~ pressure давление народных масс 2) популярный; he is ~ with his pupils он пользуется любовью своих учеников 3) общераспространённый; широко известный; ~ newspapers га зеты с большим тиражом 4) общедо ступный; at ~ prices по общедоступ ным ценам popularity [ppjlært] n популяр ность popularization [ppjlrazen] n по пуляризация popularize [ppjlraz] v 1) популя ризировать 2) излагать в общедо ступной форме popularly [ppjll] adv 1) всем на родом, всенародно 2) популярно populate [ppjlet] v населять; засе лять population [ppjlen] n 1) (народо) население; жители; ~ at large всё насе ление 2) заселение 3) attr.: ~ control ограничение рождаемости; ~ pressure перенаселённость; ~ explosion стреми тельный рост (народо)населения, де мографический взрыв populism [  ,!#] n популизм populist [ppjlst] 1. n 1) популист (тж. ист.) 2) ист. народник (в Рос сии) 2. a популистский populous [ppjls] a густонаселён ный; (много)людный
```
MECHANICAL FLAGS: [{"word": "pop", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5, 11]}, {"word": "pop", "path": "meanings[0]", "kind": "empty_examples", "value": "отрывистый звук (хлопушки и т. п.)"}, {"word": "pop", "path": "meanings[1]", "kind": "empty_examples", "value": "шипучий напиток"}, {"word": "pop", "path": "meanings[2]", "kind": "empty_examples", "value": "выстрел"}, {"word": "pop", "path": "meanings[3]", "kind": "empty_examples", "value": "хлопать, выстреливать (о пробке)"}, {"word": "pop", "path": "meanings[4]", "kind": "empty_examples", "value": "внезапно спросить, огорошить вопросом"}, {"word": "pop", "path": "meanings[5]", "kind": "empty_examples", "value": "поджаривать кукурузные зёрна"}, {"word": "pop", "path": "meanings[6]", "kind": "empty_examples", "value": "трескаться (о каштанах в огне и т. п.)"}, {"word": "pop", "path": "meanings[8]", "kind": "empty_examples", "value": "закладывать"}, {"word": "pop", "path": "meanings[11]", "kind": "empty_examples", "value": "папа"}, {"word": "pop", "path": "meanings[12]", "kind": "empty_examples", "value": "папаша (в обращении)"}, {"word": "pop", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "pop in"}, {"word": "pop", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "pop off"}, {"word": "pop", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "pop out"}, {"word": "pop", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "pop up"}, {"word": "pop", "path": "phrases[4]", "kind": "phrase_empty_examples", "value": "to pop the question"}, {"word": "pop", "path": "phrases[1].translation", "kind": "mixed_latin_in_ru", "value": "умереть (or pop off the hooks); внезапно уйти"}]

## 18. Saturday  (freq 1083, cefr a1)
CANONICAL:
```json
{
 "word": "Saturday",
 "frequency_rank": 1083,
 "cefr": "a1",
 "phon_br": "/ˈsætədeɪ/",
 "phon_n_am": "/ˈsætərdeɪ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "суббота",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.704 (end p.704), prev line: 'способность', continuation=True
```
Saturday [sætde] n суббота Saturn [sæt :n] n астр., римск. миф. Сатурн
```
MECHANICAL FLAGS: [{"word": "Saturday", "path": "meanings[0]", "kind": "empty_examples", "value": "суббота"}]

## 19. status  (freq 1084, cefr b2)
CANONICAL:
```json
{
 "word": "status",
 "frequency_rank": 1084,
 "cefr": "b2",
 "phon_br": "/ˈsteɪtəs/",
 "phon_n_am": "/ˈsteɪtəs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "статус, общественное положение",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "состояние, положение дел",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "статус; гражданское состояние",
   "examples": [],
   "register": [
    "юридическое"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.774 (end p.774), prev line: 'выше среднего роста', continuation=True
```
status [stets] n 1) статус, обще ственное положение 2) состояние, положение дел 3) юр. статус; граж данское состояние status quo [	stetskw] n статускво
```
MECHANICAL FLAGS: [{"word": "status", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "status", "path": "meanings[0]", "kind": "empty_examples", "value": "статус, общественное положение"}, {"word": "status", "path": "meanings[1]", "kind": "empty_examples", "value": "состояние, положение дел"}, {"word": "status", "path": "meanings[2]", "kind": "empty_examples", "value": "статус; гражданское состояние"}]

## 20. therefore  (freq 1085, cefr b1)
CANONICAL:
```json
{
 "word": "therefore",
 "frequency_rank": 1085,
 "cefr": "b1",
 "phon_br": "/ˈðeəfɔː(r)/",
 "phon_n_am": "/ˈðerfɔːr/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adverb",
   "translation": "поэтому, следовательно",
   "examples": [],
   "register": [
    "поэтическое"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.819 (end p.819), prev line: 'в обмен на это', continuation=True
```
therefore [ef:] adv поэтому, сле довательно
```
MECHANICAL FLAGS: [{"word": "therefore", "path": "meanings[0]", "kind": "empty_examples", "value": "поэтому, следовательно"}]
