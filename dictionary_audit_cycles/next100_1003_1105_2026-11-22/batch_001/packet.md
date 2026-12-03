# Batch 1: canonical records + isolated Muller 2021 article text

Canonical dataset: /Users/emin/skill-flow-from-antigravity/src/data/oxford_5000.json
Muller raw text: /Users/emin/skill-flow-from-antigravity/tmp/muller_full_text.txt

## 1. marriage  (freq 1003, cefr b1)
CANONICAL:
```json
{
 "word": "marriage",
 "frequency_rank": 1003,
 "cefr": "b1",
 "phon_br": "/ˈmærɪdʒ/",
 "phon_n_am": "/ˈmærɪdʒ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "брак; замужество; женитьба",
   "examples": [
    {
     "en": "marriage of convenience",
     "ru": "брак по расчёту"
    },
    {
     "en": "to contract a marriage",
     "ru": "заключать брак"
    },
    {
     "en": "to give in marriage",
     "ru": "выдавать замуж"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "свадьба",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "тесное единение, тесный союз",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "реакт. стыковка ступеней ракеты; соединение",
   "examples": [],
   "register": []
  },
  {
   "id": 5,
   "partOfSpeech": "noun",
   "translation": "марьяж",
   "examples": [],
   "register": [
    "карточное"
   ]
  },
  {
   "id": 6,
   "partOfSpeech": "noun",
   "translation": "брачный; закрепление определённого имущества за (будущей) женой",
   "examples": [
    {
     "en": "marriage licence",
     "ru": "разрешение на брак"
    },
    {
     "en": "marriage bonds",
     "ru": "брачные узы"
    },
    {
     "en": "marriage certificate (or lines)",
     "ru": "свидетельство о браке"
    },
    {
     "en": "marriage articles (or settlement)",
     "ru": "брачный контракт, касающийся имущества"
    }
   ],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.494 (end p.494), prev line: 'бот. песколюб, песчаный тростник', continuation=True
```
marriage [mærd] n 1) брак; замуже ство; женитьба; ~ of convenience брак по расчёту; to contract a ~ заключать брак; to give in ~ выдавать замуж 2) свадьба 3) тесное единение, тес ный союз 4) реакт. стыковка ступе ней ракеты; соединение 5) карт. ма рьяж 6) attr. брачный; ~ licence разре шение на брак; ~ bonds брачные узы; ~ certificate (или lines) свидетельство о браке; ~ articles (или settlement) брачный контракт, касающийся иму щества; закрепление определённого имущества за (будущей) женой marriageable [mærdbl] a взрос лый, достигший брачного возраста
```
MECHANICAL FLAGS: [{"word": "marriage", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "marriage", "path": "meanings[1]", "kind": "empty_examples", "value": "свадьба"}, {"word": "marriage", "path": "meanings[2]", "kind": "empty_examples", "value": "тесное единение, тесный союз"}, {"word": "marriage", "path": "meanings[3]", "kind": "empty_examples", "value": "реакт. стыковка ступеней ракеты; соединение"}, {"word": "marriage", "path": "meanings[4]", "kind": "empty_examples", "value": "марьяж"}]

## 2. necessary  (freq 1004, cefr a2)
CANONICAL:
```json
{
 "word": "necessary",
 "frequency_rank": 1004,
 "cefr": "a2",
 "phon_br": "/ˈnesəsəri/",
 "phon_n_am": "/ˈnesəseri/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "необходимый, нужный",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "неизбежный",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "вынужденный, недобровольный",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "(обыкн. при мн. ч.:) необходимое",
   "examples": [
    {
     "en": "the necessaries (of life)",
     "ru": "предметы первой необходимости"
    }
   ],
   "register": [
    "британское"
   ],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "деньги",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 5,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.530 (end p.530), prev line: 'зательно, непременно 2) неизбежно', continuation=True
```
necessary [ ""] 1. a 1) необхо димый, нужный 2) неизбежный 3) вынужденный, недобровольный 2. n 1) (обыкн. pl) необходимое; the necessaries (of life) предметы пер вой необходимости 2) (the ~) разг. деньги
```
MECHANICAL FLAGS: [{"word": "necessary", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "necessary", "path": "meanings[0]", "kind": "empty_examples", "value": "необходимый, нужный"}, {"word": "necessary", "path": "meanings[1]", "kind": "empty_examples", "value": "неизбежный"}, {"word": "necessary", "path": "meanings[2]", "kind": "empty_examples", "value": "вынужденный, недобровольный"}, {"word": "necessary", "path": "meanings[4]", "kind": "empty_examples", "value": "деньги"}]

## 3. rich  (freq 1005, cefr a1)
CANONICAL:
```json
{
 "word": "rich",
 "frequency_rank": 1005,
 "cefr": "a1",
 "phon_br": "/rɪtʃ/",
 "phon_n_am": "/rɪtʃ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "богатый (in — чем-либо)",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "ценный, дорогой, роскошный",
   "examples": [
    {
     "en": "a rich suggestion",
     "ru": "ценное предложение"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "обильный, изобилующий; плодородный",
   "examples": [
    {
     "en": "rich soil",
     "ru": "тучная почва"
    },
    {
     "en": "rich harvest",
     "ru": "богатый урожай"
    },
    {
     "en": "rich in minerals",
     "ru": "богатый минералами"
    }
   ],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "adjective",
   "translation": "жирный; сдобный",
   "examples": [
    {
     "en": "rich milk",
     "ru": "жирное молоко"
    },
    {
     "en": "rich dish",
     "ru": "питательное блюдо"
    },
    {
     "en": "rich cream",
     "ru": "густые сливки"
    }
   ],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "мягкий, низкий, глубокий (о тоне)",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "adjective",
   "translation": "густой, интенсивный, яркий (о цвете)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "adjective",
   "translation": "пряный; сильный (о запахе)",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "adjective",
   "translation": "сочный (о фруктах)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "adjective",
   "translation": "забавный (о происшествии, мысли, предложении и т. п.)",
   "examples": [
    {
     "en": "that's rich!",
     "ru": "вот это забавно!"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: богачи, богатые",
   "examples": [],
   "register": [
    "собирательное",
    "британское"
   ],
   "id": 10,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.683 (end p.683), prev line: 'вар', continuation=True
```
rich [rt] 1. a 1) богатый (in — чемл.) 2) ценный, дорогой, роскошный; a ~ suggestion ценное предложение 3) обильный, изобилующий; плодо родный; ~ soil тучная почва; ~ harvest богатый урожай; ~ in minerals бога тый минералами 4) жирный; сдоб ный; ~ milk жирное молоко; ~ dish питательное блюдо; ~ cream густые сливки 5) мягкий, низкий, глубокий (о тоне) 6) густой, интенсивный, яр кий (о цвете) 7) пряный; сильный (о запахе) 8) сочный (о фруктах) 9) разг. забавный (о происшествии, мысли, предложении и т. п.); that's ~! вот это забавно! 2. n (the ~) pl собир. богачи, богатые Richard Roe [rtdr] n юр. ответ чик в судебном процессе (употр. нарицательно о человеке, настоя щее имя которого неизвестно) [см. тж. John Doe] riches [rtz] n pl 1) богатство, оби лие 2) богатства, сокровища; the ~ of the soil сокровища недр richly [rtl] adv 1) богато, роскошно 2) вполне, основательно; полностью; he ~ deserves punishment он вполне заслуживает наказания richness [rtns] n 1) богатство 2) плодородие 3) сдобность, жир ность (пищи) 4) яркость, живость (красок и т. п.) 5) сочность (плода) Richter scale [rktskel] n шкала Рихтера
```
MECHANICAL FLAGS: [{"word": "rich", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4, 10]}, {"word": "rich", "path": "meanings[0]", "kind": "empty_examples", "value": "богатый (in — чем-либо)"}, {"word": "rich", "path": "meanings[4]", "kind": "empty_examples", "value": "мягкий, низкий, глубокий (о тоне)"}, {"word": "rich", "path": "meanings[5]", "kind": "empty_examples", "value": "густой, интенсивный, яркий (о цвете)"}, {"word": "rich", "path": "meanings[6]", "kind": "empty_examples", "value": "пряный; сильный (о запахе)"}, {"word": "rich", "path": "meanings[7]", "kind": "empty_examples", "value": "сочный (о фруктах)"}, {"word": "rich", "path": "meanings[9]", "kind": "empty_examples", "value": "при мн. ч.: богачи, богатые"}]

## 4. skin  (freq 1006, cefr a2)
CANONICAL:
```json
{
 "word": "skin",
 "frequency_rank": 1006,
 "cefr": "a2",
 "phon_br": "/skɪn/",
 "phon_n_am": "/skɪn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "кожа; шкура",
   "examples": [
    {
     "en": "outer skin",
     "ru": "эпидерма"
    }
   ],
   "register": [
    "анатомия"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "выделанная шкура (животного)",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "кожура, кожица",
   "examples": [
    {
     "en": "baked potatoes in their skins",
     "ru": "картофель в мундире"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "наружный слой, оболочка; плёнка",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "мех (для вина)",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "обшивка (судна и т. п.)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "verb",
   "translation": "ссадить, содрать кожу",
   "examples": [],
   "register": [],
   "id": 7,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "сдирать кожу, шкуру; снимать кожуру",
   "examples": [],
   "register": [],
   "id": 8,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "покрывать(ся) кожей (обыкн. skin over); зарубцеваться (обыкн. skin over)",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "обобрать дочиста",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 10
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "to jump out of one's skin",
   "partOfSpeech": "verb",
   "translation": "быть вне себя (от радости, удивления и т. п.)",
   "examples": [],
   "register": []
  },
  {
   "phrase": "to change one's skin",
   "partOfSpeech": "noun",
   "translation": "неузнаваемо измениться",
   "examples": [],
   "register": [],
   "id": 2
  },
  {
   "phrase": "to skin a flint",
   "partOfSpeech": "verb",
   "translation": "скряжничать, быть скаредным",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "phrase": "to keep one's eyes skinned",
   "partOfSpeech": "verb",
   "translation": "смотреть в оба",
   "examples": [],
   "register": [],
   "id": 4
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.741 (end p.741), prev line: 'пой, экономный', continuation=True
```
skin [skn] 1. n 1) кожа; шкура; outer ~ анат. эпидерма 2) выделанная шку ра (животного) 3) кожура, кожица; baked potatoes in their ~s картофель в мундире 4) наружный слой, обо лочка; плёнка 5) мех (для вина) 6) обшивка (судна и т. п.) ♦ in (или with) a whole ~ цел и невредим; to escape with (или by) the ~ of one's teeth елееле спастись; to get under the ~ досаждать, раздражать, дей ствовать на нервы; to change one's ~ неузнаваемо измениться; to have a thick (thin) ~ быть нечувствитель ным (очень чувствительным); to jump out of one's ~ быть вне себя (от радости, удивления и т. п.); to keep a whole ~, to save one's ~ спасти свою шкуру; mere (или only) ~ and bone кожа да кости 2. v 1) ссадить, содрать кожу 2) сди рать кожу, шкуру; снимать кожуру 3) покрывать(ся) кожей (обыкн. ~ over); зарубцеваться (обыкн. ~ over) 4) разг. обобрать дочиста ♦ to ~ a flint скряжничать, быть скаредным; to keep one's eyes ~ned смотреть в оба skindeep [	skndi:p] 1. a поверхно стный, неглубокий (о чувствах и т. п.) 2. adv поверхностно skin diver [skndav] n 1) аквалан гист, спортсмен, занимающийся под водным плаванием 2) ловец жемчуга skinflint [sknflnt] n скряга skinful [sknfl] n разг. полный мех (вина) skin game [sknem] n амер. разг. мошенничество, обман skin graft [skn	r:ft] n мед. 1) пере садка кожи 2) трансплантат skinheads [sknhedz] n pl «бритого ловые», хулиганствующие молодёж ные группировки skinner [skn] n 1) кожевник 2) скорняк 3) амер. разг. погонщик мулов 4) разг. обманщик 5) амер. водитель (трактора или бульдозера) skinny [skn] a 1) тощий, кожа да ко сти 2) = skintight skinnydipping [skndp] n амер. разг. купание нагишом skintight [	skntat] a плотно облега ющий, обтягивающий (об одежде)
```
MECHANICAL FLAGS: [{"word": "skin", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 7, 8]}, {"word": "skin", "path": "meanings[1]", "kind": "empty_examples", "value": "выделанная шкура (животного)"}, {"word": "skin", "path": "meanings[3]", "kind": "empty_examples", "value": "наружный слой, оболочка; плёнка"}, {"word": "skin", "path": "meanings[4]", "kind": "empty_examples", "value": "мех (для вина)"}, {"word": "skin", "path": "meanings[5]", "kind": "empty_examples", "value": "обшивка (судна и т. п.)"}, {"word": "skin", "path": "meanings[6]", "kind": "empty_examples", "value": "ссадить, содрать кожу"}, {"word": "skin", "path": "meanings[7]", "kind": "empty_examples", "value": "сдирать кожу, шкуру; снимать кожуру"}, {"word": "skin", "path": "meanings[8]", "kind": "empty_examples", "value": "покрывать(ся) кожей (обыкн. skin over); зарубцеваться (обыкн. skin over)"}, {"word": "skin", "path": "meanings[9]", "kind": "empty_examples", "value": "обобрать дочиста"}, {"word": "skin", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "to jump out of one's skin"}, {"word": "skin", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "to change one's skin"}, {"word": "skin", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "to skin a flint"}, {"word": "skin", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "to keep one's eyes skinned"}, {"word": "skin", "path": "meanings[8].translation", "kind": "mixed_latin_in_ru", "value": "покрывать(ся) кожей (обыкн. skin over); зарубцеваться (обыкн. skin over)"}]

## 5. sweet  (freq 1007, cefr a2)
CANONICAL:
```json
{
 "word": "sweet",
 "frequency_rank": 1007,
 "cefr": "a2",
 "phon_br": "/swiːt/",
 "phon_n_am": "/swiːt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "сладкий",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "душистый",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "мелодичный, благозвучный",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "adjective",
   "translation": "пресный; свежий; неиспорченный",
   "examples": [
    {
     "en": "sweet butter",
     "ru": "несолёное масло"
    },
    {
     "en": "sweet water",
     "ru": "пресная вода"
    },
    {
     "en": "to keep the room sweet",
     "ru": "хорошо проветрить комнату"
    },
    {
     "en": "is the milk sweet?",
     "ru": "молоко не скисло?"
    }
   ],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "adjective",
   "translation": "приятный; ласковый",
   "examples": [
    {
     "en": "sweet disposition",
     "ru": "мягкий характер"
    },
    {
     "en": "sweet face",
     "ru": "привлекательное лицо"
    },
    {
     "en": "sweet words",
     "ru": "ласковые слова"
    }
   ],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "adjective",
   "translation": "любимый; милый",
   "examples": [
    {
     "en": "sweet one",
     "ru": "любимый, любимая (в обращении)"
    }
   ],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "adjective",
   "translation": "влюблённый",
   "examples": [
    {
     "en": "to be sweet on smb.",
     "ru": "быть влюблённым в кого-либо"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "adjective",
   "translation": "плодородный (о почве)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "леденец; конфета",
   "examples": [],
   "register": [],
   "id": 9,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "сладкое (как блюдо)",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 10,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "сладость, сладкий вкус",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 11
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: наслаждения",
   "examples": [
    {
     "en": "the sweets of life",
     "ru": "радости жизни"
    }
   ],
   "register": [
    "британское"
   ],
   "id": 12
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: ароматы",
   "examples": [],
   "register": [
    "британское"
   ],
   "id": 13
  },
  {
   "partOfSpeech": "noun",
   "translation": "(обыкн. в обращении) дорогой, дорогая; милый, милая; любимый, любимая",
   "examples": [],
   "register": [],
   "id": 14
  }
 ],
 "phrases": [
  {
   "phrase": "at one's own sweet will",
   "partOfSpeech": "adjective",
   "translation": "как вздумается, наобум",
   "examples": [],
   "register": [],
   "id": 1
  },
  {
   "phrase": "she's sweet",
   "partOfSpeech": "adjective",
   "translation": "= всё отлично",
   "examples": [],
   "register": [
    "жаргон",
    "австралийский английский"
   ],
   "id": 2
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.801 (end p.801), prev line: 'скачках, тотализатор', continuation=True
```
sweet [swi:t] 1. a 1) сладкий 2) души стый 3) мелодичный, благозвучный 4) пресный; свежий; неиспорчен ный; ~ butter несолёное масло; ~ water пресная вода; is the milk ~? молоко не скисло?; to keep the room ~ хорошо проветрить комнату 5) приятный; ласковый; ~ disposition мягкий характер; ~ face привлека тельное лицо; ~ words ласковые сло ва 6) любимый; милый; ~ one люби мый, любимая (в обращении) 7) разг. влюблённый; to be ~ on smb. быть влюблённым в когол. 8) плодород ный (о почве) ♦ at one's own ~ will как вздумается, наобум; she's ~ австрал. сл. ≅ всё отлично 2. n 1) леденец; конфета 2) сладкое (как блюдо) 3) сладость, сладкий вкус 4) pl наслаждения; the ~s of life радости жизни 5) (обыкн. pl) арома ты 6) (обыкн. в обращении) доро гой, дорогая; милый, милая; люби мый, любимая sweetandsour [	+%] a кис лосладкий sweet bay [	swi:tbe] n бот. 1) лавр бла городный 2) магнолия виргинская sweetbread [swi:tbred] n зобная и поджелудочная железы телёнка, ягнёнка и т. п., употребляемые в пищу sweetbriar [swi:tbra] = sweetbrier sweetbrier [swi:tbra] n роза эглан терия sweeten [swi:tn] v 1) подслащивать 2) наполнять благоуханием 3) смяг чать 4) освежать, проветривать 5) удобрять 6) карт. увеличивать ставку ♦ to ~ the pill подсластить пилюлю sweetener [+%] n 1) подслащи вающее вещество 2) разг взятка, «благодарность» sweetening [swi:tn] 1. pres. p. от sweeten 2. n 1) подслащивание 2) то, что придаёт сладость sweetheart [swi:th:t] n 1) возлюб ленный, возлюбленная 2) дорогой, дорогая (в обращении) sweetie [swi:t] n разг. 1) конфетка 2) = sweetheart (особ. о женщине) sweeting [swi:t] n 1) сорт сладких яблок 2) уст. = sweetheart sweetish [swi:t] a сладковатый sweetly [swi:tl] adv сладко и пр. [см. sweet 1]; ~ pretty разг. очарователь ный sweetmeat [swi:tmi:t] n 1) уст. кон фета; леденец 2) pl засахаренные фрукты sweet oil [	swi:tl] n прованское, оливковое масло sweet pea [	swi:tpi:] n бот. души стый горошек sweetscented [	swi:tsentd] a души стый sweetshop [swi:tp] n кондитерская sweetstuff [swi:tstf] n сла(до)сти, конфеты sweet talk [swi:tt:k] n разг. лесть, умасливание sweettalk [swi:tt:k] v разг. льстить, подольщаться sweettempered [	swi:ttempd] a приятный, с мягким характером sweet tooth [	swi:ttu:] n любовь к сладкому; to have a ~ быть сластёной sweet william [	swi:twljm] n бот. турецкая гвоздика sweety [swi:t] n конфетка
```
MECHANICAL FLAGS: [{"word": "sweet", "path": "meanings", "kind": "primary_count", "value": [1, 2, 9, 10]}, {"word": "sweet", "path": "meanings[0]", "kind": "empty_examples", "value": "сладкий"}, {"word": "sweet", "path": "meanings[1]", "kind": "empty_examples", "value": "душистый"}, {"word": "sweet", "path": "meanings[2]", "kind": "empty_examples", "value": "мелодичный, благозвучный"}, {"word": "sweet", "path": "meanings[7]", "kind": "empty_examples", "value": "плодородный (о почве)"}, {"word": "sweet", "path": "meanings[8]", "kind": "empty_examples", "value": "леденец; конфета"}, {"word": "sweet", "path": "meanings[9]", "kind": "empty_examples", "value": "сладкое (как блюдо)"}, {"word": "sweet", "path": "meanings[10]", "kind": "empty_examples", "value": "сладость, сладкий вкус"}, {"word": "sweet", "path": "meanings[12]", "kind": "empty_examples", "value": "при мн. ч.: ароматы"}, {"word": "sweet", "path": "meanings[13]", "kind": "empty_examples", "value": "(обыкн. в обращении) дорогой, дорогая; милый, милая; любимый, любимая"}, {"word": "sweet", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "at one's own sweet will"}, {"word": "sweet", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "she's sweet"}]

## 6. thus  (freq 1008, cefr b2)
CANONICAL:
```json
{
 "word": "thus",
 "frequency_rank": 1008,
 "cefr": "b2",
 "phon_br": "/ðʌs/",
 "phon_n_am": "/ðʌs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adverb",
   "translation": "так, таким образом; поэтому (тж. thus and so)",
   "examples": [
    {
     "en": "thus and thus",
     "ru": "так-то и так-то"
    }
   ],
   "register": [
    "американский английский"
   ],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adverb",
   "translation": "до, до такой степени",
   "examples": [
    {
     "en": "thus far",
     "ru": "до сих пор"
    },
    {
     "en": "thus much",
     "ru": "столько"
    },
    {
     "en": "thus much at least is clear",
     "ru": "хоть это, по крайней мере, ясно"
    }
   ],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.825 (end p.825), prev line: 'Thursday [\x10\x14:zde\x0e] n четверг', continuation=True
```
thus [s] adv 1) так, таким образом; поэтому (амер. тж. ~ and so); ~ and ~ такто и такто 2) до, до такой степе ни; ~ far до сих пор; ~ much столько; ~ much at least is clear хоть это, по крайней мере, ясно
```
MECHANICAL FLAGS: [{"word": "thus", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "thus", "path": "meanings[0].translation", "kind": "mixed_latin_in_ru", "value": "так, таким образом; поэтому (тж. thus and so)"}]

## 7. touch  (freq 1009, cefr a2)
CANONICAL:
```json
{
 "word": "touch",
 "frequency_rank": 1009,
 "cefr": "a2",
 "phon_br": "/tʌtʃ/",
 "phon_n_am": "/tʌtʃ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "прикосновение",
   "examples": [
    {
     "en": "at a touch",
     "ru": "при малейшем прикосновении"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "осязание",
   "examples": [
    {
     "en": "soft to the touch",
     "ru": "мягкий на ощупь"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "чуточка; примесь; оттенок, налёт",
   "examples": [
    {
     "en": "a touch of salt",
     "ru": "чуточка соли"
    },
    {
     "en": "there was a touch of bitterness in what he said",
     "ru": "в его словах чувствовалась горечь"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "манера, приёмы (художника и т. п.)",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "характерная черта",
   "examples": [
    {
     "en": "the touch of a poet",
     "ru": "поэтическая струнка"
    },
    {
     "en": "personal touch",
     "ru": "характерные черты (человека)"
    }
   ],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "(часто при мн. ч.:) штрих; мазок; заканчивать",
   "examples": [
    {
     "en": "to put the finishing touches (to)",
     "ru": "делать последние штрихи, отделывать"
    }
   ],
   "register": [
    "британское"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "соприкосновение, общение",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "подход (к людям); такт",
   "examples": [
    {
     "en": "he has a marvellous touch in dealing with children",
     "ru": "он прекрасно ладит с детьми"
    }
   ],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "лёгкий приступ (болезни); небольшой ушиб и т. п.",
   "examples": [
    {
     "en": "a touch of the sun",
     "ru": "перегрев"
    }
   ],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "вымогательство; получение денег обманным путём; жертва обмана",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "noun",
   "translation": "проба, испытание",
   "examples": [
    {
     "en": "to put (or to bring) to the touch",
     "ru": "подвергнуть испытанию"
    }
   ],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "noun",
   "translation": "салки (детская игра; тж. touch and run)",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "noun",
   "translation": "туше",
   "examples": [],
   "register": [
    "музыка"
   ],
   "id": 13
  },
  {
   "partOfSpeech": "noun",
   "translation": "площадь за боковыми линиями футбольного и т. п. поля",
   "examples": [
    {
     "en": "in touch",
     "ru": "за боковой линией"
    }
   ],
   "register": [
    "спортивное"
   ],
   "id": 14
  },
  {
   "partOfSpeech": "verb",
   "translation": "(при)касаться, трогать, притрагиваться, дотрагиваться; соприкасаться",
   "examples": [
    {
     "en": "to touch one's hat to smb.",
     "ru": "приветствовать кого-либо, приподнимая шляпу"
    }
   ],
   "register": [],
   "id": 15,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "трогать, волновать, задевать за живое",
   "examples": [],
   "register": [],
   "id": 16,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "слегка касаться, задевать",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 17
  },
  {
   "partOfSpeech": "verb",
   "translation": "(обыкн. с отриц.) копаться, рыться",
   "examples": [
    {
     "en": "don't touch my things",
     "ru": "не ройся в моих вещах"
    }
   ],
   "register": [],
   "id": 18
  },
  {
   "partOfSpeech": "verb",
   "translation": "притрагиваться к еде, питью, есть, пить",
   "examples": [
    {
     "en": "he has not touched food for two days",
     "ru": "он два дня ничего не ел"
    },
    {
     "en": "I couldn't touch anything",
     "ru": "я ничего в рот взять не мог"
    }
   ],
   "register": [],
   "id": 19
  },
  {
   "partOfSpeech": "verb",
   "translation": "касаться, слегка затрагивать (тему, вопрос)",
   "examples": [],
   "register": [],
   "id": 20
  },
  {
   "partOfSpeech": "verb",
   "translation": "оказывать воздействие",
   "examples": [
    {
     "en": "nothing will touch these stains",
     "ru": "этих пятен ничем не выведешь"
    }
   ],
   "register": [],
   "id": 21
  },
  {
   "partOfSpeech": "verb",
   "translation": "касаться, иметь отношение (к чему-либо)",
   "examples": [
    {
     "en": "how does this touch me?",
     "ru": "какое это имеет отношение ко мне?"
    }
   ],
   "register": [],
   "id": 22
  },
  {
   "partOfSpeech": "verb",
   "translation": "сравниться; достичь такого же (высокого) уровня",
   "examples": [
    {
     "en": "there is nothing to touch sea air for bracing you up",
     "ru": "нет ничего полезнее морского воздуха для укрепления здоровья"
    }
   ],
   "register": [],
   "id": 23
  },
  {
   "partOfSpeech": "verb",
   "translation": "слегка портить",
   "examples": [
    {
     "en": "leaves are touched with frost",
     "ru": "листья тронуты морозом"
    },
    {
     "en": "he is slightly touched s",
     "ru": "у него не все дома"
    }
   ],
   "register": [],
   "id": 24
  },
  {
   "partOfSpeech": "verb",
   "translation": "слегка окрашивать; придавать оттенок",
   "examples": [
    {
     "en": "clouds touched with rose",
     "ru": "розоватые облака"
    }
   ],
   "register": [
    "жаргон"
   ],
   "id": 25
  },
  {
   "partOfSpeech": "verb",
   "translation": "извлекать звук (на музыкальном инструменте), дотрагиваться до струн, клавиш",
   "examples": [],
   "register": [],
   "id": 26
  },
  {
   "partOfSpeech": "verb",
   "translation": "получать, добывать (деньги, особ. в долг или мошенничеством)",
   "examples": [
    {
     "en": "he touched me for a large sum of money",
     "ru": "он занял, выклянчил у меня большую сумму (денег)"
    }
   ],
   "register": [],
   "id": 27
  },
  {
   "partOfSpeech": "verb",
   "translation": "получать (жалованье); he touches £6 a week он получает 6 фунтов в неделю",
   "examples": [],
   "register": [],
   "id": 28
  },
  {
   "partOfSpeech": "verb",
   "translation": "касаться, быть касательной",
   "examples": [
    {
     "en": "touch down",
     "ru": "приземлиться, коснуться земли"
    },
    {
     "en": "touch off",
     "ru": "быстро набросать; передать сходство; выпалить (из пушки); вызвать (спор и т. п.)"
    },
    {
     "en": "touch upon",
     "ru": "= touch on"
    }
   ],
   "register": [
    "геометрия",
    "морской термин"
   ],
   "id": 29
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "touch down",
   "partOfSpeech": "verb",
   "translation": "приземлиться, коснуться земли",
   "examples": [],
   "register": []
  },
  {
   "id": 2,
   "phrase": "touch off",
   "partOfSpeech": "verb",
   "translation": "быстро набросать; передать сходство; выпалить (из пушки); вызвать (спор и т. п.)",
   "examples": [],
   "register": []
  },
  {
   "id": 3,
   "phrase": "touch on",
   "partOfSpeech": "verb",
   "translation": "затрагивать, касаться вкратце (вопроса и т. п.); граничить с чем-либо (напр., с дерзостью)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "phrase": "touch up",
   "partOfSpeech": "verb",
   "translation": "исправлять, заканчивать, отделывать, класть последние штрихи, мазки; взволновать; возбудить; подстегнуть (лошадь); напомнить, натолкнуть",
   "examples": [],
   "register": []
  },
  {
   "phrase": "to touch shore",
   "partOfSpeech": "verb",
   "translation": "подплыть к берегу",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "phrase": "to touch the spot",
   "partOfSpeech": "verb",
   "translation": "попасть в цель",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "phrase": "he touches six feet",
   "partOfSpeech": "verb",
   "translation": "он шести футов ростом",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "phrase": "to touch wood",
   "partOfSpeech": "verb",
   "translation": "пытаться умилостивить судьбу",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "id": 9,
   "phrase": "touch at",
   "partOfSpeech": "verb",
   "translation": "заходить (в порт)",
   "register": [
    "морской термин"
   ],
   "examples": []
  },
  {
   "id": 10,
   "phrase": "touch for",
   "partOfSpeech": "verb",
   "translation": "получать, добывать (деньги, особ. в долг или мошенничеством)",
   "register": [],
   "examples": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.835 (end p.836), prev line: 'toucan [tu:k\x16n] n зоол. тукан (птица)', continuation=False
```
touch [tt] 1. n 1) прикосновение; at a ~ при малейшем прикосновении 2) осязание; soft to the ~ мягкий на ощупь 3) чуточка; примесь; оттенок, налёт; a ~ of salt чуточка соли; there was a ~ of bitterness in what he said в его словах чувствовалась горечь 4) манера, приёмы (художника и т. п.) 5) характерная черта; the ~ touch 822 tourist of a poet поэтическая струнка; per sonal ~ характерные черты (челове ка) 6) (часто pl) штрих; мазок; to put the finishing ~es (to) делать последние штрихи, отделывать; за канчивать 7) соприкосновение, об щение; in ~ with smb. в контакте с кемл.; in ~ with smth. в курсе че гол.; to get in ~ with smb. связаться с кемл.; to lose ~ with smb. потерять связь, контакт с кемл. 8) подход (к людям); такт; he has a marvellous ~ in dealing with children он прекрасно ладит с детьми 9) лёгкий приступ (болезни); небольшой ушиб и т. п.; a ~ of the sun перегрев 10) сл. вымо гательство; получение денег обман ным путём; жертва обмана 11) про ба, испытание; to put (или to bring) to the ~ подвергнуть испытанию 12) салки (детская игра; тж. ~ and run) 13) муз. туше 14) спорт. пло щадь за боковыми линиями фут больного и т. п. поля; in ~ за боко вой линией ♦ common ~ чувство локтя; in (или within) ~ а) близко, под рукой; б) доступно, достижимо; near ~ опасность, которую едва уда лось избежать 2. v 1) (при)касаться, трогать, при трагиваться, дотрагиваться; сопри касаться; to ~ one's hat to smb. при ветствовать когол., приподнимая шляпу 2) трогать, волновать, заде вать за живое 3) слегка касаться, за девать 4) (обыкн. с отриц.) копать ся, рыться; don't ~ my things не рой ся в моих вещах 5) притрагиваться к еде, питью, есть, пить; he has not ~ed food for two days он два дня ничего не ел; I couldn't ~ anything я ниче го в рот взять не мог 6) касаться, слегка затрагивать (тему, вопрос) 7) оказывать воздействие; nothing will ~ these stains этих пятен ничем не выведешь 8) касаться, иметь от ношение (к чемул.); how does this ~ me? какое это имеет отношение ко мне? 9) сравниться; достичь такого же (высокого) уровня; there is no thing to ~ sea air for bracing you up нет ничего полезнее морского воз духа для укрепления здоровья 10) (обыкн. pass.) слегка портить; leaves are ~ed with frost листья тро нуты морозом; he is slightly ~ed ≅ у него не все дома 11) слегка окра шивать; придавать оттенок; clouds ~ed with rose розоватые облака 12) извлекать звук (на музыкаль ном инструменте), дотрагиваться до струн, клавиш 13) получать, до бывать (деньги, особ. в долг или мо шенничеством; for); he ~ed me for a large sum of money он занял, вы клянчил у меня большую сумму (денег) 14) получать (жалованье); he ~es £6 a week он получает 6 фун тов в неделю 15) геом. касаться, быть касательной ¬ ~ at мор. захо дить (в порт); ~ down приземлить ся, коснуться земли; ~ off а) быстро набросать; передать сходство; б) вы палить (из пушки); в) вызвать (спор и т. п.); ~ on а) затрагивать, касать ся вкратце (вопроса и т. п.); б) гра ничить с чемл. (напр., с дерзо стью); ~ up а) исправлять, заканчи вать, отделывать, класть последние штрихи, мазки; б) взволновать; воз будить; в) подстегнуть (лошадь); г) напомнить, натолкнуть; ~ upon = ~ on ♦ to ~ shore подплыть к берегу; to ~ p
```
MECHANICAL FLAGS: [{"word": "touch", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 5, 15, 16]}, {"word": "touch", "path": "meanings[3]", "kind": "empty_examples", "value": "манера, приёмы (художника и т. п.)"}, {"word": "touch", "path": "meanings[6]", "kind": "empty_examples", "value": "соприкосновение, общение"}, {"word": "touch", "path": "meanings[9]", "kind": "empty_examples", "value": "вымогательство; получение денег обманным путём; жертва обмана"}, {"word": "touch", "path": "meanings[11]", "kind": "empty_examples", "value": "салки (детская игра; тж. touch and run)"}, {"word": "touch", "path": "meanings[12]", "kind": "empty_examples", "value": "туше"}, {"word": "touch", "path": "meanings[15]", "kind": "empty_examples", "value": "трогать, волновать, задевать за живое"}, {"word": "touch", "path": "meanings[16]", "kind": "empty_examples", "value": "слегка касаться, задевать"}, {"word": "touch", "path": "meanings[19]", "kind": "empty_examples", "value": "касаться, слегка затрагивать (тему, вопрос)"}, {"word": "touch", "path": "meanings[25]", "kind": "empty_examples", "value": "извлекать звук (на музыкальном инструменте), дотрагиваться до струн, клавиш"}, {"word": "touch", "path": "meanings[27]", "kind": "empty_examples", "value": "получать (жалованье); he touches £6 a week он получает 6 фунтов в неделю"}, {"word": "touch", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "touch down"}, {"word": "touch", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "touch off"}, {"word": "touch", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "touch on"}, {"word": "touch", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "touch up"}, {"word": "touch", "path": "phrases[4]", "kind": "phrase_empty_examples", "value": "to touch shore"}, {"word": "touch", "path": "phrases[5]", "kind": "phrase_empty_examples", "value": "to touch the spot"}, {"word": "touch", "path": "phrases[6]", "kind": "phrase_empty_examples", "value": "he touches six feet"}, {"word": "touch", "path": "phrases[7]", "kind": "phrase_empty_examples", "value": "to touch wood"}, {"word": "touch", "path": "phrases[8]", "kind": "phrase_empty_examples", "value": "touch at"}, {"word": "touch", "path": "phrases[9]", "kind": "phrase_empty_examples", "value": "touch for"}, {"word": "touch", "path": "meanings[11].translation", "kind": "mixed_latin_in_ru", "value": "салки (детская игра; тж. touch and run)"}, {"word": "touch", "path": "meanings[27].translation", "kind": "mixed_latin_in_ru", "value": "получать (жалованье); he touches £6 a week он получает 6 фунтов в неделю"}, {"word": "touch", "path": "meanings[28].examples[2].ru", "kind": "latin_only_ru", "value": "= touch on"}]

## 8. yesterday  (freq 1010, cefr a1)
CANONICAL:
```json
{
 "word": "yesterday",
 "frequency_rank": 1010,
 "cefr": "a1",
 "phon_br": "/ˈjestədeɪ/",
 "phon_n_am": "/ˈjestərdeɪ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adverb",
   "translation": "вчера",
   "examples": [
    {
     "en": "yesterday morning",
     "ru": "вчера утром"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "совсем недавно",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "вчерашний день",
   "examples": [
    {
     "en": "yesterday's incident",
     "ru": "вчерашний случай"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.921 (end p.921), prev line: 'подпевала', continuation=True
```
yesterday [jestd] 1. adv 1) вчера; ~ morning вчера утром 2) совсем не давно 2. n вчерашний день; ~'s incident вчерашний случай
```
MECHANICAL FLAGS: [{"word": "yesterday", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "yesterday", "path": "meanings[1]", "kind": "empty_examples", "value": "совсем недавно"}]

## 9. closed  (freq 1011, cefr a2)
CANONICAL:
```json
{
 "word": "closed",
 "frequency_rank": 1011,
 "cefr": "a2",
 "phon_br": "/kləʊzd/",
 "phon_n_am": "/kləʊzd/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "запертый, закрытый",
   "examples": [
    {
     "en": "closed sea",
     "ru": "внутреннее море (все берега которого принадлежат одному государству)"
    },
    {
     "en": "closed work",
     "ru": "подземные работы"
    },
    {
     "en": "closed shop",
     "ru": "предприятие, принимающее на работу только членов профсоюза (на основании договора с профсоюзом)"
    },
    {
     "en": "closed economy",
     "ru": "автаркическая экономия, автаркия"
    },
    {
     "en": "closed season",
     "ru": "время, когда запрещена охота"
    }
   ],
   "register": [
    "американский английский",
    "горное дело"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "законченный",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "фон. закрытый",
   "examples": [
    {
     "en": "closed syllable",
     "ru": "закрытый слог"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "под током",
   "examples": [],
   "register": [
    "электротехника"
   ],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.151 (end p.151), prev line: 'ная площадка', continuation=True
```
closed [kl	zd] 1. p. p. от close II, 2 2. a 1) запертый, закрытый; ~ sea внутреннее море (все берега которо го принадлежат одному государст ву); ~ work горн. подземные работы; ~ shop амер. предприятие, прини мающее на работу только членов профсоюза (на основании договора с профсоюзом); ~ economy автаркиче ская экономия, автаркия; ~ season время, когда запрещена охота 2) за конченный 3) фон. закрытый; ~ syl lable закрытый слог 4) эл. под током ♦ ~ mind ограниченность мышле ния closed circuit [	] n 1) эл. замкнутая цепь 2) кабельное теле видение closedown [kl	zda	n] n остановка работы в связи с закрытием пред приятия
```
MECHANICAL FLAGS: [{"word": "closed", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "closed", "path": "meanings[1]", "kind": "empty_examples", "value": "законченный"}, {"word": "closed", "path": "meanings[3]", "kind": "empty_examples", "value": "под током"}]

## 10. damage  (freq 1012, cefr b1)
CANONICAL:
```json
{
 "word": "damage",
 "frequency_rank": 1012,
 "cefr": "b1",
 "phon_br": "/ˈdæmɪdʒ/",
 "phon_n_am": "/ˈdæmɪdʒ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "вред; повреждение; убыток; ущерб",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: убытки; компенсация за убытки",
   "examples": [
    {
     "en": "to bring an action of damages against smb.",
     "ru": "предъявить кому-либо за убытки"
    }
   ],
   "register": [
    "искусство",
    "юридическое",
    "британское"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "(при мн. ч.:) стоимость",
   "examples": [
    {
     "en": "I will stand the damages",
     "ru": "я заплачу"
    },
    {
     "en": "what's the damage?",
     "ru": "сколько это стоит?"
    }
   ],
   "register": [
    "разговорное",
    "британское"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "verb",
   "translation": "повреждать, портить; наносить ущерб, убыток",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "позорить, дискредитировать",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "ушибить, повредить (о частях тела)",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 6
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.203 (end p.203), prev line: 'dam II [dæm] n матка (о животном)', continuation=False
```
damage [dæmd] 1. n 1) вред; повре ждение; убыток; ущерб 2) pl юр. убытки; компенсация за убытки; to bring an action of ~s against smb. предъявить комул. иск за убытки 3) (тж. pl) разг. стоимость; what's the ~? сколько это стоит?; I will stand the ~s я заплачу 2. v 1) повреждать, портить; нано сить ущерб, убыток 2) позорить, дискредитировать 3) разг. ушибить, повредить (о частях тела) damageable [dæmdbl] a легко по вреждаемый или портящийся damage control [dæmdkntrl] n ремонтновосстановительные ра боты
```
MECHANICAL FLAGS: [{"word": "damage", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4, 5]}, {"word": "damage", "path": "meanings[0]", "kind": "empty_examples", "value": "вред; повреждение; убыток; ущерб"}, {"word": "damage", "path": "meanings[3]", "kind": "empty_examples", "value": "повреждать, портить; наносить ущерб, убыток"}, {"word": "damage", "path": "meanings[4]", "kind": "empty_examples", "value": "позорить, дискредитировать"}, {"word": "damage", "path": "meanings[5]", "kind": "empty_examples", "value": "ушибить, повредить (о частях тела)"}]

## 11. directly  (freq 1013, cefr b1)
CANONICAL:
```json
{
 "word": "directly",
 "frequency_rank": 1013,
 "cefr": "b1",
 "phon_br": "/dəˈrektli/",
 "phon_n_am": "/dəˈrektli/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adverb",
   "translation": "немедленно; тотчас; вскоре",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "непосредственно",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "точно, полностью",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "прямо",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "conjunction",
   "translation": "как только",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 5,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.231 (end p.231), prev line: 'ющий 2) директивный', continuation=True
```
directly [d"rektl] 1. adv 1) немедлен но; тотчас; вскоре 2) непосредствен но 3) точно, полностью 4) прямо 2. cj разг. как только; to get up ~ the bell rings вставать по звонку direct mail ["!] n продажа товаров по почте direct marketing ["!!] = direct mail direct object ["! !] n грам. прямое дополнение
```
MECHANICAL FLAGS: [{"word": "directly", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "directly", "path": "meanings[0]", "kind": "empty_examples", "value": "немедленно; тотчас; вскоре"}, {"word": "directly", "path": "meanings[1]", "kind": "empty_examples", "value": "непосредственно"}, {"word": "directly", "path": "meanings[2]", "kind": "empty_examples", "value": "точно, полностью"}, {"word": "directly", "path": "meanings[3]", "kind": "empty_examples", "value": "прямо"}, {"word": "directly", "path": "meanings[4]", "kind": "empty_examples", "value": "как только"}]

## 12. disease  (freq 1014, cefr a2)
CANONICAL:
```json
{
 "word": "disease",
 "frequency_rank": 1014,
 "cefr": "a2",
 "phon_br": "/dɪˈziːz/",
 "phon_n_am": "/dɪˈziːz/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "болезнь",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.235 (end p.235), prev line: 'ный, пренебрежительный', continuation=True
```
disease [dzi:z] n болезнь diseased [dzi:zd] a 1) больной, забо левший 2) нарушенный, расстроен ный
```
SOURCE ARTICLE 2: Muller 2021 PDF p.322 (end p.322), prev line: 'mouth', continuation=True
```
disease [ftn ma dzi:z] n вет. ящур
```
MECHANICAL FLAGS: [{"word": "disease", "path": "meanings[0]", "kind": "empty_examples", "value": "болезнь"}]

## 13. doctor  (freq 1015, cefr a1)
CANONICAL:
```json
{
 "word": "doctor",
 "frequency_rank": 1015,
 "cefr": "a1",
 "phon_br": "/ˈdɒktə(r)/",
 "phon_n_am": "/ˈdɑːktər/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "врач, доктор",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "дантист; ветеринарный врач",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "доктор (учёная степень)",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "мастер по ремонту",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "вспомогательный механизм",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "судовой повар",
   "examples": [],
   "register": [
    "морской термин",
    "жаргон"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "искусственная муха (употр. для ужения)",
   "examples": [],
   "register": [
    "искусство"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "заниматься врачебной практикой; лечить",
   "examples": [
    {
     "en": "to doctor oneself",
     "ru": "лечиться"
    }
   ],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "ремонтировать, чинить на скорую руку",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "подделывать (документы)",
   "examples": [],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "фальсифицировать (пищу, вино)",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "присуждать степень доктора",
   "examples": [],
   "register": [],
   "id": 12
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.244 (end p.244), prev line: 'судостроительная верфь', continuation=True
```
doctor [d kt] 1. n 1) врач, доктор 2) амер. дантист; ветеринарный врач 3) доктор (учёная степень) 4) разг. мастер по ремонту 5) вспо могательный механизм 6) мор. жарг. судовой повар 7) искусствен ная муха (употр. для ужения) 2. v разг. 1) заниматься врачебной практикой; лечить; to ~ oneself ле читься 2) ремонтировать, чинить на скорую руку 3) подделывать (доку менты) 4) фальсифицировать (пи щу, вино) 5) присуждать степень доктора doctoral [d ktrl] a докторский (о степени) doctorate [d ktrt] n докторская степень doctoring [ !] n подделка
```
MECHANICAL FLAGS: [{"word": "doctor", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "doctor", "path": "meanings[0]", "kind": "empty_examples", "value": "врач, доктор"}, {"word": "doctor", "path": "meanings[1]", "kind": "empty_examples", "value": "дантист; ветеринарный врач"}, {"word": "doctor", "path": "meanings[2]", "kind": "empty_examples", "value": "доктор (учёная степень)"}, {"word": "doctor", "path": "meanings[3]", "kind": "empty_examples", "value": "мастер по ремонту"}, {"word": "doctor", "path": "meanings[4]", "kind": "empty_examples", "value": "вспомогательный механизм"}, {"word": "doctor", "path": "meanings[5]", "kind": "empty_examples", "value": "судовой повар"}, {"word": "doctor", "path": "meanings[6]", "kind": "empty_examples", "value": "искусственная муха (употр. для ужения)"}, {"word": "doctor", "path": "meanings[8]", "kind": "empty_examples", "value": "ремонтировать, чинить на скорую руку"}, {"word": "doctor", "path": "meanings[9]", "kind": "empty_examples", "value": "подделывать (документы)"}, {"word": "doctor", "path": "meanings[10]", "kind": "empty_examples", "value": "фальсифицировать (пищу, вино)"}, {"word": "doctor", "path": "meanings[11]", "kind": "empty_examples", "value": "присуждать степень доктора"}]

## 14. driving  (freq 1018, cefr a2)
CANONICAL:
```json
{
 "word": "driving",
 "frequency_rank": 1018,
 "cefr": "a2",
 "phon_br": "/ˈdraɪvɪŋ/",
 "phon_n_am": "/ˈdraɪvɪŋ/",
 "lists": {
  "oxford5000": true,
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "катание; езда",
   "examples": [],
   "register": [],
   "id": 1
  },
  {
   "partOfSpeech": "noun",
   "translation": "вождение автомобиля",
   "examples": [],
   "register": [],
   "id": 2
  },
  {
   "partOfSpeech": "noun",
   "translation": "передача, привод",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "проходка штрека",
   "examples": [],
   "register": [
    "горное дело"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "дрейф",
   "examples": [],
   "register": [
    "морской термин"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "adjective",
   "translation": "сильный, имеющий большую силу",
   "examples": [
    {
     "en": "driving storm",
     "ru": "сильная буря"
    },
    {
     "en": "driving rain",
     "ru": "проливной дождь"
    }
   ],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "движущий, приводящий в движение",
   "examples": [],
   "register": [],
   "id": 7,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "приводной",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 8
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.255 (end p.255), prev line: 'к дому)', continuation=False
```
driving [drav] 1. pres. p. от drive 2 2. n 1) катание; езда 2) вождение ав томобиля 3) тех. передача, привод 4) горн. проходка штрека 5) мор. дрейф 3. a 1) сильный, имеющий большую силу; ~ storm сильная буря; ~ rain проливной дождь 2) движущий, приводящий в движение 3) тех. приводной drivingaxle [dravæksl] n ведущая ось driving belt [dravbelt] n приводной ремень driving force [dravf:s] n движу щая сила driving licence [dravlasns] n во дительские права driving school ["(!%] n авто школа driving wheel [dravwi:l] n ведущее колесо
```
MECHANICAL FLAGS: [{"word": "driving", "path": "meanings", "kind": "primary_count", "value": [6, 7]}, {"word": "driving", "path": "meanings", "kind": "primary_not_first", "value": [6, 7]}, {"word": "driving", "path": "meanings[0]", "kind": "empty_examples", "value": "катание; езда"}, {"word": "driving", "path": "meanings[1]", "kind": "empty_examples", "value": "вождение автомобиля"}, {"word": "driving", "path": "meanings[2]", "kind": "empty_examples", "value": "передача, привод"}, {"word": "driving", "path": "meanings[3]", "kind": "empty_examples", "value": "проходка штрека"}, {"word": "driving", "path": "meanings[4]", "kind": "empty_examples", "value": "дрейф"}, {"word": "driving", "path": "meanings[6]", "kind": "empty_examples", "value": "движущий, приводящий в движение"}, {"word": "driving", "path": "meanings[7]", "kind": "empty_examples", "value": "приводной"}]

## 15. gay  (freq 1020, cefr b2)
CANONICAL:
```json
{
 "word": "gay",
 "frequency_rank": 1020,
 "cefr": "b2",
 "phon_br": "/ɡeɪ/",
 "phon_n_am": "/ɡeɪ/",
 "lists": {
  "oxford5000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "весёлый; радостный",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "яркий, пёстрый; нарядный; блестящий",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "гомосексуальный",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "беспутный",
   "examples": [
    {
     "en": "to lead a gay life",
     "ru": "вести беспутную жизнь"
    }
   ],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "гей, гомосексуалист",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.341 (end p.341), prev line: 'ся, смотреть, раскрыв рот (at)', continuation=False
```
gay [e] 1. a 1) весёлый; радостный 2) яркий, пёстрый; нарядный; бле стящий 3) разг. гомосексуальный 4) беспутный; to lead a ~ life вести беспутную жизнь 2. n гей, гомосексуалист
```
MECHANICAL FLAGS: [{"word": "gay", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "gay", "path": "meanings[0]", "kind": "empty_examples", "value": "весёлый; радостный"}, {"word": "gay", "path": "meanings[1]", "kind": "empty_examples", "value": "яркий, пёстрый; нарядный; блестящий"}, {"word": "gay", "path": "meanings[2]", "kind": "empty_examples", "value": "гомосексуальный"}, {"word": "gay", "path": "meanings[4]", "kind": "empty_examples", "value": "гей, гомосексуалист"}]

## 16. glad  (freq 1021, cefr b1)
CANONICAL:
```json
{
 "word": "glad",
 "frequency_rank": 1021,
 "cefr": "b1",
 "phon_br": "/ɡlæd/",
 "phon_n_am": "/ɡlæd/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adjective",
   "translation": "predic. довольный",
   "examples": [
    {
     "en": "I'm glad to see you",
     "ru": "рад вас видеть"
    },
    {
     "en": "glad to hear it",
     "ru": "рад это слышать"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adjective",
   "translation": "радостный, весёлый",
   "examples": [
    {
     "en": "glad cry",
     "ru": "радостный крик"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "adjective",
   "translation": "приятный, утешительный",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "adjective",
   "translation": "яркий, прекрасный",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.347 (end p.347), prev line: 'редний скат бруствера', continuation=True
```
glad [læd] a 1) predic. довольный; I'm ~ to see you рад вас видеть; ~ to hear it рад это слышать 2) радостный, весёлый; ~ cry радостный крик 3) приятный, утешительный 4) яр кий, прекрасный ♦ to give the ~ eye to smb. разг. смотреть с любовью на когол. gladden [lædn] v радовать; веселить glade [led] n 1) прогалина; просека; поляна 2) амер. полынья 3) амер. болотистый участок, поросший вы сокой травой gladiator [lædet] n гладиатор gladiatorial [lædt	:rl] a гла диаторский gladioli [lædla] pl от gladiolus gladiolus [lædls] n (pl es [%], li) бот. гладиолус, шпажник gladly [lædl] adv радостно; охотно, с удовольствием glad rags [lædræz] n разг. празд ничное, выходное платье; вечернее платье gladsome [lædsm] a поэт. радост ный, весёлый; with ~ looks с при ветливым лицом Gladstone [lædstn] n кожаный сак вояж (тж. ~ bag)
```
MECHANICAL FLAGS: [{"word": "glad", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "glad", "path": "meanings[2]", "kind": "empty_examples", "value": "приятный, утешительный"}, {"word": "glad", "path": "meanings[3]", "kind": "empty_examples", "value": "яркий, прекрасный"}, {"word": "glad", "path": "meanings[0].translation", "kind": "mixed_latin_in_ru", "value": "predic. довольный"}]

## 17. grow  (freq 1022, cefr a1)
CANONICAL:
```json
{
 "word": "grow",
 "frequency_rank": 1022,
 "cefr": "a1",
 "phon_br": "/ɡrəʊ/",
 "phon_n_am": "/ɡrəʊ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "verb",
   "translation": "вырастать; расти, увеличиваться; усиливаться (о боли и т. п.)",
   "examples": [
    {
     "en": "to grow in experience",
     "ru": "обогащаться опытом"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "verb",
   "translation": "расти, произрастать",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "verb",
   "translation": "как глаголсвязка в составном именном сказуемом делаться, становиться",
   "examples": [
    {
     "en": "to grow pale",
     "ru": "бледнеть"
    },
    {
     "en": "it is growing dark",
     "ru": "смеркается"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "verb",
   "translation": "выращивать, разводить, культивировать",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "verb",
   "translation": "укорачиваться; отращивать (бороду, волосы и т. п.)",
   "examples": [],
   "register": [],
   "primary": true
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "grow into",
   "partOfSpeech": "verb",
   "translation": "врастать; she'll soon grow into this dress скоро это платье ей будет впору; превращаться",
   "examples": [],
   "register": []
  },
  {
   "id": 2,
   "phrase": "grow on",
   "partOfSpeech": "verb",
   "translation": "нравиться всё больше",
   "examples": [],
   "register": []
  },
  {
   "id": 3,
   "phrase": "grow out",
   "partOfSpeech": "verb",
   "translation": "прорастать; вырастать из, перерастать (рамки, размеры, границы)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "phrase": "grow over",
   "partOfSpeech": "verb",
   "translation": "зарастать",
   "examples": [],
   "register": []
  },
  {
   "id": 5,
   "phrase": "grow together",
   "partOfSpeech": "verb",
   "translation": "срастаться",
   "examples": [],
   "register": []
  },
  {
   "id": 6,
   "phrase": "grow up",
   "partOfSpeech": "verb",
   "translation": "созревать; становиться взрослым; создаваться, возникать (об обычаях)",
   "examples": [],
   "register": []
  },
  {
   "id": 7,
   "phrase": "he grew away from his family",
   "partOfSpeech": "noun",
   "translation": "он стал чужим в своей собственной семье",
   "examples": [],
   "register": []
  },
  {
   "id": 8,
   "phrase": "grow down",
   "partOfSpeech": "phrasal verb",
   "translation": "уменьшаться",
   "examples": [],
   "register": []
  }
 ],
 "forms": {
  "past_simple": "grew",
  "past_participle": "grown"
 }
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.361 (end p.361), prev line: 'поклонник', continuation=True
```
grow [r] v (grew; grown) 1) вырас тать; расти, увеличиваться; усили ваться (о боли и т. п.); to ~ in ex perience обогащаться опытом 2) рас ти, произрастать 3) как глаголсвяз ка в составном именном сказуемом делаться, становиться; to ~ pale бледнеть; it is ~ing dark смеркается 4) выращивать, разводить, культи вировать 5) отращивать (бороду, во лосы и т. п.) ¬ ~ down, ~ down wards уменьшаться; укорачиваться; ~ into а) врастать; б): she'll soon ~ into this dress скоро это платье ей будет впору; в) превращаться; ~ on а) нравиться всё больше; this place ~s on me это место мне всё больше нравится; б) овладевать; a habit that ~s on me привычка, от которой мне всё трудней избавиться; ~ out а) прорастать; б) вырастать из, пере растать (рамки, размеры, границы; of); she grew out of her clothes одеж да стала ей мала; в): to ~ out of a bad habit отвыкнуть от дурной привыч ки; to ~ out of use выйти из употреб ления; ~ over зарастать; ~ together срастаться; ~ up а) созревать; стано виться взрослым; б) создаваться, возникать (об обычаях); ~ upon = ~ on ♦ he grew away from his family он стал чужим в своей собственной семье grower [r] n 1) садовод, рас тениевод, плодовод 2): fast (или rapid) ~ быстрорастущее растение growing [r] 1. pres. р. от grow 2. n 1) выращивание; ~ of grapes ви ноградарство 2) рост 3. a 1) растущий, усиливающийся; возрастающий 2) способствующий росту; ~ weather погода, способству ющая росту растений growing pains [rpenz] n pl 1) боль в ногах у растущих детей, причина которой необъяснима 2) бо лезнь роста growl [ral] 1. n 1) рычание 2) вор чанье 3) грохот; раскат (грома) 2. v 1) рычать 2) ворчать, жаловать ся (тж. ~ out) 3) греметь (о громе) growler [ral] n 1) ворчун, брюзга 2) гроулер, небольшой айсберг
```
MECHANICAL FLAGS: [{"word": "grow", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "grow", "path": "meanings[1]", "kind": "empty_examples", "value": "расти, произрастать"}, {"word": "grow", "path": "meanings[3]", "kind": "empty_examples", "value": "выращивать, разводить, культивировать"}, {"word": "grow", "path": "meanings[4]", "kind": "empty_examples", "value": "укорачиваться; отращивать (бороду, волосы и т. п.)"}, {"word": "grow", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "grow into"}, {"word": "grow", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "grow on"}, {"word": "grow", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "grow out"}, {"word": "grow", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "grow over"}, {"word": "grow", "path": "phrases[4]", "kind": "phrase_empty_examples", "value": "grow together"}, {"word": "grow", "path": "phrases[5]", "kind": "phrase_empty_examples", "value": "grow up"}, {"word": "grow", "path": "phrases[6]", "kind": "phrase_empty_examples", "value": "he grew away from his family"}, {"word": "grow", "path": "phrases[7].partOfSpeech", "kind": "unknown_pos", "value": "phrasal verb"}, {"word": "grow", "path": "phrases[7]", "kind": "phrase_empty_examples", "value": "grow down"}, {"word": "grow", "path": "phrases[0].translation", "kind": "mixed_latin_in_ru", "value": "врастать; she'll soon grow into this dress скоро это платье ей будет впору; превращаться"}]

## 18. machine  (freq 1023, cefr a1)
CANONICAL:
```json
{
 "word": "machine",
 "frequency_rank": 1023,
 "cefr": "a1",
 "phon_br": "/məˈʃiːn/",
 "phon_n_am": "/məˈʃiːn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "машина; станок",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "велосипед; автомобиль; самолёт",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "швейная машин(к)а",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "механизм",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "аппарат (организационный и т. п.)",
   "examples": [
    {
     "en": "state machine",
     "ru": "государственный аппарат"
    },
    {
     "en": "party machine",
     "ru": "партийная машина"
    }
   ],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "организация или партия, контролирующая политическую жизнь страны",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "человек, работающий как машина или действующий машинально",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: машинный",
   "examples": [
    {
     "en": "machine age",
     "ru": "век машин"
    },
    {
     "en": "machine works",
     "ru": "машиностроительный завод"
    },
    {
     "en": "machine translation",
     "ru": "машинный перевод"
    }
   ],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "шить (на машине)",
   "examples": [],
   "register": [],
   "id": 9,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "печатать",
   "examples": [],
   "register": [],
   "id": 10,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "подвергать механической обработке; обрабатывать на станке",
   "examples": [],
   "register": [],
   "id": 11,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.485 (end p.485), prev line: 'ция, интрига, козни', continuation=True
```
machine [m i:n] 1. n 1) машина; ста нок 2) велосипед; автомобиль; само лёт 3) швейная машин(к)а 4) меха низм 5) аппарат (организационный и т. п.); state ~ государственный ап парат; party ~ партийная машина 6) организация или партия, контро лирующая политическую жизнь страны 7) человек, работающий как машина или действующий маши нально 8) attr. машинный; ~ age век машин; ~ works машиностроитель ный завод; ~ translation машинный перевод 2. v 1) шить (на машине) 2) печа тать 3) подвергать механической об работке; обрабатывать на станке machine code [m i:nkd] = ma chine language machinegun [m i:n n] 1. n пуле мёт 2. v обстреливать пулемётным ог нём machinegunner [m i:n n] n пуле мётчик machine language [m i:nlæwd] n машинный язык, язык програм мирования machinemade [m i:nmed] a сде ланный машинным или механиче ским способом machineminder [m i:nmand] n рабочий у станка machinereadable [ ] a в пригодной для ввода в компьютер форме machinery [m i:nr] n 1) машинное оборудование; машины 2) механизм 3) детали машин 4) структура (дра мы, поэмы) 5) аппарат (государст венный и т. п.) machine shop [m i:n p] n механиче ская мастерская; механический цех machine tool [m i:ntu:l] n 1) станок 2) attr.: ~ plant станкостроительный завод
```
MECHANICAL FLAGS: [{"word": "machine", "path": "meanings", "kind": "primary_count", "value": [1, 2, 9, 10, 11]}, {"word": "machine", "path": "meanings[0]", "kind": "empty_examples", "value": "машина; станок"}, {"word": "machine", "path": "meanings[1]", "kind": "empty_examples", "value": "велосипед; автомобиль; самолёт"}, {"word": "machine", "path": "meanings[2]", "kind": "empty_examples", "value": "швейная машин(к)а"}, {"word": "machine", "path": "meanings[3]", "kind": "empty_examples", "value": "механизм"}, {"word": "machine", "path": "meanings[5]", "kind": "empty_examples", "value": "организация или партия, контролирующая политическую жизнь страны"}, {"word": "machine", "path": "meanings[6]", "kind": "empty_examples", "value": "человек, работающий как машина или действующий машинально"}, {"word": "machine", "path": "meanings[8]", "kind": "empty_examples", "value": "шить (на машине)"}, {"word": "machine", "path": "meanings[9]", "kind": "empty_examples", "value": "печатать"}, {"word": "machine", "path": "meanings[10]", "kind": "empty_examples", "value": "подвергать механической обработке; обрабатывать на станке"}]

## 19. notice  (freq 1024, cefr a2)
CANONICAL:
```json
{
 "word": "notice",
 "frequency_rank": 1024,
 "cefr": "a2",
 "phon_br": "/ˈnəʊtɪs/",
 "phon_n_am": "/ˈnəʊtɪs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "внимание; извещение, уведомление",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "извещение, уведомление; предупреждение",
   "examples": [
    {
     "en": "to give smb. a month's (a week's) notice",
     "ru": "предупредить кого-либо (часто об увольнении) за месяц (за неделю)"
    },
    {
     "en": "at a moment's notice",
     "ru": "немедленно"
    },
    {
     "en": "until further notice",
     "ru": "до особого распоряжения"
    },
    {
     "en": "at (or on) short notice",
     "ru": "тотчас же"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "обозрение, рецензия",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "заметка, объявление; афиша; краткий некролог",
   "examples": [
    {
     "en": "obituary notice",
     "ru": "объявление о смерти"
    }
   ],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "verb",
   "translation": "замечать, обращать внимание",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "отмечать, упоминать",
   "examples": [
    {
     "en": "he was noticed in the report",
     "ru": "о нём упомянули в докладе"
    }
   ],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "предупреждать; уведомлять",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "давать обзор, рецензировать",
   "examples": [],
   "register": [],
   "id": 8
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "to give notice",
   "partOfSpeech": "verb",
   "translation": "извещать, уведомлять; предупреждать о предстоящем увольнении",
   "register": [
    "идиома"
   ],
   "examples": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.543 (end p.543), prev line: 'тяки 3) ничтожество', continuation=True
```
notice [nts] 1. n 1) внимание; to bring (или to call) to smb.'s ~ а) при влекать чьёл. внимание к; б) дово дить до сведения когол.; to come to smb.'s ~ стать известным комул.; to come into ~ привлечь внимание; to take ~ а) наблюдать, примечать; б) реагировать на окружающий мир (о ребёнке); to take no ~ of smb., smth. не замечать когол., чегол., не обращать внимания на когол., чтол.; to your ~ на ваше усмотрение 2) извещение, уведомление; преду преждение; to give ~ а) изве щать, уведомлять; б) предупреждать о предстоящем увольнении; to give smb. a month's (a week's) ~ предупре дить когол. (часто об увольнении) за месяц (за неделю); ~ to quit а) пре дупреждение о необходимости осво бодить квартиру; б) предупреждение об увольнении; at (или on) short ~ тотчас же; at a moment's ~ немедлен но; until further ~ до особого распоря жения; впредь до нового уведом ления 3) обозрение, рецензия 4) заметка, объявление; афиша; obituary ~ объявление о смерти; краткий некролог 2. v 1) замечать, обращать внимание 2) отмечать, упоминать; he was ~d in the report о нём упомянули в док ладе 3) предупреждать; уведомлять 4) давать обзор, рецензировать noticeable [ntsbl] a 1) заметный, приметный 2) достойный внимания noticeably [ntsbl] adv заметно, значительно noticeboard [ntsb:d] n доска для объявлений
```
MECHANICAL FLAGS: [{"word": "notice", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 5, 6]}, {"word": "notice", "path": "meanings[0]", "kind": "empty_examples", "value": "внимание; извещение, уведомление"}, {"word": "notice", "path": "meanings[2]", "kind": "empty_examples", "value": "обозрение, рецензия"}, {"word": "notice", "path": "meanings[4]", "kind": "empty_examples", "value": "замечать, обращать внимание"}, {"word": "notice", "path": "meanings[6]", "kind": "empty_examples", "value": "предупреждать; уведомлять"}, {"word": "notice", "path": "meanings[7]", "kind": "empty_examples", "value": "давать обзор, рецензировать"}, {"word": "notice", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "to give notice"}]

## 20. overall  (freq 1025, cefr b2)
CANONICAL:
```json
{
 "word": "overall",
 "frequency_rank": 1025,
 "cefr": "b2",
 "phon_br": "/ˌəʊvərˈɔːl/",
 "phon_n_am": "/ˌəʊvərˈɔːl/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "рабочий халат; спецодежда",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "широкие рабочие брюки; комбинезон",
   "examples": [],
   "register": [
    "строительное"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "adjective",
   "translation": "полный, общий, предельный",
   "examples": [
    {
     "en": "overall dimensions",
     "ru": "габаритные размеры"
    },
    {
     "en": "overall housing",
     "ru": "тепляк",
     "register": [
      "строительное"
     ]
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "adjective",
   "translation": "всеобщий; всеобъемлющий; всеохватывающий",
   "examples": [
    {
     "en": "overall planning",
     "ru": "генеральное планирование"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "adverb",
   "translation": "повсюду; повсеместно",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 6,
   "partOfSpeech": "adverb",
   "translation": "полностью, в общем и целом",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.567 (end p.567), prev line: 'ружены излишки', continuation=True
```
overall 1. n [vr	:l] рабочий халат; спецодежда; pl широкие рабочие брюки; комбинезон 2. a [v	:l] 1) полный, общий, предельный; ~ dimensions габарит ные размеры; ~ housing стр. тепляк 2) всеобщий; всеобъемлющий; все охватывающий; ~ planning генераль ное планирование 3. adv [v	:l] 1) повсюду; повсеме стно 2) полностью, в общем и целом
```
MECHANICAL FLAGS: [{"word": "overall", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5, 6]}, {"word": "overall", "path": "meanings[0]", "kind": "empty_examples", "value": "рабочий халат; спецодежда"}, {"word": "overall", "path": "meanings[1]", "kind": "empty_examples", "value": "широкие рабочие брюки; комбинезон"}, {"word": "overall", "path": "meanings[4]", "kind": "empty_examples", "value": "повсюду; повсеместно"}, {"word": "overall", "path": "meanings[5]", "kind": "empty_examples", "value": "полностью, в общем и целом"}]
