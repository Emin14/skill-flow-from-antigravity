import rawOxford5000 from '@/data/oxford_5000.json';
import rawOxfordWordIds from '@/data/oxford_word_ids.json';
import {
  OxfordWord,
  CEFRLevel,
  TranslationMeaning,
  SentenceExample,
  WordForms,
} from '../model/types';

interface RawMeaning {
  id?: number;
  partOfSpeech?: string;
  translation?: string;
  primary?: boolean;
  register?: string[];
  synonyms?: string[];
  examples?: Array<{ en?: string; ru?: string; register?: string }>;
  phrases?: RawPhrase[];
}

interface RawPhrase {
  id?: number;
  phrase?: string;
  partOfSpeech?: string;
  translation?: string;
  register?: string[];
  examples?: Array<{ en?: string; ru?: string; register?: string }>;
}

interface RawForm {
  word?: string;
  types?: string[];
}

interface RawEntry {
  word: string;
  frequency_rank?: number;
  cefr?: string;
  phon_br?: string;
  phon_n_am?: string;
  forms?: RawForm[] | null;
  lists?: {
    oxford3000?: boolean;
    oxford5000?: boolean;
  };
  topics?: string[];
  memory_hint?: string;
  meanings?: RawMeaning[];
  phrases?: RawPhrase[];
}

let cachedDictionary: OxfordWord[] | null = null;
let cachedMap: Map<string, OxfordWord> | null = null;

function buildOxford5000(): OxfordWord[] {
  if (cachedDictionary) {
    return cachedDictionary;
  }

  const rawEntries = Object.values(rawOxford5000) as unknown as RawEntry[];

  const stableIdByKey = new Map(
    rawOxfordWordIds.entries.map((item) => [
      `${item.word}|${item.frequencyRank ?? ''}|${item.cefr}|${item.ordinal}`,
      item.stableId,
    ])
  );
  const duplicateOrdinals = new Map<string, number>();

  cachedDictionary = rawEntries.map((entry, idx) => {
    const stableKeyBase = `${entry.word}|${entry.frequency_rank ?? ''}|${(entry.cefr || '').toLowerCase()}`;
    const ordinal = duplicateOrdinals.get(stableKeyBase) || 0;
    duplicateOrdinals.set(stableKeyBase, ordinal + 1);
    const stableKey = `${stableKeyBase}|${ordinal}`;
    const stableId =
      stableIdByKey.get(stableKey) ||
      `oxford:${encodeURIComponent(entry.word)}:${entry.frequency_rank ?? ''}:${(entry.cefr || '').toLowerCase()}:${ordinal}`;

    const posMap = new Map<string, string[]>();
    const examples: SentenceExample[] = [];

    for (const m of entry.meanings || []) {
      const pos = m.partOfSpeech || 'other';
      if (!posMap.has(pos)) {
        posMap.set(pos, []);
      }
      if (m.translation) {
        posMap.get(pos)!.push(m.translation);
      }
      if (Array.isArray(m.examples)) {
        for (const ex of m.examples) {
          if (ex && ex.en) {
            examples.push({
              en: ex.en,
              ru: ex.ru || '',
            });
          }
        }
      }
    }

    const translations: TranslationMeaning[] = Array.from(posMap.entries()).map(
      ([partOfSpeech, meanings]) => ({
        partOfSpeech,
        meanings,
      })
    );

    const wordForms: WordForms = {};
    if (Array.isArray(entry.forms)) {
      for (const form of entry.forms) {
        if (!form.word) continue;
        const types = form.types || [];
        if (types.includes('past') || types.includes('past_simple')) {
          if (!wordForms.verbForms) wordForms.verbForms = {};
          wordForms.verbForms.past = form.word;
        }
        if (types.includes('past_participle')) {
          if (!wordForms.verbForms) wordForms.verbForms = {};
          wordForms.verbForms.pastParticiple = form.word;
        }
        if (types.includes('plural')) {
          if (!wordForms.nounForms) wordForms.nounForms = {};
          wordForms.nounForms.plural = form.word;
        }
        if (types.includes('comparative')) {
          if (!wordForms.adjectiveForms) wordForms.adjectiveForms = {};
          wordForms.adjectiveForms.comparative = form.word;
        }
        if (types.includes('superlative')) {
          if (!wordForms.adjectiveForms) wordForms.adjectiveForms = {};
          wordForms.adjectiveForms.superlative = form.word;
        }
      }
    } else if (entry.forms && typeof entry.forms === 'object') {
      const f = entry.forms as any;
      if (f.past_simple || f.past || f.past_participle) {
        wordForms.verbForms = {
          past: f.past_simple || f.past,
          pastParticiple: f.past_participle,
        };
      }
      if (f.plural) {
        wordForms.nounForms = {
          plural: f.plural,
        };
      }
      if (f.comparative || f.superlative) {
        wordForms.adjectiveForms = {
          comparative: f.comparative,
          superlative: f.superlative,
        };
      }
    }

    const cefrRaw = (entry.cefr || 'A1').toUpperCase();
    const validLevels: CEFRLevel[] = ['A1', 'A2', 'B1', 'B2', 'C1'];
    const cefrLevel: CEFRLevel = validLevels.includes(cefrRaw as CEFRLevel)
      ? (cefrRaw as CEFRLevel)
      : 'A1';

    const detailedMeanings = (entry.meanings || []).map((m, mIdx) => ({
      id: m.id || mIdx + 1,
      partOfSpeech: m.partOfSpeech || 'other',
      translation: m.translation || '',
      primary: m.primary,
      register: m.register || [],
      synonyms: m.synonyms || [],
      examples: Array.isArray(m.examples)
        ? m.examples
            .filter((ex) => ex && ex.en)
            .map((ex) => ({
              en: ex.en!,
              ru: ex.ru || '',
              ...(ex.register ? { register: ex.register } : {}),
            }))
        : [],
      phrases: Array.isArray(m.phrases)
        ? m.phrases
            .filter((p) => p && (p.phrase || p.translation))
            .map((p, pIdx) => ({
              id: p.id || pIdx + 1,
              phrase: p.phrase || '',
              partOfSpeech: p.partOfSpeech || '',
              translation: p.translation || '',
              register: p.register || [],
              examples: Array.isArray(p.examples)
                ? p.examples
                    .filter((ex) => ex && ex.en)
                    .map((ex) => ({
                      en: ex.en!,
                      ru: ex.ru || '',
                      ...(ex.register ? { register: ex.register } : {}),
                    }))
                : [],
            }))
        : [],
    }));

    const phrases = Array.isArray(entry.phrases)
      ? entry.phrases
          .filter((p) => p && (p.phrase || p.translation))
          .map((p, pIdx) => ({
            id: p.id || pIdx + 1,
            phrase: p.phrase || '',
            partOfSpeech: p.partOfSpeech || '',
            translation: p.translation || '',
            register: p.register || [],
            examples: Array.isArray(p.examples)
              ? p.examples
                  .filter((ex) => ex && ex.en)
                  .map((ex) => ({
                    en: ex.en!,
                    ru: ex.ru || '',
                    ...(ex.register ? { register: ex.register } : {}),
                  }))
              : [],
          }))
      : [];

    return {
      id: stableId,
      word: entry.word,
      transcription: entry.phon_n_am || entry.phon_br || '',
      phonBr: entry.phon_br || '',
      phonNAm: entry.phon_n_am || '',
      cefrLevel,
      frequencyRank: entry.frequency_rank || idx + 1,
      meanings: detailedMeanings,
      translations,
      wordForms,
      examples,
      phrases,
      collocations: [],
      wordFamily: [],
      synonyms: [],
      antonyms: [],
      lists: entry.lists,
      topics: entry.topics || [],
      memoryHint: typeof entry.memory_hint === 'string' && entry.memory_hint.trim() ? entry.memory_hint.trim() : undefined,
    };
  });

  cachedMap = new Map(cachedDictionary.map((w) => [w.id, w]));
  return cachedDictionary;
}

export function getOxfordDictionary(): OxfordWord[] {
  return buildOxford5000();
}

export function getOxfordDictionaryMap(): Map<string, OxfordWord> {
  if (!cachedMap) {
    buildOxford5000();
  }
  return cachedMap!;
}

export function getOxfordWordById(id: string): OxfordWord | undefined {
  return getOxfordDictionaryMap().get(id);
}
