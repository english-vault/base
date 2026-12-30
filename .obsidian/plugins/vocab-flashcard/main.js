"use strict";
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/Main.ts
var Main_exports = {};
__export(Main_exports, {
  default: () => Main_default
});
module.exports = __toCommonJS(Main_exports);

// src/App/VocabFlashcardPlugin.ts
var import_obsidian22 = require("obsidian");

// src/Features/Tracking/Repository/StudyDataRepository.ts
var import_obsidian = require("obsidian");

// src/Features/Tracking/Model/StudyData.ts
function createEmptyStudyData() {
  return {
    version: 2,
    days: {}
  };
}
function modeEntries(day) {
  return Object.entries(day.byMode);
}

// src/Common/Utils/DateUtils.ts
var DAY_MS = 864e5;
function padTwoDigits(value) {
  return String(value).padStart(2, "0");
}
function dayKey(time) {
  const date = new Date(time);
  return `${date.getFullYear()}-${padTwoDigits(date.getMonth() + 1)}-${padTwoDigits(date.getDate())}`;
}
function yearOf(key) {
  return key.slice(0, 4);
}
function addDays(time, days) {
  const date = new Date(time);
  return new Date(date.getFullYear(), date.getMonth(), date.getDate() + days).getTime();
}
function daysBetween(from, to) {
  return Math.round((to - from) / DAY_MS);
}
function startOfDay(time) {
  const date = new Date(time);
  date.setHours(0, 0, 0, 0);
  return date.getTime();
}

// src/Features/Tracking/Service/StudyDataService.ts
function dayMs(day) {
  if (!day) {
    return 0;
  }
  return Object.values(day.byMode).reduce((sum, stat) => {
    var _a;
    return sum + ((_a = stat == null ? void 0 : stat.ms) != null ? _a : 0);
  }, 0);
}
function normalizeStudyData(raw) {
  var _a;
  const data = createEmptyStudyData();
  const days = raw == null ? void 0 : raw.days;
  for (const [key, day] of Object.entries(days != null ? days : {})) {
    const byMode = {};
    for (const [mode, stat] of Object.entries((_a = day.byMode) != null ? _a : {})) {
      if (stat == null ? void 0 : stat.ms) {
        byMode[mode] = {
          ms: stat.ms
        };
      }
    }
    if (Object.keys(byMode).length) {
      data.days[key] = {
        byMode
      };
    }
  }
  return data;
}
function splitByYear(data, only) {
  const years = /* @__PURE__ */ new Map();
  for (const [key, day] of Object.entries(data.days)) {
    const year = yearOf(key);
    if (only && !only.has(year)) {
      continue;
    }
    if (!years.has(year)) {
      years.set(year, createEmptyStudyData());
    }
    years.get(year).days[key] = day;
  }
  for (const year of only != null ? only : []) {
    if (!years.has(year)) {
      years.set(year, createEmptyStudyData());
    }
  }
  return years;
}
function mergeKeepingMax(target, source) {
  var _a, _b, _c, _d;
  const touched = /* @__PURE__ */ new Set();
  for (const [key, day] of Object.entries(source.days)) {
    const targetDay = (_b = (_a = target.days)[key]) != null ? _b : _a[key] = {
      byMode: {}
    };
    for (const [mode, stat] of modeEntries(day)) {
      const current = (_d = (_c = targetDay.byMode[mode]) == null ? void 0 : _c.ms) != null ? _d : 0;
      if (stat.ms > current) {
        targetDay.byMode[mode] = {
          ms: stat.ms
        };
      }
    }
    touched.add(yearOf(key));
  }
  return touched;
}

// src/Common/Constants/AppConstants.ts
var LOG_PREFIX = "[vocab-flashcard]";
var NOTICE_PREFIX = "Vocab Flashcard";
var VOCAB_CALLOUT_SELECTOR = '.callout[data-callout="vocab"]';
var MODE_PICKER_SELECTOR = ".vf-mode-picker";

// src/Features/Tracking/Repository/StudyDataRepository.ts
var YEAR_FILE_RE = /^(\d{4})\.json$/;
var TMP_SUFFIX = ".tmp";
var StudyDataRepository = class {
  constructor(adapter, pluginDir) {
    this.adapter = adapter;
    this.pluginDir = pluginDir;
    // Write sequentially so two close saves do not overwrite each other
    this.writeQueue = Promise.resolve();
  }
  // Paths
  get dataDir() {
    return `${this.pluginDir}/data`;
  }
  get legacyFile() {
    return `${this.pluginDir}/data.json`;
  }
  // Read
  async loadAll() {
    const merged = createEmptyStudyData();
    if (await this.adapter.exists(this.dataDir)) {
      const names = (await this.adapter.list(this.dataDir)).files.map((path) => path.split("/").pop());
      const years = new Set(
        names.map((name) => {
          var _a;
          return (_a = name.replace(/\.tmp$/, "").match(YEAR_FILE_RE)) == null ? void 0 : _a[1];
        }).filter(Boolean)
      );
      for (const year of years) {
        const data = await this.readYear(year, names);
        if (data) {
          Object.assign(merged.days, data.days);
        }
      }
    }
    await this.migrateLegacy(merged);
    return merged;
  }
  // Read one year. A leftover .tmp means the previous write was interrupted; .tmp is always fully written
  // before touching the main file, so it is the newest → prefer .tmp, fall back to the main file if it is broken.
  // An unreadable file is renamed to .broken-<timestamp> so the next save does not overwrite it.
  async readYear(year, names) {
    const candidates = [`${year}.json${TMP_SUFFIX}`, `${year}.json`].filter((name) => names.includes(name));
    let data = null;
    for (const name of candidates) {
      const path = `${this.dataDir}/${name}`;
      try {
        data = normalizeStudyData(JSON.parse(await this.adapter.read(path)));
        break;
      } catch (err) {
        await this.keepBrokenFile(path, name, err);
      }
    }
    return data;
  }
  async keepBrokenFile(path, name, err) {
    const backup = `${path}.broken-${Date.now()}`;
    console.error(`${LOG_PREFIX} Kh\xF4ng \u0111\u1ECDc \u0111\u01B0\u1EE3c data/${name}, gi\u1EEF l\u1EA1i \u1EDF ${backup}`, err);
    new import_obsidian.Notice(`${NOTICE_PREFIX}: data/${name} b\u1ECB h\u1ECFng, \u0111\xE3 gi\u1EEF l\u1EA1i b\u1EA3n sao ${backup.split("/").pop()}.`);
    await this.adapter.rename(path, backup);
  }
  // Old data.json (one file for everything) → merged into year files then deleted
  async migrateLegacy(merged) {
    if (!await this.adapter.exists(this.legacyFile)) {
      return;
    }
    let legacy;
    try {
      legacy = normalizeStudyData(JSON.parse(await this.adapter.read(this.legacyFile)));
    } catch (err) {
      console.error(`${LOG_PREFIX} data.json c\u0169 b\u1ECB h\u1ECFng, gi\u1EEF nguy\xEAn file`, err);
      return;
    }
    const touched = mergeKeepingMax(merged, legacy);
    await this.saveYears(splitByYear(merged, touched));
    await this.adapter.remove(this.legacyFile);
  }
  // Write
  saveYears(years) {
    this.writeQueue = this.writeQueue.then(() => this.writeYears(years)).catch((err) => {
      console.error(`${LOG_PREFIX} L\u01B0u th\u1EDDi gian h\u1ECDc th\u1EA5t b\u1EA1i`, err);
    });
    return this.writeQueue;
  }
  // Write to a temp file then rename it over the main file, so a shutdown midway does not corrupt it
  async writeYears(years) {
    if (!await this.adapter.exists(this.dataDir)) {
      await this.adapter.mkdir(this.dataDir);
    }
    for (const [year, data] of years) {
      const file = `${this.dataDir}/${year}.json`;
      const tmp = `${file}${TMP_SUFFIX}`;
      await this.adapter.write(tmp, JSON.stringify(data));
      if (await this.adapter.exists(file)) {
        await this.adapter.remove(file);
      }
      await this.adapter.rename(tmp, file);
    }
  }
};

// src/Features/Tracking/Service/StudyTrackerService.ts
var IDLE_PAUSE_MS = 6e4;
var SAVE_EVERY_MS = 3e4;
var TICK_MS = 1e3;
var StudyTrackerService = class {
  constructor(data, persist, now = () => Date.now(), autoTick = true) {
    this.data = data;
    this.persist = persist;
    this.now = now;
    this.autoTick = autoTick;
    this.current = null;
    this.timer = null;
    this.lastSave = 0;
    this.listeners = /* @__PURE__ */ new Set();
    // Years with unsaved changes; only these year files are written
    this.dirtyYears = /* @__PURE__ */ new Set();
  }
  // State
  get mode() {
    var _a, _b;
    return (_b = (_a = this.current) == null ? void 0 : _a.mode) != null ? _b : null;
  }
  // Timing but over 60s without activity
  get paused() {
    const current = this.current;
    return !!current && this.now() - current.lastActivity >= IDLE_PAUSE_MS;
  }
  // Clock control
  begin(mode) {
    this.end();
    const time = this.now();
    this.current = {
      mode,
      countedUntil: time,
      lastActivity: time
    };
    this.lastSave = time;
    if (this.autoTick) {
      this.timer = setInterval(() => this.tick(), TICK_MS);
    }
  }
  // Called on every key press / click in the modal
  activity() {
    const current = this.current;
    if (!current) {
      return;
    }
    const time = this.now();
    this.count(time);
    current.countedUntil = Math.max(current.countedUntil, time);
    current.lastActivity = time;
  }
  // Accumulate up to now (the clock calls this every second) and save periodically
  tick() {
    if (!this.current) {
      return;
    }
    const time = this.now();
    this.count(time);
    if (time - this.lastSave >= SAVE_EVERY_MS) {
      this.save();
    }
  }
  // Finished / switched mode / closed the modal: settle the time and save
  end() {
    if (!this.current) {
      return;
    }
    this.count(this.now());
    this.current = null;
    if (this.timer !== null) {
      clearInterval(this.timer);
    }
    this.timer = null;
    this.save();
  }
  // Change listeners
  onChange(callback) {
    this.listeners.add(callback);
    return () => this.listeners.delete(callback);
  }
  // Internals
  // Add the span [countedUntil, t] but not past the pause point; studying past midnight is split correctly across 2 days
  count(time) {
    var _a, _b, _c, _d, _e;
    const current = this.current;
    const until = Math.min(time, current.lastActivity + IDLE_PAUSE_MS);
    let from = current.countedUntil;
    if (until <= from) {
      return;
    }
    while (from < until) {
      const nextDay = addDays(from, 1);
      const to = Math.min(until, nextDay);
      const key = dayKey(from);
      const day = (_b = (_a = this.data.days)[key]) != null ? _b : _a[key] = {
        byMode: {}
      };
      ((_e = (_c = day.byMode)[_d = current.mode]) != null ? _e : _c[_d] = {
        ms: 0
      }).ms += to - from;
      this.dirtyYears.add(yearOf(key));
      from = to;
    }
    current.countedUntil = until;
  }
  save() {
    this.lastSave = this.now();
    this.listeners.forEach((callback) => callback());
    if (!this.dirtyYears.size) {
      return;
    }
    const years = splitByYear(this.data, this.dirtyYears);
    this.dirtyYears = /* @__PURE__ */ new Set();
    void this.persist(years);
  }
};

// src/Features/Stats/Constants/StatsConstants.ts
var STATS_VIEW_TYPE = "vocab-stats";
var STATS_TITLE = "Ho\u1EA1t \u0111\u1ED9ng h\u1ECDc t\u1EADp";
var WEEKS = 53;
var WEEKDAYS = ["CN", "Th\u1EE9 2", "Th\u1EE9 3", "Th\u1EE9 4", "Th\u1EE9 5", "Th\u1EE9 6", "Th\u1EE9 7"];
var HEATMAP_WEEKDAY_LABELS = ["", "Mon", "", "Wed", "", "Fri", ""];
var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var RANGES = [
  {
    label: "7 ng\xE0y",
    days: 7
  },
  {
    label: "30 ng\xE0y",
    days: 30
  },
  {
    label: "N\u0103m nay",
    days: 0
  }
];
var FULL_DAY_MS = 20 * 6e4;
var MAX_LEVEL = 4;
var RECOUNT_DEBOUNCE_MS = 2e3;

// src/Features/Stats/Controller/StatsView.ts
var import_obsidian4 = require("obsidian");

// src/Features/Vocab/Repository/VocabCardRepository.ts
var import_obsidian2 = require("obsidian");

// src/Features/Vocab/Constants/PartOfSpeech.ts
var POS_LIST = ["n", "v", "adj", "adv", "prep", "conj", "pron", "det", "phr v", "phr", "idiom"];
var POS_FULL_NAMES = {
  n: "noun",
  v: "verb",
  adj: "adjective",
  adv: "adverb",
  prep: "preposition",
  conj: "conjunction",
  pron: "pronoun",
  det: "determiner",
  "phr v": "phrasal verb",
  phr: "phrase",
  idiom: "idiom"
};
var POS_SHORT_NAMES = {
  noun: "n",
  verb: "v",
  adjective: "adj",
  adverb: "adv",
  preposition: "prep"
};

// src/Features/Vocab/Constants/VocabPatterns.ts
var POS_GROUP = POS_LIST.join("|");
var MULTI_COLUMN_RE = /^--- start-multi-column[^\n]*\n([\s\S]*?)^--- end-multi-column[^\n]*/gm;
var COLUMN_BREAK_RE = /^--- column-break ---\s*$/m;
var COLUMN_SETTINGS_RE = /```column-settings[\s\S]*?```/;
var CALLOUT_RE = /^>[ \t]*\[!vocab\][+-]?[ \t]*(.*)\n?((?:^>.*(?:\n|$))*)/gim;
var VOCAB_CARD_START_RE = /^>[ \t]*\[!vocab\]/gim;
var EXAMPLE_RE = /^>[ \t]*\[!example\][+-]?[ \t]*(.*)$/i;
var HEADING_RE = /^#{1,6}\s+(.+)$/m;
var IMAGE_RE = /!\[\[([^\]|]+)(?:\|[^\]]*)?\]\]|!\[[^\]]*\]\(<?([^)>]+)>?\)/;
var POS_RE = /^\(([a-zA-Z. /-]{1,20})\)/;
var IPA_RE = /\/[^/\n]*[ɪʊəɛæʌɔɑɒθðʃʒŋˈˌːɜɚɝ][^/\n]*\//;
var HIGHLIGHT_RE = /==([^=]+)==|<mark[^>]*>([\s\S]*?)<\/mark>/;
var EQUALS_HIGHLIGHT_RE = /==([^=]+)==/;
var RUBY_READING_RE = /<rt>([\s\S]*?)<\/rt>/;
var META_LINE_RE = new RegExp(`^\\((${POS_GROUP})\\)\\s*(\\/[^/\\n]+\\/)?\\s*$`);
var RENDERED_META_RE = new RegExp(`^\\((${POS_GROUP})\\)\\s*(\\/[^/\\n]+\\/)?$`);

// src/Features/Vocab/Service/RawCardExtractor.ts
var UNTITLED_HEADING_MAX_LENGTH = 60;
var UNTITLED_COLON_MAX_INDEX = 40;
function findCallouts(markdown) {
  const raws = [];
  for (const match of markdown.matchAll(CALLOUT_RE)) {
    const lines = match[2].split("\n").map((line) => line.replace(/^>[ \t]?/, ""));
    const imageLine = lines.findIndex((line) => IMAGE_RE.test(line) && line.replace(IMAGE_RE, "").trim() === "");
    let imageEmbed;
    if (imageLine >= 0) {
      imageEmbed = lines[imageLine].match(IMAGE_RE)[0];
      lines.splice(imageLine, 1);
    }
    raws.push({
      start: match.index,
      end: match.index + match[0].length,
      heading: match[1],
      imageEmbed,
      rest: lines.join("\n").trim()
    });
  }
  return raws;
}
function splitImageColumn(column) {
  var _a;
  const content = column.replace(COLUMN_SETTINGS_RE, "");
  const imageEmbed = (_a = content.match(IMAGE_RE)) == null ? void 0 : _a[0];
  let withoutImage;
  if (imageEmbed) {
    withoutImage = content.replace(imageEmbed, "");
  } else {
    withoutImage = content;
  }
  return {
    imageEmbed,
    extra: withoutImage.trim()
  };
}
function findMultiColumns(markdown) {
  const raws = [];
  for (const match of markdown.matchAll(MULTI_COLUMN_RE)) {
    const parts = match[1].split(COLUMN_BREAK_RE);
    if (parts.length < 2) {
      continue;
    }
    const second = parts.slice(1).join("\n");
    const heading = second.match(HEADING_RE);
    if (!heading || heading.index === void 0) {
      continue;
    }
    raws.push({
      start: match.index,
      end: match.index + match[0].length,
      heading: heading[1],
      ...splitImageColumn(parts[0]),
      rest: second.slice(heading.index + heading[0].length).trim()
    });
  }
  return raws;
}
function findUntitledMultiColumns(markdown, titled) {
  var _a;
  const raws = [];
  for (const match of markdown.matchAll(MULTI_COLUMN_RE)) {
    if (titled.some((raw) => raw.start === match.index)) {
      continue;
    }
    const parts = match[1].split(COLUMN_BREAK_RE);
    if (parts.length < 2) {
      continue;
    }
    const text = parts.slice(1).join("\n").trim();
    const [first, ...others] = text.split("\n");
    if (!(first == null ? void 0 : first.trim())) {
      continue;
    }
    const colon = first.indexOf(":");
    let heading;
    let rest;
    if (first.length <= UNTITLED_HEADING_MAX_LENGTH || colon > 0 && colon <= UNTITLED_COLON_MAX_INDEX) {
      heading = first.trim();
      rest = others.join("\n").trim();
    } else {
      const bold = (_a = first.match(/\*\*([^*]+)\*\*/)) == null ? void 0 : _a[1].replace(/["“”]/g, "").trim();
      if (!bold) {
        continue;
      }
      heading = bold;
      rest = text;
    }
    raws.push({
      start: match.index,
      end: match.index + match[0].length,
      heading,
      ...splitImageColumn(parts[0]),
      rest
    });
  }
  return raws;
}
function countMultiColumns(markdown) {
  return [...markdown.matchAll(MULTI_COLUMN_RE)].length;
}

// src/Common/Utils/TextUtils.ts
var SHORT_TEXT_MAX_LENGTH = 140;
var ELLIPSIS = "...";
function escapeRegExp(text) {
  return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
function stripHtml(text) {
  return text.replace(/<[^>]+>/g, "");
}
function stripRubyReading(text) {
  return text.replace(/<rt>[\s\S]*?<\/rt>/g, "");
}
function stripInlineFormatting(text) {
  return text.replace(/\*\*|__|==|`/g, "");
}
function stripMarkdown(text) {
  return stripHtml(text).replace(/^\s*[-*]\s+/, "").replace(/\*\*|__|==|[*_`]/g, "").replace(/\s+/g, " ").trim();
}
function maskOccurrences(text, word) {
  return text.replace(new RegExp(escapeRegExp(word), "gi"), "___");
}
function truncateShortText(text) {
  if (text.length > SHORT_TEXT_MAX_LENGTH) {
    return text.slice(0, SHORT_TEXT_MAX_LENGTH - ELLIPSIS.length) + ELLIPSIS;
  }
  return text;
}
function collapseWhitespace(text) {
  return text.replace(/\s+/g, " ").trim();
}
function normalizeLineEndings(text) {
  return text.replace(/\r\n?/g, "\n");
}
function stripDiacritics(text) {
  return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}
function replaceSmartPunctuation(text) {
  return text.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/…/g, "...");
}
function toTypingText(text) {
  const plain = replaceSmartPunctuation(text).replace(/[—–]/g, "-").replace(/\u00a0/g, " ");
  return stripDiacritics(plain);
}
function toShooterText(word) {
  return collapseWhitespace(replaceSmartPunctuation(stripDiacritics(word)));
}

// src/Features/Vocab/Service/VocabParserService.ts
function parseVocab(markdown, sourcePath) {
  const text = normalizeLineEndings(markdown);
  const raws = [...findCallouts(text), ...findMultiColumns(text)].sort((a, b) => a.start - b.start);
  return raws.map((raw) => toCard(raw, sourcePath)).filter((card) => card !== null);
}
function shortMeaning(body, word) {
  var _a, _b;
  const highlight = body.match(HIGHLIGHT_RE);
  const firstLine = (_a = body.split("\n").find((line) => line.trim() && !IMAGE_RE.test(line))) != null ? _a : "";
  let source;
  if (highlight) {
    source = (_b = highlight[1]) != null ? _b : highlight[2];
  } else {
    source = firstLine;
  }
  const masked = maskOccurrences(stripMarkdown(source), word);
  return truncateShortText(masked);
}
function toCard(raw, sourcePath) {
  var _a, _b, _c;
  const reading = ((_a = raw.heading.match(RUBY_READING_RE)) == null ? void 0 : _a[1].trim()) || void 0;
  const standard = toStandardCard(raw, reading, sourcePath);
  if (standard) {
    return standard;
  }
  const [rawWord, ...inlineMeaning] = headingText(raw.heading).split(":");
  const word = stripInlineFormatting(rawWord).trim();
  const body = [inlineMeaning.join(":").trim(), raw.rest].filter(Boolean).join("\n\n");
  const image = extractImageLink(raw);
  if (!word || !body && !image) {
    return null;
  }
  let short = "";
  if (body) {
    short = shortMeaning(body, word);
  }
  return {
    word,
    body,
    short,
    image,
    pos: (_b = body.match(POS_RE)) == null ? void 0 : _b[1].trim().toLowerCase(),
    ipa: (_c = body.match(IPA_RE)) == null ? void 0 : _c[0],
    reading,
    sourcePath
  };
}
function toStandardCard(raw, reading, sourcePath) {
  var _a, _b;
  const lines = raw.rest.split("\n");
  const meta = (_a = lines[0]) == null ? void 0 : _a.trim().match(META_LINE_RE);
  if (!meta) {
    return null;
  }
  const meaningAt = lines.findIndex((line, i) => i > 0 && line.trim());
  const highlight = (_b = lines[meaningAt]) == null ? void 0 : _b.match(EQUALS_HIGHLIGHT_RE);
  if (!highlight) {
    return null;
  }
  const word = stripInlineFormatting(headingText(raw.heading)).trim();
  if (!word) {
    return null;
  }
  const masked = maskOccurrences(stripMarkdown(highlight[1]), word);
  return {
    word,
    // Remove the meta line: the modal shows part of speech + IPA separately
    body: lines.slice(meaningAt).join("\n").trim(),
    short: truncateShortText(masked),
    image: extractImageLink(raw),
    pos: meta[1],
    ipa: meta[2],
    reading,
    sourcePath
  };
}
function headingText(heading) {
  return stripHtml(stripRubyReading(heading));
}
function extractImageLink(raw) {
  var _a;
  const match = (_a = raw.imageEmbed) == null ? void 0 : _a.match(IMAGE_RE);
  if (!match) {
    return void 0;
  }
  if (match[1]) {
    return match[1].trim();
  }
  return decodeLinkPath(match[2].trim());
}
function decodeLinkPath(path) {
  try {
    return decodeURIComponent(path);
  } catch (e) {
    return path;
  }
}

// src/Features/Vocab/Repository/VocabCardRepository.ts
var VocabCardRepository = class {
  constructor(vault) {
    this.vault = vault;
  }
  // All cards in a note, or in a whole folder (including subfolders)
  async loadCards(target) {
    const cards = [];
    for (const file of collectMarkdownFiles(target)) {
      cards.push(...parseVocab(await this.vault.cachedRead(file), file.path));
    }
    return cards;
  }
  // Folder at the path; "" is the vault root. Returns null if it is not a folder
  findFolder(path) {
    let found;
    if (path) {
      found = this.vault.getAbstractFileByPath(path);
    } else {
      found = this.vault.getRoot();
    }
    if (found instanceof import_obsidian2.TFolder) {
      return found;
    }
    return null;
  }
  // Count every `> [!vocab]` card in the vault (including cards without a meaning)
  async countVocabCards() {
    var _a, _b;
    let count = 0;
    for (const file of this.vault.getMarkdownFiles()) {
      count += (_b = (_a = (await this.vault.cachedRead(file)).match(VOCAB_CARD_START_RE)) == null ? void 0 : _a.length) != null ? _b : 0;
    }
    return count;
  }
};
function collectMarkdownFiles(target) {
  if (target instanceof import_obsidian2.TFile) {
    if (target.extension === "md") {
      return [target];
    }
    return [];
  }
  if (target instanceof import_obsidian2.TFolder) {
    return target.children.flatMap(collectMarkdownFiles);
  }
  return [];
}

// src/Features/Study/Model/StudyMode.ts
var MODES = {
  flashcard: {
    label: "Flashcard",
    icon: "layers",
    desc: "L\u1EADt th\u1EBB xem t\u1EEB, \u1EA3nh v\xE0 ngh\u0129a"
  },
  quiz: {
    label: "Tr\u1EAFc nghi\u1EC7m",
    icon: "list-checks",
    desc: "Ch\u1ECDn \u0111\xE1p \xE1n \u0111\xFAng trong 4 l\u1EF1a ch\u1ECDn"
  },
  quizPro: {
    label: "Tr\u1EAFc nghi\u1EC7m n\xE2ng cao",
    icon: "list-todo",
    desc: "Nh\xECn \u1EA3nh + ngh\u0129a, ch\u1ECDn t\u1EEB ti\u1EBFng Anh"
  },
  typing: {
    label: "G\xF5 ch\u1EEF",
    icon: "keyboard",
    desc: "G\xF5 l\u1EA1i \u0111o\u1EA1n v\u0103n tr\u1ED9n t\u1EEB v\u1EF1ng"
  },
  typingPro: {
    label: "G\xF5 n\xE2ng cao",
    icon: "text-cursor-input",
    desc: "G\xF5 l\u1EA1i c\xE2u v\xED d\u1EE5 c\u1EE7a t\u1EEBng t\u1EEB"
  },
  check: {
    label: "Ki\u1EC3m tra",
    icon: "spell-check",
    desc: "Nh\xECn \u1EA3nh + ngh\u0129a, t\u1EF1 g\xF5 l\u1EA1i t\u1EEB"
  },
  dictation: {
    label: "Nghe ch\xE9p",
    icon: "headphones",
    desc: "Nghe ph\xE1t \xE2m r\u1ED3i g\xF5 l\u1EA1i t\u1EEB"
  },
  shooter: {
    label: "B\u1EAFn ch\u1EEF",
    icon: "plane",
    desc: "G\xF5 \u0111\xFAng t\u1EEB \u0111ang r\u01A1i \u0111\u1EC3 b\u1EAFn n\u1ED5, n\u1ED5 xong hi\u1EC7n ngh\u0129a"
  },
  match: {
    label: "Gh\xE9p th\u1EBB",
    icon: "layout-grid",
    desc: "L\u01B0\u1EDBi 4\xD74: gh\xE9p t\u1EEB ti\u1EBFng Anh v\u1EDBi ngh\u0129a c\u1EE7a n\xF3"
  }
};
function allModes() {
  return Object.keys(MODES);
}

// src/Features/Stats/Service/StatsService.ts
var SCALE_STEPS_MINUTES = [5, 10, 15, 30, 60, 120, 180, 300, 600, 1200, 1800, 3e3, 6e3];
var MAX_GRID_LINES = 4;
function heatmapRange(year, today) {
  let start;
  let first;
  let last;
  if (year === null) {
    start = addDays(today, -(7 * (WEEKS - 1) + new Date(today).getDay()));
    first = start;
    last = today;
  } else {
    first = new Date(year, 0, 1).getTime();
    last = new Date(year, 11, 31).getTime();
    start = addDays(first, -new Date(first).getDay());
  }
  const weeks = Math.floor(daysBetween(start, last) / 7) + 1;
  return {
    start,
    first,
    last,
    weeks
  };
}
function availableYears(days, thisYear) {
  const years = /* @__PURE__ */ new Set([thisYear, ...Object.keys(days).map((key) => Number(key.slice(0, 4)))]);
  return [...years].sort((a, b) => b - a);
}
function activityLevel(ms) {
  if (ms <= 0) {
    return 0;
  }
  if (ms >= FULL_DAY_MS) {
    return MAX_LEVEL;
  }
  return 1 + Math.floor(ms / FULL_DAY_MS * 3);
}
function hasStudied(days, time) {
  return dayMs(days[dayKey(time)]) > 0;
}
function currentStreak(days) {
  let time = startOfDay(Date.now());
  if (!hasStudied(days, time)) {
    time = addDays(time, -1);
  }
  let streak = 0;
  while (hasStudied(days, time)) {
    streak++;
    time = addDays(time, -1);
  }
  return streak;
}
function longestStreak(days) {
  const keys = Object.keys(days).filter((key) => dayMs(days[key]) > 0).sort();
  let best = 0;
  let run = 0;
  let prev = "";
  for (const key of keys) {
    const isNextDay = prev && dayKey(addDays((/* @__PURE__ */ new Date(`${prev}T00:00:00`)).getTime(), 1)) === key;
    if (isNextDay) {
      run = run + 1;
    } else {
      run = 1;
    }
    best = Math.max(best, run);
    prev = key;
  }
  return best;
}
function totalStudyMs(days) {
  return Object.values(days).reduce((sum, day) => sum + dayMs(day), 0);
}
function modeTotals(days) {
  var _a;
  const totals = new Map(allModes().map((mode) => [mode, 0]));
  for (const day of Object.values(days)) {
    for (const [mode, stat] of modeEntries(day)) {
      totals.set(mode, ((_a = totals.get(mode)) != null ? _a : 0) + stat.ms);
    }
  }
  return totals;
}
function buildBuckets(data, days, year) {
  const today = startOfDay(Date.now());
  if (days) {
    return buildDayBuckets(data, days, today);
  }
  return buildMonthBuckets(data, year, today);
}
function buildDayBuckets(data, days, today) {
  const buckets = [];
  for (let i = days - 1; i >= 0; i--) {
    const date = new Date(addDays(today, -i));
    const bucket = {
      short: `${date.getDate()}/${date.getMonth() + 1}`,
      long: `${WEEKDAYS[date.getDay()]}, ${date.toLocaleDateString("vi-VN")}`,
      total: 0,
      ms: {}
    };
    addToBucket(bucket, data[dayKey(date.getTime())]);
    buckets.push(bucket);
  }
  return buckets;
}
function buildMonthBuckets(data, year, today) {
  const buckets = [];
  const now = new Date(today);
  let lastMonth = 11;
  if (year === now.getFullYear()) {
    lastMonth = now.getMonth();
  }
  for (let month = 0; month <= lastMonth; month++) {
    buckets.push({
      short: `Th${month + 1}`,
      long: `Th\xE1ng ${month + 1}/${year}`,
      total: 0,
      ms: {}
    });
  }
  for (const [key, stat] of Object.entries(data)) {
    const [y, m] = key.split("-").map(Number);
    if (y === year && buckets[m - 1]) {
      addToBucket(buckets[m - 1], stat);
    }
  }
  return buckets;
}
function addToBucket(bucket, stat) {
  var _a;
  if (!stat) {
    return;
  }
  for (const [mode, modeStat] of modeEntries(stat)) {
    bucket.ms[mode] = ((_a = bucket.ms[mode]) != null ? _a : 0) + modeStat.ms;
    bucket.total += modeStat.ms;
  }
}
function bucketTotals(buckets) {
  var _a;
  const modes = allModes();
  const totals = new Map(modes.map((mode) => [mode, 0]));
  for (const bucket of buckets) {
    for (const mode of modes) {
      totals.set(mode, totals.get(mode) + ((_a = bucket.ms[mode]) != null ? _a : 0));
    }
  }
  return totals;
}
function niceScale(maxMs) {
  var _a;
  const steps = SCALE_STEPS_MINUTES.map((minutes) => minutes * 6e4);
  const step = (_a = steps.find((candidate) => maxMs / candidate <= MAX_GRID_LINES)) != null ? _a : steps[steps.length - 1];
  return {
    step,
    top: Math.ceil(maxMs / step) * step
  };
}

// src/Common/Ui/DropdownMenu.ts
var import_obsidian3 = require("obsidian");
var MENU_CLOSE_ANIMATION_MS = 120;
function renderPickerButton(button, icon, label) {
  button.empty();
  (0, import_obsidian3.setIcon)(button.createSpan("vf-mode-button-icon"), icon);
  button.createSpan({
    cls: "vf-mode-button-label",
    text: label
  });
  (0, import_obsidian3.setIcon)(button.createSpan("vf-mode-button-chevron"), "chevron-down");
}
function createMenuItem(menu, icon, label, isActive) {
  const item = menu.createDiv({
    cls: "vf-mode-item"
  });
  item.toggleClass("is-active", isActive);
  (0, import_obsidian3.setIcon)(item.createSpan("vf-mode-item-icon"), icon);
  item.createSpan({
    cls: "vf-mode-item-label",
    text: label
  });
  if (isActive) {
    (0, import_obsidian3.setIcon)(item.createSpan("vf-mode-item-check"), "check");
  }
  return item;
}
function removeMenuAnimated(menu) {
  menu.addClass("is-closing");
  window.setTimeout(() => menu.remove(), MENU_CLOSE_ANIMATION_MS);
}

// src/Features/Stats/View/YearPickerView.ts
function yearLabel(year) {
  if (year === null) {
    return "G\u1EA7n \u0111\xE2y";
  }
  return String(year);
}
function yearIcon(year) {
  if (year === null) {
    return "history";
  }
  return "calendar";
}
function renderYearPicker(parent, options) {
  const picker = parent.createDiv("vf-mode-picker vf-year-picker");
  const button = picker.createEl("button", {
    cls: "vf-mode-button"
  });
  renderPickerButton(button, "calendar", yearLabel(options.selected));
  let menu = null;
  const close = () => {
    if (!menu) {
      return;
    }
    const el = menu;
    menu = null;
    button.removeClass("is-open");
    document.removeEventListener("mousedown", onOutside, true);
    options.setCloseHandler(null);
    removeMenuAnimated(el);
  };
  const onOutside = (evt) => {
    if (!picker.contains(evt.target)) {
      close();
    }
  };
  const open = () => {
    menu = picker.createDiv("vf-mode-menu");
    button.addClass("is-open");
    for (const year of options.years) {
      const item = createMenuItem(menu, yearIcon(year), yearLabel(year), year === options.selected);
      item.onclick = () => {
        close();
        if (year !== options.selected) {
          options.onSelect(year);
        }
      };
    }
    document.addEventListener("mousedown", onOutside, true);
    options.setCloseHandler(close);
  };
  button.onclick = () => {
    if (menu) {
      close();
    } else {
      open();
    }
  };
}

// src/Common/Utils/DurationUtils.ts
var MINUTE_MS = 6e4;
function formatShort(ms) {
  const minutes = Math.round(ms / MINUTE_MS);
  if (!minutes) {
    return "0";
  }
  if (minutes < 60) {
    return `${minutes}p`;
  }
  const hours = Math.floor(minutes / 60);
  const restMinutes = minutes % 60;
  if (restMinutes) {
    return `${hours}h${restMinutes}`;
  }
  return `${hours}h`;
}
function formatPrecise(ms) {
  const totalSeconds = Math.round(ms / 1e3);
  if (ms > 0 && totalSeconds === 0) {
    return "<1s";
  }
  if (totalSeconds < 60) {
    return `${totalSeconds}s`;
  }
  if (totalSeconds < 3600) {
    const minutes2 = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    if (seconds) {
      return `${minutes2}p${seconds}s`;
    }
    return `${minutes2}p`;
  }
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor(totalSeconds % 3600 / 60);
  if (minutes) {
    return `${hours}h${minutes}p`;
  }
  return `${hours}h`;
}
function formatDuration(ms) {
  const minutes = Math.round(ms / MINUTE_MS);
  if (ms > 0 && minutes < 1) {
    return "<1 ph\xFAt";
  }
  if (minutes < 60) {
    return `${minutes} ph\xFAt`;
  }
  const hours = Math.floor(minutes / 60);
  const restMinutes = minutes % 60;
  if (restMinutes) {
    return `${hours} gi\u1EDD ${restMinutes} ph\xFAt`;
  }
  return `${hours} gi\u1EDD`;
}

// src/Features/Stats/View/HeatmapView.ts
var MONTH_LABEL_MIN_GAP = 3;
var TIP_OFFSET_Y = 8;
function renderHeatmap(card, options) {
  const { days, year } = options;
  const head = card.createDiv("vf-stats-head");
  head.createDiv({
    cls: "vf-stats-title",
    text: STATS_TITLE
  });
  renderYearPicker(head, {
    years: [null, ...availableYears(days, (/* @__PURE__ */ new Date()).getFullYear())],
    selected: year,
    onSelect: options.onYearChange,
    setCloseHandler: options.setCloseMenuHandler
  });
  const today = startOfDay(Date.now());
  const range = heatmapRange(year, today);
  const wrap = card.createDiv("vf-heatmap");
  const months = wrap.createDiv("vf-heatmap-months");
  const body = wrap.createDiv("vf-heatmap-body");
  const labels = body.createDiv("vf-heatmap-weekdays");
  HEATMAP_WEEKDAY_LABELS.forEach(
    (text) => labels.createDiv({
      text
    })
  );
  const grid = body.createDiv("vf-heatmap-grid");
  for (const el of [months, grid]) {
    el.style.gridTemplateColumns = `repeat(${range.weeks}, minmax(0, 1fr))`;
  }
  renderWeeks(grid, months, range, days, today);
  bindTooltip(wrap, grid);
  renderLegend(card);
}
function renderWeeks(grid, months, range, days, today) {
  let lastMonth = -1;
  let lastLabelCol = -10;
  for (let w = 0; w < range.weeks; w++) {
    const col = grid.createDiv("vf-heatmap-col");
    const weekStart = addDays(range.start, w * 7);
    const month = new Date(Math.max(weekStart, range.first)).getMonth();
    const label = months.createDiv("vf-heatmap-month");
    if (month !== lastMonth && w - lastLabelCol >= MONTH_LABEL_MIN_GAP) {
      label.setText(MONTHS[month]);
      lastLabelCol = w;
    }
    lastMonth = month;
    for (let d = 0; d < 7; d++) {
      renderDayCell(col, addDays(weekStart, d), range, days, today);
    }
  }
}
function renderDayCell(col, time, range, days, today) {
  const cell = col.createDiv("vf-heatmap-cell");
  if (time > today || time < range.first || time > range.last) {
    cell.addClass("is-future");
    return;
  }
  const ms = dayMs(days[dayKey(time)]);
  cell.dataset.level = String(activityLevel(ms));
  const date = new Date(time);
  let duration = "Kh\xF4ng h\u1ECDc";
  if (ms) {
    duration = formatDuration(ms);
  }
  cell.dataset.tip = `${duration} \xB7 ${WEEKDAYS[date.getDay()]}, ${date.toLocaleDateString("vi-VN")}`;
}
function bindTooltip(wrap, grid) {
  const tip = wrap.createDiv("vf-heatmap-tip");
  grid.addEventListener("mouseover", (evt) => {
    const cell = evt.target.closest(".vf-heatmap-cell[data-tip]");
    if (!cell) {
      return;
    }
    tip.setText(cell.dataset.tip);
    tip.addClass("is-visible");
    const box = wrap.getBoundingClientRect();
    const rect = cell.getBoundingClientRect();
    const half = tip.offsetWidth / 2;
    const center = rect.left - box.left + rect.width / 2;
    const left = Math.min(Math.max(center, half), box.width - half);
    tip.style.left = `${left}px`;
    tip.style.top = `${rect.top - box.top - TIP_OFFSET_Y}px`;
    tip.style.setProperty("--vf-tip-arrow", `${center - left}px`);
  });
  grid.addEventListener("mouseleave", () => tip.removeClass("is-visible"));
}
function renderLegend(card) {
  const legend = card.createDiv("vf-heatmap-legend");
  legend.createSpan({
    text: "\xCDt"
  });
  for (let i = 0; i <= MAX_LEVEL; i++) {
    legend.createDiv({
      cls: "vf-heatmap-cell",
      attr: {
        "data-level": String(i)
      }
    });
  }
  legend.createSpan({
    text: "Nhi\u1EC1u"
  });
}

// src/Features/Stats/View/SummaryView.ts
function renderSummary(el, days, vocabCount) {
  let vocabText = "\u2026";
  if (vocabCount !== null) {
    vocabText = vocabCount.toLocaleString("vi-VN");
  }
  const items = [
    [`${currentStreak(days)} ng\xE0y`, "Chu\u1ED7i hi\u1EC7n t\u1EA1i"],
    [`${longestStreak(days)} ng\xE0y`, "Chu\u1ED7i d\xE0i nh\u1EA5t"],
    [vocabText, "Th\u1EBB t\u1EEB v\u1EF1ng"],
    // Total of all data (all years), not affected by the selected year
    [formatDuration(totalStudyMs(days)), "T\u1ED5ng th\u1EDDi gian h\u1ECDc"]
  ];
  for (const [value, label] of items) {
    const box = el.createDiv("vf-stats-box");
    box.createDiv({
      cls: "vf-stats-box-value",
      text: value
    });
    box.createDiv({
      cls: "vf-stats-box-label",
      text: label
    });
  }
}

// src/Features/Stats/View/ModeShareView.ts
var SVG_NS = "http://www.w3.org/2000/svg";
var CENTER_X = 100;
var CENTER_Y = 100;
var RADIUS = 96;
function renderModeShare(card, days) {
  card.createDiv("vf-stats-head").createDiv({
    cls: "vf-stats-title",
    text: "T\u1EC9 l\u1EC7 theo ch\u1EBF \u0111\u1ED9"
  });
  const modes = allModes();
  const totals = modeTotals(days);
  const sum = [...totals.values()].reduce((a, b) => a + b, 0);
  if (!sum) {
    card.createDiv({
      cls: "vf-stats-empty",
      text: "Ch\u01B0a c\xF3 th\u1EDDi gian h\u1ECDc."
    });
    return;
  }
  const body = card.createDiv("vf-share-body");
  const chart = body.createDiv("vf-share-chart");
  const svg = document.createElementNS(SVG_NS, "svg");
  svg.setAttribute("viewBox", "0 0 200 200");
  chart.appendChild(svg);
  const tip = chart.createDiv("vf-share-tip");
  renderSlices(svg, chart, tip, modes, totals, sum);
  renderLegend2(body, modes, totals);
}
function renderSlices(svg, chart, tip, modes, totals, sum) {
  const used = modes.filter((mode) => totals.get(mode));
  let angle = -Math.PI / 2;
  for (const mode of used) {
    const share = totals.get(mode) / sum;
    const end = angle + share * 2 * Math.PI;
    let slice;
    if (used.length === 1) {
      slice = createFullCircle();
    } else {
      slice = createSlicePath(angle, end);
    }
    slice.setAttribute("class", "vf-share-slice");
    slice.setAttribute("data-mode", mode);
    bindSliceTooltip(slice, chart, tip, `${MODES[mode].label} \xB7 ${formatPercent(share * 100)}%`);
    svg.appendChild(slice);
    angle = end;
  }
}
function createFullCircle() {
  const circle = document.createElementNS(SVG_NS, "circle");
  circle.setAttribute("cx", String(CENTER_X));
  circle.setAttribute("cy", String(CENTER_Y));
  circle.setAttribute("r", String(RADIUS));
  return circle;
}
function createSlicePath(from, to) {
  const path = document.createElementNS(SVG_NS, "path");
  let largeArc = 0;
  if (to - from > Math.PI) {
    largeArc = 1;
  }
  path.setAttribute(
    "d",
    `M ${CENTER_X} ${CENTER_Y} L ${pointAt(from)} A ${RADIUS} ${RADIUS} 0 ${largeArc} 1 ${pointAt(to)} Z`
  );
  return path;
}
function pointAt(angle) {
  return `${CENTER_X + RADIUS * Math.cos(angle)} ${CENTER_Y + RADIUS * Math.sin(angle)}`;
}
function formatPercent(pct) {
  if (pct < 1) {
    return "<1";
  }
  return String(Math.round(pct));
}
function bindSliceTooltip(slice, chart, tip, text) {
  slice.addEventListener("mousemove", (evt) => {
    const box = chart.getBoundingClientRect();
    tip.setText(text);
    tip.style.left = `${evt.clientX - box.left}px`;
    tip.style.top = `${evt.clientY - box.top - 10}px`;
    tip.addClass("is-visible");
  });
  slice.addEventListener("mouseleave", () => tip.removeClass("is-visible"));
}
function renderLegend2(body, modes, totals) {
  const legend = body.createDiv("vf-share-legend");
  for (const mode of modes) {
    const row = legend.createDiv("vf-share-row");
    row.toggleClass("is-empty", !totals.get(mode));
    row.createSpan({
      cls: "vf-chart-swatch",
      attr: {
        "data-mode": mode
      }
    });
    row.createSpan({
      cls: "vf-share-name",
      text: MODES[mode].label
    });
  }
}

// src/Features/Stats/View/ModeTimeView.ts
var DENSE_BUCKETS = 12;
var DENSE_LABEL_EVERY = 5;
var TOOLTIP_GAP = 14;
function renderModeTime(card, options) {
  var _a;
  const head = card.createDiv("vf-stats-head");
  head.createDiv({
    cls: "vf-stats-title",
    text: "Th\u1EDDi gian theo ch\u1EBF \u0111\u1ED9"
  });
  renderRangeTabs(head, options);
  const modes = allModes();
  const buckets = buildBuckets(
    options.days,
    RANGES[options.rangeIndex].days,
    (_a = options.year) != null ? _a : (/* @__PURE__ */ new Date()).getFullYear()
  );
  const totals = bucketTotals(buckets);
  const maxMs = Math.max(0, ...buckets.map((bucket) => bucket.total));
  if (!maxMs) {
    card.createDiv({
      cls: "vf-stats-empty",
      text: "Ch\u01B0a c\xF3 th\u1EDDi gian h\u1ECDc trong kho\u1EA3ng n\xE0y."
    });
    return;
  }
  const chart = card.createDiv("vf-chart");
  const plot = renderAxes(chart, maxMs);
  renderColumns(chart, plot, buckets, modes, niceScale(maxMs).top);
  renderLegend3(card, modes, totals);
}
function renderRangeTabs(head, options) {
  const tabs = head.createDiv("vf-stats-tabs");
  RANGES.forEach((range, i) => {
    const button = tabs.createEl("button", {
      text: rangeLabel(range.label, range.days, options.year)
    });
    button.toggleClass("is-active", i === options.rangeIndex);
    button.onclick = () => options.onRangeChange(i);
  });
}
function rangeLabel(label, days, year) {
  if (!days && year && year !== (/* @__PURE__ */ new Date()).getFullYear()) {
    return `N\u0103m ${year}`;
  }
  return label;
}
function renderAxes(chart, maxMs) {
  const { step, top } = niceScale(maxMs);
  const yAxis = chart.createDiv("vf-chart-yaxis");
  const plot = chart.createDiv("vf-chart-plot");
  for (let value = 0; value <= top; value += step) {
    const pct = value / top * 100;
    plot.createDiv("vf-chart-grid").style.bottom = `${pct}%`;
    const label = yAxis.createDiv({
      cls: "vf-chart-ylabel",
      text: formatShort(value)
    });
    label.style.bottom = `${pct}%`;
  }
  return plot;
}
function renderColumns(chart, plot, buckets, modes, top) {
  const cols = plot.createDiv("vf-chart-cols");
  const tooltip = plot.createDiv("vf-chart-tooltip");
  const xAxis = chart.createDiv("vf-chart-xaxis");
  let labelEvery = 1;
  if (buckets.length > DENSE_BUCKETS) {
    labelEvery = DENSE_LABEL_EVERY;
  }
  buckets.forEach((bucket, i) => {
    var _a;
    const col = cols.createDiv("vf-chart-col");
    const stack = col.createDiv("vf-chart-stack");
    stack.style.height = `${bucket.total / top * 100}%`;
    for (const mode of modes) {
      const ms = (_a = bucket.ms[mode]) != null ? _a : 0;
      if (!ms) {
        continue;
      }
      const segment = stack.createDiv({
        cls: "vf-chart-seg",
        attr: {
          "data-mode": mode
        }
      });
      segment.style.flexGrow = String(ms);
    }
    const xLabel = xAxis.createDiv("vf-chart-xlabel");
    if (i % labelEvery === 0 || i === buckets.length - 1) {
      xLabel.setText(bucket.short);
    }
    col.onmouseenter = () => showTooltip(tooltip, bucket, modes, i, buckets.length);
    col.onmouseleave = () => tooltip.removeClass("is-visible");
  });
}
function showTooltip(tooltip, bucket, modes, index, count) {
  var _a;
  tooltip.empty();
  tooltip.createDiv({
    cls: "vf-chart-tooltip-title",
    text: bucket.long
  });
  for (const mode of modes) {
    const ms = (_a = bucket.ms[mode]) != null ? _a : 0;
    if (!ms) {
      continue;
    }
    const row = tooltip.createDiv("vf-chart-tooltip-row");
    row.createSpan({
      cls: "vf-chart-swatch",
      attr: {
        "data-mode": mode
      }
    });
    row.createSpan({
      text: MODES[mode].label
    });
    row.createSpan({
      cls: "vf-chart-tooltip-value",
      text: formatPrecise(ms)
    });
  }
  let totalText = "Kh\xF4ng h\u1ECDc";
  if (bucket.total) {
    totalText = formatPrecise(bucket.total);
  }
  const total = tooltip.createDiv("vf-chart-tooltip-row vf-chart-tooltip-total");
  total.createSpan({
    text: "T\u1ED5ng"
  });
  total.createSpan({
    cls: "vf-chart-tooltip-value",
    text: totalText
  });
  const center = (index + 0.5) / count * 100;
  if (center > 50) {
    tooltip.style.left = "";
    tooltip.style.right = `calc(${100 - center}% + ${TOOLTIP_GAP}px)`;
  } else {
    tooltip.style.left = `calc(${center}% + ${TOOLTIP_GAP}px)`;
    tooltip.style.right = "";
  }
  tooltip.addClass("is-visible");
}
function renderLegend3(card, modes, totals) {
  const legend = card.createDiv("vf-chart-legend");
  for (const mode of modes) {
    const ms = totals.get(mode);
    const item = legend.createDiv("vf-chart-legend-item");
    item.toggleClass("is-empty", !ms);
    item.createSpan({
      cls: "vf-chart-swatch",
      attr: {
        "data-mode": mode
      }
    });
    item.createSpan({
      cls: "vf-chart-legend-label",
      text: MODES[mode].label
    });
    item.createSpan({
      cls: "vf-chart-legend-value",
      text: formatPrecise(ms)
    });
  }
}

// src/Common/Constants/Icons.ts
var PROGRESSION_ICON = "vf-progression";
var PROGRESSION_SVG = '<path fill="currentColor" transform="scale(0.1953125)" d="M463 20.3L315.6 75.65 368.5 109C274 228 137.3 301.3 21.8 329.2l32.72 59.6C184.3 346.5 321.7 270.2 410.2 135.4l40.3 25.4L463 20.3zm7.7 116.7l-4.8 54.8-51.3-32.4c-1.8 2.7-3.7 5.3-5.6 8V487h78V137h-16.3zM320.1 265c-12.7 11-25.8 21.4-39.1 31.2V487h78V265h-38.9zm-123.7 84c-14.4 7.6-28.8 14.6-43.4 21.2V487h78V349h-34.6zM25 393v94h78v-94h-5.68c-14.82 5.5-29.63 10.6-44.35 15.3l-7.06 2.2-9.6-17.5H25z"/>';
var SHOOTER_SHIP_SVG = '<svg viewBox="-24 -26 48 52" aria-hidden="true"><path d="M0-24 7-7 22 5v5L6 7 4 16l8 5v3L0 21l-12 3v-3l8-5-2-9-16 3V5L-7-7Z"/></svg>';

// src/Features/Stats/Controller/StatsView.ts
var VAULT_EVENTS = ["modify", "create", "delete", "rename"];
var StatsView = class extends import_obsidian4.ItemView {
  constructor(leaf, tracker) {
    super(leaf);
    this.tracker = tracker;
    // Opens on "7 ngày" by default
    this.rangeIndex = 0;
    // Year shown on the heatmap; null = "Gần đây" (53 weeks up to today)
    this.year = null;
    // Clicking outside closes the year menu
    this.closeYearMenu = null;
    this.unsubscribe = null;
    // Total vocab cards in the vault; null while counting
    this.vocabCount = null;
    this.recount = (0, import_obsidian4.debounce)(() => this.countVocab(), RECOUNT_DEBOUNCE_MS, true);
    this.cardRepository = new VocabCardRepository(this.app.vault);
  }
  // ItemView
  getViewType() {
    return STATS_VIEW_TYPE;
  }
  getDisplayText() {
    return STATS_TITLE;
  }
  getIcon() {
    return PROGRESSION_ICON;
  }
  async onOpen() {
    this.unsubscribe = this.tracker.onChange(() => this.render());
    for (const evt of VAULT_EVENTS) {
      this.registerEvent(this.app.vault.on(evt, () => this.recount()));
    }
    this.render();
    void this.countVocab();
  }
  async onClose() {
    var _a, _b;
    (_a = this.unsubscribe) == null ? void 0 : _a.call(this);
    (_b = this.closeYearMenu) == null ? void 0 : _b.call(this);
  }
  // Data
  // Count every `> [!vocab]` card in the vault (including cards without a meaning), following the defined card format
  async countVocab() {
    this.vocabCount = await this.cardRepository.countVocabCards();
    this.render();
  }
  // Render
  render() {
    const root = this.contentEl;
    const { days } = this.tracker.data;
    root.empty();
    root.addClass("vf-stats");
    renderHeatmap(root.createDiv("vf-stats-card"), {
      days,
      year: this.year,
      onYearChange: (year) => {
        this.year = year;
        this.render();
      },
      setCloseMenuHandler: (close) => this.closeYearMenu = close
    });
    const row = root.createDiv("vf-stats-row");
    renderSummary(row.createDiv("vf-stats-summary"), days, this.vocabCount);
    renderModeShare(row.createDiv("vf-stats-card vf-stats-share"), days);
    renderModeTime(root.createDiv("vf-stats-card"), {
      days,
      rangeIndex: this.rangeIndex,
      year: this.year,
      onRangeChange: (index) => {
        this.rangeIndex = index;
        this.render();
      }
    });
  }
};

// src/Features/Stats/Controller/StatsController.ts
var StatsController = class {
  constructor(plugin, tracker) {
    this.plugin = plugin;
    this.tracker = tracker;
  }
  register() {
    this.plugin.registerView(STATS_VIEW_TYPE, (leaf) => new StatsView(leaf, this.tracker));
    this.plugin.addRibbonIcon(PROGRESSION_ICON, STATS_TITLE, () => this.openStats());
    this.plugin.addCommand({
      id: "open-study-stats",
      name: "Xem ho\u1EA1t \u0111\u1ED9ng h\u1ECDc t\u1EADp",
      callback: () => this.openStats()
    });
  }
  // Open the "Hoạt động học tập" tab (switch to it if already open)
  async openStats() {
    const { workspace } = this.plugin.app;
    const existing = workspace.getLeavesOfType(STATS_VIEW_TYPE)[0];
    if (existing) {
      workspace.setActiveLeaf(existing, {
        focus: true
      });
      await existing.loadIfDeferred();
      return;
    }
    await workspace.getLeaf("tab").setViewState({
      type: STATS_VIEW_TYPE,
      active: true
    });
  }
};

// src/Features/Study/Controller/StudyCommandController.ts
var import_obsidian15 = require("obsidian");

// src/Features/Study/Controller/StudyModal.ts
var import_obsidian14 = require("obsidian");

// src/Features/Pronunciation/Service/SpeechService.ts
var ENGLISH_LANG = "en-US";
var VIETNAMESE_LANG = "vi-VN";
var SPEECH_RATE = 0.9;
var LOOP_PAUSE_MS = 900;
var loopId = 0;
function stopSpeaking() {
  loopId++;
  speechSynthesis.cancel();
}
function speak(word) {
  stopSpeaking();
  speechSynthesis.speak(createUtterance(word, ENGLISH_LANG));
}
function speakLoop(english, vietnamese) {
  stopSpeaking();
  const id = loopId;
  const parts = [createUtterance(english, ENGLISH_LANG)];
  if (vietnamese) {
    parts.push(createUtterance(vietnamese, VIETNAMESE_LANG));
  }
  const play = (index) => {
    if (id !== loopId) {
      return;
    }
    if (index === parts.length) {
      window.setTimeout(() => play(0), LOOP_PAUSE_MS);
      return;
    }
    parts[index].onend = () => play(index + 1);
    parts[index].onerror = () => {
      if (id === loopId) {
        play(index + 1);
      }
    };
    speechSynthesis.speak(parts[index]);
  };
  play(0);
}
function createUtterance(text, lang) {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = lang;
  utterance.rate = SPEECH_RATE;
  return utterance;
}

// src/Features/Study/Constants/StudyConstants.ts
var SHORTCUTS = {
  flashcard: [
    ["Space", "l\u1EADt"],
    ["\u2190 \u2192", "\u0111\u1ED5i th\u1EBB"],
    ["S", "ph\xE1t \xE2m"]
  ],
  quiz: [
    ["Enter", "c\xE2u ti\u1EBFp"],
    ["S", "ph\xE1t \xE2m"]
  ],
  quizPro: [
    ["Enter", "c\xE2u ti\u1EBFp"],
    ["S", "ph\xE1t \xE2m"]
  ],
  typing: [
    ["Esc", "b\xE0i m\u1EDBi"],
    ["Tab", "ph\xE1t \xE2m"]
  ],
  typingPro: [
    ["Enter", "c\xE2u ti\u1EBFp"],
    ["Esc", "b\xE0i m\u1EDBi"],
    ["Tab", "ph\xE1t \xE2m"]
  ],
  check: [
    ["Tab", "g\u1EE3i \xFD"],
    ["Enter", "t\u1EEB ti\u1EBFp"]
  ],
  dictation: [
    ["Tab", "g\u1EE3i \xFD"],
    ["Enter", "t\u1EEB ti\u1EBFp"]
  ],
  shooter: [],
  match: []
};
var AUTO_SPEAK_MODES = ["typing", "typingPro", "quiz", "quizPro"];
var WIDE_MODES = ["typing", "typingPro", "check", "quizPro", "shooter", "match"];
var STUDY_KEYS = [
  " ",
  "Enter",
  "1",
  "2",
  "3",
  "4",
  "5",
  "6",
  "7",
  "8",
  "s",
  "ArrowUp",
  "ArrowDown",
  "ArrowLeft",
  "ArrowRight"
];
var OPTION_LETTERS = ["A", "B", "C", "D"];
var OPTION_COUNT = 4;
var MIN_QUIZ_CARDS = 2;
var EXTEND_PATH_SELECTOR = ".vf-extend-path";
var EXTEND_INPUT_DEBOUNCE_MS = 200;

// src/Features/Study/Modes/Shooter/ShooterConstants.ts
var SHOOTER_SPEED_MIN = 1;
var SHOOTER_SPEED_MAX = 3;
var SHOOTER_SPEED_STEP = 0.1;
var SHOOTER_SPEED_DEFAULT = 1.8;

// src/Features/Study/Repository/StudyPreferenceRepository.ts
var AUTO_SPEAK_KEY = "vocab-flashcard-auto-speak";
var SHOOTER_KEYS = {
  lives: "vocab-flashcard-shooter-lives",
  showWord: "vocab-flashcard-shooter-show-word"
};
var SHOOTER_SPEED_KEY = "vocab-flashcard-shooter-speed";
var StudyPreferenceRepository = class {
  constructor(app) {
    this.app = app;
  }
  // Tự đọc (off by default)
  isAutoSpeak() {
    return this.app.loadLocalStorage(AUTO_SPEAK_KEY) === true;
  }
  saveAutoSpeak(on) {
    this.app.saveLocalStorage(AUTO_SPEAK_KEY, on);
  }
  // Shooter (on by default)
  isShooterSettingOn(key) {
    return this.app.loadLocalStorage(SHOOTER_KEYS[key]) !== false;
  }
  saveShooterSetting(key, on) {
    this.app.saveLocalStorage(SHOOTER_KEYS[key], on);
  }
  getShooterSpeed() {
    const saved = this.app.loadLocalStorage(SHOOTER_SPEED_KEY);
    if (typeof saved === "number" && saved >= SHOOTER_SPEED_MIN && saved <= SHOOTER_SPEED_MAX) {
      return saved;
    }
    return SHOOTER_SPEED_DEFAULT;
  }
  saveShooterSpeed(speed) {
    this.app.saveLocalStorage(SHOOTER_SPEED_KEY, speed);
  }
};

// src/Features/Study/View/CardRenderer.ts
var import_obsidian7 = require("obsidian");

// src/Features/Vocab/Service/CardContentService.ts
var MASK_PART_MIN_LENGTH = 4;
var MASK_MAX_LENGTH = 8;
var MASK_CHAR = "\uFF3F";
function cardExamples(card) {
  var _a, _b;
  const examples = [];
  const lines = card.body.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const en = stripMarkdown((_b = (_a = lines[i].trim().match(EXAMPLE_RE)) == null ? void 0 : _a[1]) != null ? _b : "");
    if (!en) {
      continue;
    }
    const vi = [];
    while (i + 1 < lines.length && isTranslationLine(lines[i + 1])) {
      i++;
      vi.push(lines[i].trim().replace(/^>[ \t]?/, ""));
    }
    examples.push({
      en,
      vi: stripMarkdown(vi.join(" "))
    });
  }
  return examples;
}
function maskWord(markdown, word) {
  const parts = [word, ...word.split(/\s+/).filter((part) => part.length >= MASK_PART_MIN_LENGTH)];
  let masked = markdown;
  for (const part of parts) {
    masked = masked.replace(
      new RegExp(escapeRegExp(part), "gi"),
      (found) => MASK_CHAR.repeat(Math.min(found.length, MASK_MAX_LENGTH))
    );
  }
  return masked;
}
function isTranslationLine(line) {
  const trimmed = line.trim();
  return /^>/.test(trimmed) && !EXAMPLE_RE.test(trimmed);
}

// src/Features/Pronunciation/Repository/DictionaryApiRepository.ts
var import_obsidian5 = require("obsidian");
var DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/";
async function fetchPronunciation(word) {
  var _a, _b, _c, _d, _e;
  try {
    const response = await (0, import_obsidian5.requestUrl)({
      url: `${DICTIONARY_API_URL}${encodeURIComponent(word)}`,
      throw: false
    });
    if (response.status !== 200) {
      return {};
    }
    const entry = (_a = response.json) == null ? void 0 : _a[0];
    const ipa = (entry == null ? void 0 : entry.phonetic) || ((_c = (_b = entry == null ? void 0 : entry.phonetics) == null ? void 0 : _b.find((phonetic) => phonetic.text)) == null ? void 0 : _c.text);
    return {
      ipa,
      pos: (_e = (_d = entry == null ? void 0 : entry.meanings) == null ? void 0 : _d[0]) == null ? void 0 : _e.partOfSpeech
    };
  } catch (e) {
    return {};
  }
}

// src/Features/Pronunciation/Service/PronunciationService.ts
var cache = /* @__PURE__ */ new Map();
function lookupPronunciation(word) {
  const key = word.toLowerCase();
  let result = cache.get(key);
  if (!result) {
    result = fetchPronunciation(key);
    cache.set(key, result);
  }
  return result;
}
function toShortPos(pos) {
  var _a;
  if (!pos) {
    return void 0;
  }
  return (_a = POS_SHORT_NAMES[pos]) != null ? _a : pos;
}

// src/Features/Study/Repository/VaultImageRepository.ts
var import_obsidian6 = require("obsidian");

// src/Common/Utils/PathUtils.ts
function parentFolder(path) {
  const lastSlash = path.lastIndexOf("/");
  if (lastSlash < 0) {
    return "";
  }
  return path.slice(0, lastSlash);
}
function resolveRelativePath(folder, link) {
  const parts = folder.split("/").filter((part) => part !== "");
  for (const part of link.split("/")) {
    if (part === "" || part === ".") {
      continue;
    }
    if (part === "..") {
      parts.pop();
    } else {
      parts.push(part);
    }
  }
  return parts.join("/");
}

// src/Features/Study/Repository/VaultImageRepository.ts
var VaultImageRepository = class {
  constructor(app) {
    this.app = app;
  }
  // Displayable image path of the card (null if the card has no image or the file is not found)
  resolveImageUrl(card) {
    if (!card.image) {
      return null;
    }
    const file = this.findImageFile(card.image, card.sourcePath);
    if (!file) {
      return null;
    }
    return this.app.vault.getResourcePath(file);
  }
  // Markdown links are relative to the note (`../assets/a.webp`), wiki links are a file name
  findImageFile(link, sourcePath) {
    const relativePath = resolveRelativePath(parentFolder(sourcePath), link);
    const relativeFile = this.app.vault.getAbstractFileByPath(relativePath);
    if (relativeFile instanceof import_obsidian6.TFile) {
      return relativeFile;
    }
    return this.app.metadataCache.getFirstLinkpathDest(link, sourcePath);
  }
};

// src/Features/Study/View/CardRenderer.ts
var CardRenderer = class {
  constructor(app, component) {
    this.app = app;
    this.component = component;
    this.imageRepository = new VaultImageRepository(app);
  }
  // Pronunciation
  renderSpeaker(parent, word) {
    const button = parent.createEl("button", {
      cls: "vf-speak clickable-icon",
      attr: {
        "aria-label": "Ph\xE1t \xE2m (S)"
      }
    });
    (0, import_obsidian7.setIcon)(button, "volume-2");
    button.onclick = (evt) => {
      evt.stopPropagation();
      speak(word);
    };
  }
  // Part of speech + IPA from the note; looked up in the online dictionary if missing
  renderPronunciation(parent, card) {
    const row = parent.createDiv("vf-pron");
    const posEl = row.createSpan("vf-pos");
    const ipaEl = row.createSpan("vf-ipa");
    const fill = (pos, ipa) => {
      posEl.setText(pos != null ? pos : "");
      posEl.toggle(!!pos);
      ipaEl.setText(ipa != null ? ipa : "");
      ipaEl.toggle(!!ipa);
    };
    fill(card.pos, card.ipa);
    if (card.reading) {
      parent.createDiv({
        cls: "vf-reading",
        text: card.reading
      });
    }
    if (!card.pos || !card.ipa) {
      lookupPronunciation(card.word).then(
        (found) => {
          var _a, _b;
          return fill((_a = card.pos) != null ? _a : toShortPos(found.pos), (_b = card.ipa) != null ? _b : found.ipa);
        }
      );
    }
  }
  // Card content
  // Image + full meaning
  renderAnswer(card, el) {
    this.renderImage(card, el);
    this.renderBody(card, el);
  }
  // Clue that does not reveal the answer: part of speech, image, meaning (English word masked in examples)
  renderClue(card, el) {
    if (card.pos) {
      el.createDiv({
        cls: "vf-pos vf-check-pos",
        text: card.pos
      });
    }
    this.renderImage(card, el);
    this.renderBody(
      {
        ...card,
        body: maskWord(card.body, card.word)
      },
      el
    );
  }
  // Card like the multi-column block in the note: image on the left, word + meaning on the right
  renderNoteCard(card, parent) {
    const cardEl = parent.createDiv("vf-note-card");
    if (card.image) {
      this.renderImage(card, cardEl.createDiv("vf-note-card-image"));
    } else {
      cardEl.addClass("is-text-only");
    }
    const textEl = cardEl.createDiv("vf-note-card-text");
    textEl.createDiv({
      cls: "vf-note-card-word",
      text: card.word
    });
    this.renderBody(card, textEl);
  }
  renderImage(card, el) {
    const src = this.imageUrl(card);
    if (src) {
      el.createEl("img", {
        cls: "vf-image",
        attr: {
          src
        }
      });
    }
  }
  renderBody(card, el) {
    if (!card.body) {
      return;
    }
    import_obsidian7.MarkdownRenderer.render(this.app, card.body, el.createDiv("vf-markdown"), card.sourcePath, this.component);
  }
  // Displayable image path of the card
  imageUrl(card) {
    return this.imageRepository.resolveImageUrl(card);
  }
};

// src/Features/Study/View/TopBarView.ts
var import_obsidian8 = require("obsidian");

// src/Features/Study/View/ModePickerView.ts
var ModePickerView = class {
  constructor(parent, options) {
    this.options = options;
    this.menuEl = null;
    this.onOutsideClick = (evt) => {
      if (!this.pickerEl.contains(evt.target)) {
        this.close();
      }
    };
    this.pickerEl = parent.createDiv("vf-mode-picker");
    this.buttonEl = this.pickerEl.createEl("button", {
      cls: "vf-mode-button"
    });
    this.buttonEl.onclick = () => this.toggle();
  }
  get isOpen() {
    return this.menuEl !== null;
  }
  // Redraw the button for the current mode
  showMode(mode) {
    renderPickerButton(this.buttonEl, MODES[mode].icon, MODES[mode].label);
  }
  close() {
    const menu = this.menuEl;
    if (!menu) {
      return;
    }
    this.menuEl = null;
    this.buttonEl.removeClass("is-open");
    document.removeEventListener("mousedown", this.onOutsideClick, true);
    removeMenuAnimated(menu);
    this.options.onClosed();
  }
  // Remove global listeners when the modal closes
  destroy() {
    document.removeEventListener("mousedown", this.onOutsideClick, true);
  }
  // Internals
  toggle() {
    if (this.menuEl) {
      this.close();
    } else {
      this.open();
    }
  }
  open() {
    const menu = this.pickerEl.createDiv("vf-mode-menu");
    this.menuEl = menu;
    this.buttonEl.addClass("is-open");
    menu.addEventListener("mousedown", (evt) => evt.preventDefault());
    const activeMode = this.options.getActiveMode();
    for (const [mode, info] of Object.entries(MODES)) {
      const item = createMenuItem(menu, info.icon, info.label, mode === activeMode);
      item.onclick = () => {
        this.close();
        if (mode !== this.options.getActiveMode()) {
          this.options.onSelect(mode);
        }
      };
    }
    document.addEventListener("mousedown", this.onOutsideClick, true);
  }
};

// src/Features/Study/View/TopBarView.ts
var TopBarView = class {
  constructor(parent, options) {
    this.options = options;
    this.topBarEl = parent.createDiv("vf-topbar");
    this.modePicker = new ModePickerView(this.topBarEl, options);
    this.autoSpeakOn = options.autoSpeak;
    this.autoSpeakEl = this.topBarEl.createEl("button", {
      cls: "vf-autospeak"
    });
    this.autoSpeakEl.addEventListener("mousedown", (evt) => evt.preventDefault());
    this.autoSpeakEl.onclick = () => this.toggleAutoSpeak();
    this.renderAutoSpeak();
    this.shortcutsEl = this.topBarEl.createDiv("vf-shortcuts");
  }
  // State
  get isAutoSpeak() {
    return this.autoSpeakOn;
  }
  get isMenuOpen() {
    return this.modePicker.isOpen;
  }
  closeMenu() {
    this.modePicker.close();
  }
  destroy() {
    this.modePicker.destroy();
  }
  // Display
  // Mode picker screen: hide the mode menu and shortcut hints, only reserve space for the X button
  showHome() {
    this.topBarEl.addClass("is-home");
  }
  showMode(mode) {
    this.topBarEl.removeClass("is-home");
    this.modePicker.showMode(mode);
    this.autoSpeakEl.toggle(AUTO_SPEAK_MODES.includes(mode));
    this.renderShortcuts(mode);
  }
  renderShortcuts(mode) {
    this.shortcutsEl.empty();
    for (const [key, label] of SHORTCUTS[mode]) {
      const item = this.shortcutsEl.createSpan("vf-shortcut");
      item.createEl("kbd", {
        text: key
      });
      item.appendText(label);
    }
  }
  // Auto-read
  toggleAutoSpeak() {
    this.autoSpeakOn = !this.autoSpeakOn;
    this.options.onAutoSpeakChange(this.autoSpeakOn);
    this.renderAutoSpeak();
  }
  renderAutoSpeak() {
    const button = this.autoSpeakEl;
    const on = this.autoSpeakOn;
    button.empty();
    button.toggleClass("is-on", on);
    button.setAttr("aria-pressed", String(on));
    let ariaLabel = "B\u1EA5m \u0111\u1EC3 t\u1EF1 \u0111\u1ECDc t\u1EEB";
    let icon = "volume-x";
    if (on) {
      ariaLabel = "\u0110ang t\u1EF1 \u0111\u1ECDc t\u1EEB, b\u1EA5m \u0111\u1EC3 t\u1EAFt";
      icon = "volume-2";
    }
    button.setAttr("aria-label", ariaLabel);
    (0, import_obsidian8.setIcon)(button.createSpan("vf-autospeak-icon"), icon);
    button.createSpan({
      cls: "vf-autospeak-label",
      text: "T\u1EF1 \u0111\u1ECDc"
    });
    button.createSpan("vf-autospeak-switch");
  }
};

// src/Features/Study/View/HomeView.ts
var import_obsidian9 = require("obsidian");
function renderHome(parent, options) {
  const home = parent.createDiv("vf-home vf-enter");
  home.createDiv({
    cls: "vf-home-title",
    text: "Ch\u1ECDn ch\u1EBF \u0111\u1ED9 h\u1ECDc"
  });
  const countEl = home.createDiv("vf-home-subtitle");
  const gridEl = home.createDiv("vf-home-grid");
  options.modes.forEach((mode, i) => {
    renderModeItem(gridEl, mode, i + 1).onclick = () => options.onPick(mode);
  });
  if (options.extend) {
    renderExtendPanel(home, options.extend);
  }
  return {
    countEl,
    gridEl
  };
}
function renderModeItem(grid, mode, shortcut) {
  const { label, icon, desc } = MODES[mode];
  const item = grid.createDiv("vf-home-item");
  const head = item.createDiv("vf-home-item-head");
  (0, import_obsidian9.setIcon)(head.createSpan("vf-home-item-icon"), icon);
  head.createEl("kbd", {
    text: String(shortcut)
  });
  item.createDiv({
    cls: "vf-home-item-label",
    text: label
  });
  item.createDiv({
    cls: "vf-home-item-desc",
    text: desc
  });
  return item;
}
function renderExtendPanel(home, options) {
  const box = home.createDiv("vf-extend");
  const toggle = box.createEl("label", {
    cls: "vf-extend-toggle"
  });
  const checkbox = toggle.createEl("input", {
    type: "checkbox"
  });
  checkbox.checked = options.isOn;
  toggle.createSpan({
    cls: "vf-extend-label",
    text: "M\u1EDF r\u1ED9ng"
  });
  toggle.createSpan({
    cls: "vf-extend-sub",
    text: "h\u1ECDc c\u1EA3 th\u01B0 m\u1EE5c thay v\xEC ch\u1EC9 note n\xE0y"
  });
  const field = box.createDiv("vf-extend-field");
  field.toggle(options.isOn);
  const row = field.createDiv("vf-extend-row");
  (0, import_obsidian9.setIcon)(row.createSpan("vf-extend-icon"), "folder-open");
  const input = row.createEl("input", {
    type: "text",
    cls: "vf-extend-path",
    attr: {
      spellcheck: "false",
      placeholder: "(c\u1EA3 vault)"
    }
  });
  input.value = options.path;
  checkbox.onchange = () => {
    const on = checkbox.checked;
    options.onToggle(on);
    field.toggle(on);
    if (on) {
      input.focus();
    }
    options.onApply();
  };
  let timer = null;
  input.addEventListener("input", () => {
    options.onPathChange(input.value);
    if (timer !== null) {
      window.clearTimeout(timer);
    }
    timer = window.setTimeout(() => options.onApply(), EXTEND_INPUT_DEBOUNCE_MS);
  });
}

// src/Features/Study/View/ResultView.ts
function renderResults(parent, options) {
  const { total, wrong } = options;
  const score = total - wrong.length;
  const done = parent.createDiv("vf-done vf-enter");
  done.createDiv({
    cls: "vf-done-title",
    text: `${score} / ${total}`
  });
  const actions = done.createDiv("vf-done-actions");
  let retryAllCls = "mod-cta";
  if (wrong.length) {
    retryAllCls = "";
  }
  actions.createEl("button", {
    text: "L\xE0m l\u1EA1i t\u1EA5t c\u1EA3",
    cls: retryAllCls
  }).onclick = () => options.onRetryAll();
  if (!wrong.length) {
    return;
  }
  actions.createEl("button", {
    text: options.retryWrongLabel,
    cls: "mod-cta"
  }).onclick = () => options.onRetryWrong();
  const list = done.createDiv("vf-wrong-list");
  for (const card of wrong) {
    options.renderNoteCard(card, list);
  }
}
function renderFlashcardDone(parent, options) {
  const done = parent.createDiv("vf-done vf-enter");
  done.createDiv({
    cls: "vf-done-title",
    text: "Ho\xE0n th\xE0nh!"
  });
  done.createDiv({
    cls: "vf-done-text",
    text: `B\u1EA1n \u0111\xE3 xem h\u1EBFt ${options.total} th\u1EBB.`
  });
  const actions = done.createDiv("vf-done-actions");
  actions.createEl("button", {
    text: "H\u1ECDc l\u1EA1i"
  }).onclick = () => options.onRestart();
  actions.createEl("button", {
    text: "L\xE0m tr\u1EAFc nghi\u1EC7m",
    cls: "mod-cta"
  }).onclick = () => options.onQuiz();
}
function renderMessage(parent, text) {
  parent.empty();
  parent.createDiv({
    cls: "vf-done",
    text
  });
}

// src/Features/Study/View/ModalCloseButton.ts
var import_obsidian10 = require("obsidian");
function replaceCloseButton(modalEl, onClick) {
  const native = modalEl.querySelector(":scope > .modal-header-button, :scope > .modal-close-button");
  if (native) {
    const button2 = native.cloneNode(true);
    native.replaceWith(button2);
    button2.addEventListener("click", onClick);
    return;
  }
  const button = modalEl.createDiv({
    cls: "vf-close clickable-icon",
    attr: {
      "aria-label": "\u0110\xF3ng"
    }
  });
  (0, import_obsidian10.setIcon)(button, "x");
  button.addEventListener("click", onClick);
}

// src/Features/Study/Modes/Flashcard/FlashcardMode.ts
var FlashcardMode = class {
  constructor(context2, cards) {
    this.context = context2;
    this.cards = cards;
    this.index = 0;
  }
  start() {
    this.index = 0;
    this.show();
  }
  // Card display
  show() {
    const { bodyEl, renderer } = this.context;
    bodyEl.empty();
    const card = this.cards[this.index];
    if (!card) {
      this.showDone();
      return;
    }
    const scene = bodyEl.createDiv("vf-scene vf-enter");
    const flipper = scene.createDiv("vf-flip");
    const front = flipper.createDiv("vf-face vf-face-front");
    renderer.renderSpeaker(front, card.word);
    const center = front.createDiv("vf-front-center");
    center.createDiv({
      cls: "vf-word",
      text: card.word
    });
    renderer.renderPronunciation(center, card);
    const back = flipper.createDiv("vf-face vf-face-back");
    renderer.renderSpeaker(back, card.word);
    back.createDiv({
      cls: "vf-back-word",
      text: card.word
    });
    renderer.renderAnswer(card, back.createDiv("vf-back-content"));
    let flipped = false;
    const flip = (axis) => {
      if (!flipped) {
        flipper.dataset.axis = axis;
      }
      flipped = !flipped;
      flipper.toggleClass("is-flipped", flipped);
    };
    scene.onclick = (evt) => {
      if (!evt.target.closest(".vf-speak, a")) {
        flip("y");
      }
    };
    this.context.setKeyHandler((key) => {
      if (key === " " || key === "Enter") {
        flip("y");
      } else if (key === "ArrowUp" || key === "ArrowDown") {
        flip("x");
      } else if (key === "ArrowLeft") {
        this.go(-1);
      } else if (key === "ArrowRight") {
        this.go(1);
      } else if (key === "s") {
        speak(card.word);
      }
    });
  }
  go(step) {
    if (this.index + step < 0) {
      return;
    }
    this.index += step;
    this.show();
  }
  // Finish
  showDone() {
    this.context.endTracking();
    this.context.setKeyHandler((key) => {
      if (key === "Enter") {
        this.context.switchMode("flashcard");
      }
    });
    renderFlashcardDone(this.context.bodyEl, {
      total: this.cards.length,
      onRestart: () => this.context.switchMode("flashcard"),
      onQuiz: () => this.context.switchMode("quiz")
    });
  }
};

// src/Common/Utils/ArrayUtils.ts
function shuffle(items) {
  const result = [...items];
  for (let i = result.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [result[i], result[j]] = [result[j], result[i]];
  }
  return result;
}

// src/Features/Study/Service/QuestionService.ts
function buildQuestion(card, pool) {
  const distractors = shuffle(pool.filter((candidate) => isValidDistractor(candidate, card)));
  const options = [card];
  for (const candidate of distractors) {
    if (options.length >= OPTION_COUNT) {
      break;
    }
    if (options.some((option) => option.short === candidate.short || option.word === candidate.word)) {
      continue;
    }
    options.push(candidate);
  }
  return {
    card,
    askWord: Math.random() < 0.5,
    options: shuffle(options)
  };
}
function isValidDistractor(candidate, card) {
  return candidate !== card && !!candidate.short && candidate.word.toLowerCase() !== card.word.toLowerCase() && candidate.short !== card.short;
}

// src/Features/Study/Modes/Quiz/QuizOptions.ts
function createOptionButtons(container, options, getText) {
  return options.map((option, i) => {
    const button = container.createEl("button", {
      cls: "vf-option"
    });
    button.createSpan({
      cls: "vf-option-key",
      text: OPTION_LETTERS[i]
    });
    button.createSpan({
      cls: "vf-option-text",
      text: getText(option)
    });
    return button;
  });
}
function markAnswer(buttons, question, chosenIndex) {
  const correct = question.options[chosenIndex] === question.card;
  buttons[question.options.indexOf(question.card)].addClass("is-correct");
  if (!correct) {
    buttons[chosenIndex].addClass("is-wrong");
  }
  buttons.forEach((button) => button.disabled = true);
  return correct;
}
function createNextButton(parent) {
  const footer = parent.createDiv("vf-quiz-footer");
  const nextButton = footer.createEl("button", {
    cls: "mod-cta",
    text: "C\xE2u ti\u1EBFp"
  });
  nextButton.hide();
  return nextButton;
}

// src/Features/Study/Modes/Quiz/QuizMode.ts
var QuizMode = class _QuizMode {
  constructor(context2, cards) {
    this.context = context2;
    this.cards = cards;
    this.questions = [];
    this.wrong = [];
    this.index = 0;
  }
  start() {
    this.questions = this.cards.map((card) => buildQuestion(card, this.context.getCards()));
    this.wrong = [];
    this.index = 0;
    this.show();
  }
  show() {
    const { bodyEl, renderer } = this.context;
    bodyEl.empty();
    const question = this.questions[this.index];
    if (!question) {
      this.finish();
      return;
    }
    const { card, askWord } = question;
    let answered = false;
    const promptEl = bodyEl.createDiv("vf-question vf-enter");
    if (askWord) {
      renderer.renderSpeaker(promptEl, card.word);
      promptEl.createDiv({
        cls: "vf-word",
        text: card.word
      });
      renderer.renderPronunciation(promptEl, card);
    } else {
      promptEl.createDiv({
        cls: "vf-meaning",
        text: card.short
      });
    }
    const revealEl = promptEl.createDiv("vf-reveal");
    const optionsEl = bodyEl.createDiv("vf-options");
    const buttons = createOptionButtons(optionsEl, question.options, (option) => {
      if (askWord) {
        return option.short;
      }
      return option.word;
    });
    const nextButton = createNextButton(bodyEl);
    const choose = (i) => {
      if (answered || !question.options[i]) {
        return;
      }
      answered = true;
      const correct = markAnswer(buttons, question, i);
      if (correct && this.context.isAutoSpeak()) {
        speak(card.word);
      }
      if (!correct) {
        this.wrong.push(card);
      }
      this.renderReveal(question, promptEl, revealEl);
      nextButton.show();
    };
    const next = () => {
      if (!answered) {
        return;
      }
      this.index++;
      this.show();
    };
    buttons.forEach((button, i) => button.onclick = () => choose(i));
    nextButton.onclick = next;
    this.context.setKeyHandler((key) => {
      if (key === "Enter") {
        next();
      } else if (key === "s") {
        if (askWord || answered) {
          speak(card.word);
        }
      }
    });
  }
  // Options: left column has only the image, right column has word + IPA + explanation
  renderReveal(question, promptEl, revealEl) {
    const { renderer } = this.context;
    const { card } = question;
    const contentEl = revealEl.createDiv("vf-reveal-content");
    renderer.renderImage(card, contentEl.createDiv("vf-reveal-media"));
    const textEl = contentEl.createDiv("vf-reveal-text");
    if (!question.askWord) {
      renderer.renderSpeaker(promptEl, card.word);
      const headEl = textEl.createDiv("vf-reveal-head");
      headEl.createDiv({
        cls: "vf-word",
        text: card.word
      });
      renderer.renderPronunciation(headEl, card);
    }
    renderer.renderBody(card, textEl);
  }
  finish() {
    const wrong = this.wrong;
    this.context.showResults({
      total: this.questions.length,
      wrong,
      mode: "quiz",
      retryWrong: () => new _QuizMode(this.context, shuffle(wrong)).start(),
      retryWrongLabel: "L\xE0m l\u1EA1i c\xE2u sai"
    });
  }
};

// src/Features/Study/Modes/QuizPro/QuizProMode.ts
var QuizProMode = class _QuizProMode {
  constructor(context2, cards) {
    this.context = context2;
    this.cards = cards;
    this.questions = [];
    this.wrong = [];
    this.index = 0;
  }
  start() {
    this.questions = this.cards.map((card) => ({
      ...buildQuestion(card, this.context.getCards()),
      askWord: false
    }));
    this.wrong = [];
    this.index = 0;
    this.show();
  }
  show() {
    const { bodyEl, renderer } = this.context;
    bodyEl.empty();
    const question = this.questions[this.index];
    if (!question) {
      this.finish();
      return;
    }
    const { card } = question;
    let answered = false;
    const layout = bodyEl.createDiv("vf-check-layout vf-enter");
    const side = layout.createDiv("vf-type-side");
    renderer.renderClue(card, side.createDiv("vf-type-card"));
    const main = layout.createDiv("vf-pro-main");
    const optionsEl = main.createDiv("vf-options vf-options-vertical");
    const buttons = createOptionButtons(optionsEl, question.options, (option) => option.word);
    const nextButton = createNextButton(main);
    const choose = (i) => {
      if (answered) {
        return;
      }
      answered = true;
      const correct = markAnswer(buttons, question, i);
      if (correct && this.context.isAutoSpeak()) {
        speak(card.word);
      }
      if (!correct) {
        this.wrong.push(card);
      }
      this.renderRevealedCard(card, side);
      nextButton.show();
    };
    const next = () => {
      if (!answered) {
        return;
      }
      this.index++;
      this.show();
    };
    buttons.forEach((button, i) => button.onclick = () => choose(i));
    nextButton.onclick = next;
    this.context.setKeyHandler((key) => {
      if (key === "Enter") {
        next();
      } else if (key === "s" && answered) {
        speak(card.word);
      }
    });
  }
  // After choosing, the left card shows everything: word, pronunciation, unmasked meaning
  renderRevealedCard(card, side) {
    const { renderer } = this.context;
    side.empty();
    const cardEl = side.createDiv("vf-type-card");
    const headEl = cardEl.createDiv("vf-type-card-head");
    headEl.createDiv({
      cls: "vf-type-card-word",
      text: card.word
    });
    renderer.renderSpeaker(headEl, card.word);
    renderer.renderPronunciation(headEl, card);
    renderer.renderAnswer(card, cardEl.createDiv("vf-type-card-content"));
  }
  finish() {
    const wrong = this.wrong;
    this.context.showResults({
      total: this.questions.length,
      wrong,
      mode: "quizPro",
      retryWrong: () => new _QuizProMode(this.context, shuffle(wrong)).start(),
      retryWrongLabel: "L\xE0m l\u1EA1i c\xE2u sai"
    });
  }
};

// src/Features/Study/Modes/Check/CheckTest.ts
var import_obsidian11 = require("obsidian");

// src/Common/Utils/DomUtils.ts
function restartAnimation(el, cls) {
  el.removeClass(cls);
  void el.offsetWidth;
  el.addClass(cls);
}
function findVocabCallouts(el) {
  if (el.matches(VOCAB_CALLOUT_SELECTOR)) {
    return [el];
  }
  return Array.from(el.querySelectorAll(VOCAB_CALLOUT_SELECTOR));
}
function createTypingInput(parent) {
  return parent.createEl("input", {
    cls: "vf-type-input",
    // type=password makes the OS disable the Vietnamese input method in this field
    type: "password",
    attr: {
      autocomplete: "off",
      autocapitalize: "off",
      spellcheck: "false"
    }
  });
}
function keepInputFocused(input, getInput, isStopped, ignoreSelector) {
  input.addEventListener("blur", () => {
    window.setTimeout(() => {
      const current = getInput();
      const active = document.activeElement;
      if (isStopped() || !current.isConnected || (active == null ? void 0 : active.closest(ignoreSelector))) {
        return;
      }
      current.focus();
    });
  });
}
function focusInputOnMouseDown(area, getInput, allowLinks) {
  area.addEventListener("mousedown", (evt) => {
    const isLink = allowLinks && !!evt.target.closest("a");
    if (!isLink) {
      evt.preventDefault();
    }
    getInput().focus();
  });
}

// src/Features/Study/Modes/Check/CheckTest.ts
var MIN_SLOT_FONT_PX = 12;
var CheckTest = class {
  constructor(root, cards, options) {
    this.root = root;
    this.cards = cards;
    this.options = options;
    this.queue = [];
    this.index = 0;
    this.typed = "";
    // Which positions in `typed` were filled by hints
    this.hinted = [];
    this.usedHint = false;
    this.state = "typing";
    this.wrong = [];
    this.finished = false;
    this.resizeObserver = null;
    // Character just handled by keydown; an input event repeating it is ignored (avoids typing 1 as 2)
    this.keydownChar = null;
    this.sideEl = null;
  }
  // Lifecycle
  start() {
    this.queue = this.cards;
    this.index = 0;
    this.wrong = [];
    this.finished = false;
    this.render();
    this.showCard();
  }
  destroy() {
    var _a;
    (_a = this.resizeObserver) == null ? void 0 : _a.disconnect();
    this.resizeObserver = null;
  }
  focus() {
    var _a;
    if (!this.finished) {
      (_a = this.inputEl) == null ? void 0 : _a.focus();
    }
  }
  get card() {
    return this.queue[this.index];
  }
  get isDictation() {
    return !this.options.renderClue;
  }
  // UI
  render() {
    var _a;
    this.root.empty();
    this.wrapEl = this.root.createDiv("vf-check");
    let main;
    if (this.options.renderClue) {
      const layout = this.wrapEl.createDiv("vf-check-layout");
      this.sideEl = layout.createDiv("vf-type-side");
      main = layout.createDiv("vf-check-main");
    } else {
      this.sideEl = null;
      main = this.wrapEl.createDiv("vf-check-main vf-dictation");
      const listenButton = main.createEl("button", {
        cls: "vf-listen",
        attr: {
          "aria-label": "Nghe"
        }
      });
      (0, import_obsidian11.setIcon)(listenButton, "headphones");
      listenButton.onclick = () => speak(this.card.word);
    }
    this.slotsEl = main.createDiv("vf-slots");
    (_a = this.resizeObserver) == null ? void 0 : _a.disconnect();
    this.resizeObserver = new ResizeObserver(() => this.fitSlots());
    this.resizeObserver.observe(main);
    this.answerEl = main.createDiv("vf-check-answer");
    const actions = main.createDiv("vf-check-actions");
    this.hintButton = actions.createEl("button", {
      text: "G\u1EE3i \xFD"
    });
    this.nextButton = actions.createEl("button", {
      text: "T\u1EEB ti\u1EBFp",
      cls: "mod-cta"
    });
    this.hintButton.onclick = () => this.hint();
    this.nextButton.onclick = () => this.next();
    this.inputEl = createTypingInput(this.wrapEl);
    this.inputEl.addEventListener("keydown", (evt) => this.onKey(evt));
    this.inputEl.addEventListener("input", (evt) => this.onInput(evt));
    keepInputFocused(
      this.inputEl,
      () => this.inputEl,
      () => this.finished,
      MODE_PICKER_SELECTOR
    );
    focusInputOnMouseDown(this.wrapEl, () => this.inputEl, true);
    requestAnimationFrame(() => this.inputEl.focus());
  }
  showCard() {
    this.typed = "";
    this.hinted = [];
    this.usedHint = false;
    this.state = "typing";
    if (this.sideEl && this.options.renderClue) {
      this.sideEl.empty();
      this.options.renderClue(this.card, this.sideEl.createDiv("vf-type-card"));
    }
    this.answerEl.empty();
    this.wrapEl.removeClass("is-correct", "is-wrong");
    this.renderSlots();
    this.fitSlots();
    this.updateButtons();
  }
  // Shrink the font size of the cells when the widest word group overflows the available width
  fitSlots() {
    this.slotsEl.style.fontSize = "";
    const available = this.slotsEl.clientWidth;
    if (available <= 0) {
      return;
    }
    let widest = 0;
    this.slotsEl.findAll(".vf-slot-word").forEach((wordEl) => {
      widest = Math.max(widest, wordEl.scrollWidth);
    });
    if (widest <= available) {
      return;
    }
    const baseSize = parseFloat(getComputedStyle(this.slotsEl).fontSize);
    const fitted = Math.max(MIN_SLOT_FONT_PX, Math.floor(baseSize * available / widest));
    this.slotsEl.style.fontSize = `${fitted}px`;
  }
  // One cell per letter of the answer; spaces are left blank, showing the length and word count of the phrase
  renderSlots() {
    const word = this.card.word;
    const cursor = this.cursor();
    this.slotsEl.empty();
    let wordEl = this.slotsEl.createSpan("vf-slot-word");
    for (let i = 0; i < word.length; i++) {
      if (word[i] === " ") {
        wordEl = this.slotsEl.createSpan("vf-slot-word");
        continue;
      }
      const slot = wordEl.createSpan("vf-slot");
      const ch = this.typed[i];
      if (ch !== void 0) {
        slot.setText(ch);
      }
      slot.toggleClass("is-hinted", !!this.hinted[i]);
      slot.toggleClass("is-current", this.state === "typing" && i === cursor);
      if (this.state === "wrong" && ch !== void 0) {
        if (isSameLetter(ch, word[i])) {
          slot.addClass("is-right");
        } else {
          slot.addClass("is-off");
        }
      }
    }
  }
  // Position of the cell waiting for input (skipping spaces)
  cursor() {
    let i = this.typed.length;
    while (this.card.word[i] === " ") {
      i++;
    }
    return i;
  }
  updateButtons() {
    this.hintButton.toggle(this.state === "typing");
    this.nextButton.toggle(this.state !== "typing");
  }
  // Key handling
  onKey(evt) {
    this.keydownChar = null;
    if (this.finished) {
      return;
    }
    if (evt.isComposing || evt.keyCode === 229) {
      return;
    }
    if (evt.key === "Enter") {
      evt.preventDefault();
      if (this.state !== "typing") {
        this.next();
      } else if (this.state === "typing" && this.typed) {
        this.submit();
      }
      return;
    }
    if (evt.key === "Tab") {
      evt.preventDefault();
      this.hint();
      return;
    }
    if (evt.key === "Backspace") {
      evt.preventDefault();
      this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
      return;
    }
    if (evt.metaKey || evt.ctrlKey || evt.key.length !== 1) {
      return;
    }
    evt.preventDefault();
    this.keydownChar = evt.key;
    this.typeChar(evt.key);
  }
  // Virtual keyboards (mobile) often send keydown without `key`, so read the text from the input
  onInput(evt) {
    if (evt.isComposing) {
      return;
    }
    const text = this.inputEl.value;
    this.inputEl.value = "";
    const isDuplicate = text === this.keydownChar;
    this.keydownChar = null;
    if (isDuplicate) {
      return;
    }
    for (const ch of text) {
      this.typeChar(ch);
    }
  }
  typeChar(ch, fromHint = false) {
    if (this.state !== "typing") {
      return;
    }
    const word = this.card.word;
    if (ch === " ") {
      if (word[this.typed.length] === " ") {
        this.typed += " ";
      }
      this.renderSlots();
      return;
    }
    while (word[this.typed.length] === " ") {
      this.typed += " ";
    }
    if (this.typed.length >= word.length) {
      return;
    }
    this.hinted[this.typed.length] = fromHint;
    this.typed += ch;
    if (this.typed.length >= word.length) {
      this.submit();
      return;
    }
    this.renderSlots();
  }
  backspace(wholeWord) {
    if (this.state !== "typing" || !this.typed) {
      return;
    }
    if (wholeWord) {
      this.typed = "";
      this.hinted = [];
    } else {
      this.typed = this.typed.slice(0, -1);
      this.typed = this.typed.replace(/ +$/, "");
      this.hinted.length = this.typed.length;
    }
    this.renderSlots();
  }
  // Hint: fill the correct letter at the cursor
  hint() {
    if (this.state !== "typing") {
      return;
    }
    const ch = this.card.word[this.cursor()];
    if (ch === void 0) {
      return;
    }
    this.usedHint = true;
    this.typeChar(ch, true);
  }
  // Grading
  submit() {
    const word = this.card.word;
    const correct = this.typed.length === word.length && [...word].every((c, i) => isSameLetter(this.typed[i], c));
    if (correct) {
      this.markCorrect();
    } else {
      this.markWrong(word);
    }
  }
  markCorrect() {
    this.state = "correct";
    if (this.usedHint) {
      this.wrong.push(this.card);
    }
    this.wrapEl.addClass("is-correct");
    this.renderSlots();
    this.renderResult(false);
    this.updateButtons();
    speak(this.card.word);
  }
  markWrong(word) {
    this.state = "wrong";
    this.wrong.push(this.card);
    this.wrapEl.addClass("is-wrong");
    this.renderSlots();
    this.renderResult(true);
    this.updateButtons();
    speak(word);
  }
  // Result below the cells: the replay button, plus the answer when the word was typed wrong
  renderResult(showAnswer) {
    const card = this.card;
    this.answerEl.empty();
    if (showAnswer) {
      this.answerEl.createDiv({
        cls: "vf-check-answer-label",
        text: "\u0110\xE1p \xE1n"
      });
    }
    const row = this.answerEl.createDiv("vf-check-answer-row");
    if (showAnswer) {
      row.createDiv({
        cls: "vf-check-answer-word",
        text: card.word
      });
    }
    const speakButton = row.createEl("button", {
      cls: "vf-check-speak clickable-icon",
      attr: {
        "aria-label": "Nghe l\u1EA1i"
      }
    });
    (0, import_obsidian11.setIcon)(speakButton, "volume-2");
    speakButton.onclick = () => speak(card.word);
    if (this.isDictation && card.short) {
      this.answerEl.createDiv({
        cls: "vf-check-answer-meaning",
        text: card.short
      });
    }
  }
  next() {
    if (this.state === "typing") {
      return;
    }
    this.index++;
    if (this.index < this.queue.length) {
      this.showCard();
      return;
    }
    this.finished = true;
    this.options.onFinish(this.queue.length, this.wrong);
  }
};
function isSameLetter(a, b) {
  return a !== void 0 && a.toLowerCase() === b.toLowerCase();
}

// src/Features/Study/Modes/Typing/TypingPassageService.ts
function buildPassages(cards, variant) {
  if (variant === "examples") {
    return buildExamplePassages(cards);
  }
  return [
    {
      tokens: buildWordTokens(cards)
    }
  ];
}
function buildWordTokens(cards) {
  return shuffle(cards).flatMap((card) => tokenize(card.word, card));
}
function buildExamplePassages(cards) {
  const passages = [];
  for (const card of shuffle(cards)) {
    const examples = cardExamples(card);
    if (!examples.length) {
      passages.push({
        tokens: tokenize(card.word, card),
        caption: card.short,
        speech: card.word
      });
    }
    for (const { en, vi } of examples) {
      passages.push({
        tokens: tokenize(en, card),
        caption: vi,
        speech: en
      });
    }
  }
  return passages.filter((passage) => passage.tokens.length);
}
function tokenize(text, card) {
  return toTypingText(text).split(/\s+/).filter(Boolean).map((part) => ({
    text: part,
    card
  }));
}

// src/Features/Study/Modes/Typing/SmoothCaret.ts
var CARET_SMOOTH_MS = 30;
var MAX_FRAME_MS = 50;
var ARRIVE_THRESHOLD_PX = 0.3;
var SmoothCaret = class {
  constructor() {
    // Current drawn caret position and target; each frame moves toward the target
    this.x = 0;
    this.y = 0;
    this.targetX = 0;
    this.targetY = 0;
    this.frame = null;
    this.lastTime = 0;
    // "Chase" smoothing: each frame covers a fraction of the remaining distance.
    // Fast typing changes the target constantly but the caret still flows smoothly, without the jerkiness of CSS transitions.
    this.step = (now) => {
      const dt = Math.min(now - this.lastTime, MAX_FRAME_MS);
      this.lastTime = now;
      const k = 1 - Math.exp(-dt / CARET_SMOOTH_MS);
      this.x += (this.targetX - this.x) * k;
      this.y += (this.targetY - this.y) * k;
      const arrived = Math.abs(this.targetX - this.x) < ARRIVE_THRESHOLD_PX && Math.abs(this.targetY - this.y) < ARRIVE_THRESHOLD_PX;
      if (arrived) {
        this.x = this.targetX;
        this.y = this.targetY;
        this.frame = null;
      } else {
        this.frame = requestAnimationFrame(this.step);
      }
      this.paint();
    };
  }
  // Caret element (redrawn for each new passage)
  get element() {
    return this.el;
  }
  setElement(el) {
    this.el = el;
  }
  // snap = jump straight there (on first render / resize), otherwise slide smoothly
  moveTo(x, y, snap) {
    this.targetX = x;
    this.targetY = y;
    if (snap) {
      this.x = x;
      this.y = y;
      this.paint();
      return;
    }
    if (this.frame === null) {
      this.lastTime = performance.now();
      this.frame = requestAnimationFrame(this.step);
    }
  }
  stop() {
    if (this.frame !== null) {
      cancelAnimationFrame(this.frame);
    }
    this.frame = null;
  }
  paint() {
    this.el.style.transform = `translate3d(${this.x}px, ${this.y}px, 0)`;
  }
};

// src/Features/Study/Modes/Typing/TypingTest.ts
var IDLE_MS = 600;
var TypingTest = class {
  constructor(root, cards, options) {
    this.root = root;
    this.cards = cards;
    this.options = options;
    this.passages = [];
    this.passageIndex = 0;
    this.tokens = [];
    this.typed = [];
    // Word skipped by typing on without Space — counted as wrong even if the letters were right
    this.skipped = [];
    this.index = 0;
    this.finished = false;
    this.idleTimer = null;
    this.caret = new SmoothCaret();
    this.sideCard = null;
    this.resizeObserver = null;
    // Character just handled by keydown; an input event repeating it is ignored (avoids typing 1 as 2)
    this.keydownChar = null;
    // Sentence finished, waiting for the button / Space / Enter to move to the next one
    this.awaitingNext = false;
    // Current sentence index (Advanced typing only)
    this.progressEl = null;
    // "Câu tiếp" button shown after finishing a sentence (Advanced typing only)
    this.nextEl = null;
    this.wordEls = [];
  }
  // Lifecycle
  start() {
    this.options.onStart();
    this.passages = buildPassages(this.cards, this.options.variant);
    this.passageIndex = 0;
    this.awaitingNext = false;
    this.finished = false;
    this.sideCard = null;
    this.render();
  }
  destroy() {
    var _a;
    if (this.idleTimer !== null) {
      window.clearTimeout(this.idleTimer);
    }
    this.caret.stop();
    (_a = this.resizeObserver) == null ? void 0 : _a.disconnect();
  }
  focus() {
    var _a;
    if (!this.finished) {
      (_a = this.inputEl) == null ? void 0 : _a.focus();
    }
  }
  // Esc starts a new round (also from the finished screen)
  handleEscape() {
    this.start();
    return true;
  }
  get isExamples() {
    return this.options.variant === "examples";
  }
  get isLastToken() {
    return this.index === this.tokens.length - 1;
  }
  // UI
  render() {
    var _a;
    this.root.empty();
    this.wrapEl = this.root.createDiv("vf-type vf-enter");
    const layout = this.wrapEl.createDiv("vf-type-layout");
    this.sideEl = layout.createDiv("vf-type-side");
    this.wrapEl.toggleClass("is-sentence", this.isExamples);
    const main = layout.createDiv("vf-type-main");
    this.progressEl = null;
    if (this.isExamples) {
      this.progressEl = main.createDiv("vf-type-progress");
    }
    this.meaningEl = main.createDiv("vf-type-meaning");
    this.meaningEl.toggleClass("is-sentence", this.isExamples);
    const viewport = main.createDiv("vf-type-viewport");
    this.wordsEl = viewport.createDiv("vf-type-words");
    this.nextEl = null;
    if (this.isExamples) {
      this.nextEl = main.createDiv("vf-type-next");
    }
    this.renderInput();
    (_a = this.resizeObserver) == null ? void 0 : _a.disconnect();
    this.resizeObserver = new ResizeObserver(() => this.updateCaret(true));
    this.resizeObserver.observe(viewport);
    this.renderPassage();
  }
  renderInput() {
    this.inputEl = createTypingInput(this.wrapEl);
    this.inputEl.addEventListener("keydown", (evt) => this.onKey(evt));
    this.inputEl.addEventListener("input", (evt) => this.onInput(evt));
    keepInputFocused(
      this.inputEl,
      () => this.inputEl,
      () => this.finished,
      MODE_PICKER_SELECTOR
    );
    focusInputOnMouseDown(this.wrapEl, () => this.inputEl, true);
  }
  // Render the current passage; the left panel only changes on a different card (2 examples of the same word keep the card)
  renderPassage() {
    var _a;
    const passage = this.passages[this.passageIndex];
    this.tokens = passage.tokens;
    this.typed = this.tokens.map(() => "");
    this.skipped = this.tokens.map(() => false);
    this.index = 0;
    this.awaitingNext = false;
    this.wrapEl.removeClass("is-done");
    (_a = this.nextEl) == null ? void 0 : _a.empty();
    this.wordsEl.empty();
    this.wordEls = this.tokens.map((token) => {
      const el = this.wordsEl.createSpan("vf-tword");
      for (const ch of token.text) {
        el.createSpan({
          cls: "vf-tchar",
          text: ch
        });
      }
      return el;
    });
    this.caret.setElement(this.wordsEl.createDiv("vf-caret"));
    if (this.isExamples) {
      this.renderCaption(passage);
    }
    this.updateSide();
    requestAnimationFrame(() => {
      this.inputEl.focus();
      this.updateCaret(true);
    });
  }
  // Advanced typing: sentence number + translation, read the new sentence if Tự đọc is on
  renderCaption(passage) {
    var _a, _b;
    (_a = this.progressEl) == null ? void 0 : _a.setText(`${this.passageIndex + 1} / ${this.passages.length}`);
    this.meaningEl.empty();
    if (passage.caption) {
      this.meaningEl.createSpan({
        cls: "vf-type-meaning-text",
        text: passage.caption
      });
    }
    if (passage.speech) {
      this.options.onSpeak(passage.speech, (_b = passage.caption) == null ? void 0 : _b.replace(/_+/g, "").trim());
    }
  }
  renderWord(i) {
    const el = this.wordEls[i];
    const text = this.tokens[i].text;
    const typed = this.typed[i];
    const length = text.length;
    while (el.children.length > length) {
      el.lastElementChild.remove();
    }
    while (el.children.length < length) {
      el.createSpan("vf-tchar");
    }
    for (let c = 0; c < length; c++) {
      const span = el.children[c];
      span.setText(text[c]);
      const state = charState(text, typed, c);
      for (const cls of ["correct", "wrong"]) {
        span.toggleClass(cls, cls === state);
      }
    }
    el.toggleClass("error", i < this.index && !this.isCorrect(i));
  }
  // snap = jump straight there (on first render / resize), otherwise slide smoothly
  updateCaret(snap = false) {
    const wordEl = this.wordEls[this.index];
    if (!wordEl) {
      return;
    }
    const left = caretLeft(wordEl, this.typed[this.index].length);
    const top = wordEl.offsetTop + (wordEl.offsetHeight - this.caret.element.offsetHeight) / 2;
    this.caret.moveTo(left, top, snap);
    if (this.isExamples) {
      return;
    }
    const line = Math.round(wordEl.offsetTop / wordEl.offsetHeight);
    this.wordsEl.style.transform = `translateY(-${Math.max(0, line - 1) * wordEl.offsetHeight}px)`;
  }
  updateSide() {
    var _a, _b;
    const card = (_b = (_a = this.tokens[this.index]) == null ? void 0 : _a.card) != null ? _b : null;
    if (card === this.sideCard) {
      return;
    }
    this.sideCard = card;
    this.sideEl.empty();
    if (!this.isExamples) {
      this.meaningEl.empty();
    }
    if (!card) {
      return;
    }
    if (!this.isExamples) {
      this.options.onSpeak(card.word);
      if (card.short) {
        this.meaningEl.createSpan({
          cls: "vf-type-meaning-text",
          text: card.short
        });
      }
    }
    const cardEl = this.sideEl.createDiv("vf-type-card");
    const headEl = cardEl.createDiv("vf-type-card-head");
    headEl.createDiv({
      cls: "vf-type-card-word",
      text: card.word
    });
    this.options.renderCard(card, headEl, cardEl.createDiv("vf-type-card-content"));
  }
  // While typing the caret stays still, blinking again after a pause
  markTyping() {
    this.wrapEl.addClass("is-typing");
    if (this.idleTimer !== null) {
      window.clearTimeout(this.idleTimer);
    }
    this.idleTimer = window.setTimeout(() => this.wrapEl.removeClass("is-typing"), IDLE_MS);
  }
  // Key handling
  onKey(evt) {
    this.keydownChar = null;
    if (this.finished) {
      return;
    }
    if (evt.isComposing || evt.keyCode === 229) {
      return;
    }
    if (evt.key === "Tab") {
      evt.preventDefault();
      this.pronounce();
      return;
    }
    if (this.awaitingNext && evt.key === "Enter") {
      evt.preventDefault();
      this.goNext();
      return;
    }
    if (evt.key === "Backspace") {
      evt.preventDefault();
      this.markTyping();
      this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
      return;
    }
    if (evt.metaKey || evt.ctrlKey || evt.key.length !== 1) {
      return;
    }
    evt.preventDefault();
    this.keydownChar = evt.key;
    this.handleChar(evt.key);
  }
  // Virtual keyboards (mobile) often send keydown without `key`, so read the text from the input
  onInput(evt) {
    if (evt.isComposing) {
      return;
    }
    const text = this.inputEl.value;
    this.inputEl.value = "";
    const isDuplicate = text === this.keydownChar;
    this.keydownChar = null;
    if (isDuplicate) {
      return;
    }
    for (const ch of text) {
      if (this.finished) {
        break;
      }
      this.handleChar(ch);
    }
  }
  handleChar(ch) {
    if (this.awaitingNext) {
      if (ch === " ") {
        this.goNext();
      }
      return;
    }
    this.markTyping();
    if (ch === " ") {
      this.nextWord();
    } else {
      this.typeChar(ch);
    }
  }
  isCorrect(i) {
    return this.typed[i] === this.tokens[i].text && !this.skipped[i];
  }
  typeChar(ch) {
    const text = this.tokens[this.index].text;
    const typed = this.typed[this.index];
    if (typed.length >= text.length) {
      this.skipped[this.index] = true;
      if (this.isLastToken) {
        this.endPassage();
        return;
      }
      this.advance();
      this.typeChar(ch);
      return;
    }
    this.typed[this.index] = typed + ch;
    this.renderWord(this.index);
    if (this.isLastToken && this.typed[this.index] === text) {
      this.endPassage();
      return;
    }
    this.updateCaret();
  }
  nextWord() {
    if (!this.typed[this.index]) {
      return;
    }
    if (this.isLastToken) {
      this.endPassage();
      return;
    }
    this.advance();
  }
  advance() {
    this.index++;
    this.renderWord(this.index - 1);
    this.updateCaret();
    this.updateSide();
  }
  // Tab reads the current word aloud, even with Tự đọc off
  pronounce() {
    if (this.sideCard) {
      this.options.onPronounce(this.sideCard.word);
    }
  }
  // You can go back to the previous word even when it was typed correctly
  backspace(wholeWord) {
    if (this.awaitingNext) {
      this.reopenPassage();
    }
    if (!this.typed[this.index]) {
      const prev = this.index - 1;
      if (prev < 0) {
        return;
      }
      this.index = prev;
      this.skipped[prev] = false;
      if (wholeWord) {
        this.typed[prev] = "";
      }
    } else if (wholeWord) {
      this.typed[this.index] = "";
    } else {
      this.typed[this.index] = this.typed[this.index].slice(0, -1);
    }
    this.renderWord(this.index);
    this.updateCaret();
    this.updateSide();
  }
  // End of passage / round
  // End of a passage: next sentence if any, otherwise finish the round
  endPassage() {
    if (!this.isExamples) {
      this.finish();
      return;
    }
    this.awaitingNext = true;
    this.index = this.tokens.length;
    this.renderWord(this.tokens.length - 1);
    this.wrapEl.addClass("is-done");
    this.options.onPassageDone();
    if (!this.nextEl) {
      return;
    }
    this.nextEl.empty();
    let label = "C\xE2u ti\u1EBFp";
    if (this.passageIndex === this.passages.length - 1) {
      label = "Ho\xE0n th\xE0nh";
    }
    const button = this.nextEl.createEl("button", {
      cls: "mod-cta vf-type-next-button",
      text: label
    });
    button.onclick = () => this.goNext();
  }
  // Backspace on a finished sentence: undo the finished state and return to its last word
  reopenPassage() {
    var _a;
    this.awaitingNext = false;
    this.index = this.tokens.length - 1;
    this.skipped[this.index] = false;
    this.wrapEl.removeClass("is-done");
    (_a = this.nextEl) == null ? void 0 : _a.empty();
  }
  goNext() {
    if (!this.awaitingNext) {
      return;
    }
    if (this.passageIndex === this.passages.length - 1) {
      this.finish();
      return;
    }
    this.passageIndex++;
    this.renderPassage();
  }
  // When finished, only show the retry button, no extra stats
  finish() {
    var _a;
    this.finished = true;
    this.options.onFinish();
    this.caret.stop();
    (_a = this.resizeObserver) == null ? void 0 : _a.disconnect();
    this.root.empty();
    const done = this.root.createDiv("vf-type-finished vf-enter");
    const againButton = done.createEl("button", {
      text: "G\xF5 l\u1EA1i",
      cls: "mod-cta"
    });
    againButton.onclick = () => this.start();
    againButton.focus();
  }
};
function charState(text, typed, c) {
  if (c >= typed.length) {
    return "";
  }
  if (typed[c] === text[c]) {
    return "correct";
  }
  return "wrong";
}
function caretLeft(wordEl, pos) {
  const chars = wordEl.children;
  if (pos < chars.length) {
    return chars[pos].offsetLeft;
  }
  if (chars.length) {
    const last = chars[chars.length - 1];
    return last.offsetLeft + last.offsetWidth;
  }
  return wordEl.offsetLeft;
}

// src/Features/Study/Modes/Shooter/ShooterGame.ts
var import_obsidian13 = require("obsidian");

// src/Features/Study/Modes/Shooter/ShooterTextService.ts
var SCRAMBLE_TRIES = 6;
function scrambleWords(text) {
  return text.split(" ").map((word) => scrambleWord(word)).join(" ");
}
function scrambleWord(word) {
  if (word.length < 2) {
    return word;
  }
  let result = word;
  for (let tries = 0; tries < SCRAMBLE_TRIES && result.toLowerCase() === word.toLowerCase(); tries++) {
    result = shuffle([...word]).join("");
  }
  return result;
}
function hintText(text, scramble, typed) {
  let result = text.slice(0, typed);
  let start = 0;
  for (const word of text.split(" ")) {
    const end = start + word.length;
    if (end > typed) {
      const pool = [...scramble.slice(start, end)];
      for (const ch of text.slice(start, Math.max(start, typed))) {
        const k = pool.findIndex((letter) => letter.toLowerCase() === ch.toLowerCase());
        if (k >= 0) {
          pool.splice(k, 1);
        }
      }
      result += pool.join("");
    }
    if (end < text.length && end >= typed) {
      result += " ";
    }
    start = end + 1;
  }
  return result;
}

// src/Features/Study/Modes/Shooter/ShooterSound.ts
var SHOT_VOLUME = 0.04;
var SHOT_SECONDS = 0.1;
var EXPLOSION_VOLUME = 0.12;
var EXPLOSION_SECONDS = 0.45;
var SILENT = 1e-4;
var context = null;
var noiseBuffer = null;
function getContext() {
  if (!context) {
    context = new AudioContext();
  }
  if (context.state === "suspended") {
    void context.resume();
  }
  return context;
}
function getNoiseBuffer(ctx) {
  if (!noiseBuffer) {
    noiseBuffer = ctx.createBuffer(1, Math.floor(ctx.sampleRate * EXPLOSION_SECONDS), ctx.sampleRate);
    const data = noiseBuffer.getChannelData(0);
    for (let i = 0; i < data.length; i++) {
      data[i] = (Math.random() * 2 - 1) * (1 - i / data.length);
    }
  }
  return noiseBuffer;
}
function playShot() {
  const ctx = getContext();
  const now = ctx.currentTime;
  const oscillator = ctx.createOscillator();
  oscillator.type = "square";
  oscillator.frequency.setValueAtTime(1100, now);
  oscillator.frequency.exponentialRampToValueAtTime(260, now + SHOT_SECONDS);
  const gain = ctx.createGain();
  gain.gain.setValueAtTime(SHOT_VOLUME, now);
  gain.gain.exponentialRampToValueAtTime(SILENT, now + SHOT_SECONDS);
  oscillator.connect(gain).connect(ctx.destination);
  oscillator.start(now);
  oscillator.stop(now + SHOT_SECONDS);
}
function playExplosion() {
  const ctx = getContext();
  const now = ctx.currentTime;
  const noise = ctx.createBufferSource();
  noise.buffer = getNoiseBuffer(ctx);
  const filter = ctx.createBiquadFilter();
  filter.type = "lowpass";
  filter.frequency.setValueAtTime(1800, now);
  filter.frequency.exponentialRampToValueAtTime(120, now + EXPLOSION_SECONDS);
  const gain = ctx.createGain();
  gain.gain.setValueAtTime(EXPLOSION_VOLUME, now);
  gain.gain.exponentialRampToValueAtTime(SILENT, now + EXPLOSION_SECONDS);
  noise.connect(filter).connect(gain).connect(ctx.destination);
  noise.start(now);
}

// src/Features/Study/Modes/Shooter/ShooterEffects.ts
var import_obsidian12 = require("obsidian");
var SPARK_COUNT = 10;
var BOOM_DURATION_MS = 650;
var MEANING_TIP_DURATION_MS = 2200;
var MEANING_TIP_MARGIN = 12;
function popEffect(field, cls, x, y, duration, frames) {
  if (!field.isConnected) {
    return;
  }
  const el = field.createDiv(cls);
  el.style.left = `${x}px`;
  el.style.top = `${y}px`;
  el.animate(frames, {
    duration,
    easing: "ease-out",
    fill: "forwards"
  }).onfinish = () => el.remove();
}
function renderExplosion(field, x, y) {
  const boom = field.createDiv("vf-shoot-boom");
  boom.style.left = `${x}px`;
  boom.style.top = `${y}px`;
  for (let i = 0; i < SPARK_COUNT; i++) {
    const angle = i / SPARK_COUNT * Math.PI * 2 + Math.random() * 0.4;
    const distance = 34 + Math.random() * 26;
    const spark = boom.createSpan("vf-shoot-spark");
    spark.style.setProperty("--dx", `${Math.cos(angle) * distance}px`);
    spark.style.setProperty("--dy", `${Math.sin(angle) * distance}px`);
  }
  window.setTimeout(() => boom.remove(), BOOM_DURATION_MS);
}
function showMeaningTip(field, text, x, y) {
  const tip = field.createDiv({
    cls: "vf-shoot-meaning",
    text
  });
  const half = Math.min(tip.offsetWidth / 2, field.clientWidth / 2 - MEANING_TIP_MARGIN);
  const left = Math.min(Math.max(x, half + MEANING_TIP_MARGIN), field.clientWidth - half - MEANING_TIP_MARGIN);
  tip.style.left = `${left}px`;
  tip.style.top = `${Math.max(y, 24)}px`;
  window.setTimeout(() => tip.remove(), MEANING_TIP_DURATION_MS);
}
function renderToggle(button, on, iconOn, iconOff, label) {
  button.empty();
  button.toggleClass("is-on", on);
  button.setAttr("aria-pressed", String(on));
  let state = "\u0111ang t\u1EAFt";
  let icon = iconOff;
  if (on) {
    state = "\u0111ang b\u1EADt";
    icon = iconOn;
  }
  button.setAttr("aria-label", `${label}: ${state}`);
  (0, import_obsidian12.setIcon)(button.createSpan("vf-autospeak-icon"), icon);
  button.createSpan("vf-autospeak-switch");
}

// src/Features/Study/Modes/Shooter/ShooterGame.ts
var LIVES = 6;
var MAX_ON_FIELD = 4;
var MAX_LEN = 30;
var SHIP_BOTTOM = 34;
var SHIP_NOSE = 24;
var DANGER_GAP = 72;
var BULLET_LEN = 32;
var GAP_X = 56;
var GAP_Y = 110;
var FIELD_PADDING = 16;
var SPAWN_TRIES = 16;
var MAX_FRAME_SECONDS = 0.05;
var FIRST_SPAWN_SECONDS = 0.6;
var RETRY_SPAWN_SECONDS = 0.4;
var POINTS_PER_LETTER = 10;
var ShooterGame = class {
  constructor(root, cards, options) {
    this.root = root;
    this.cards = cards;
    this.options = options;
    this.queue = [];
    this.total = 0;
    this.active = [];
    this.target = null;
    this.missed = [];
    this.cleared = 0;
    this.score = 0;
    this.lives = LIVES;
    this.frame = null;
    this.lastTime = 0;
    this.spawnIn = 0;
    this.over = false;
    // Game loop
    this.loop = (now) => {
      const dt = Math.min((now - this.lastTime) / 1e3, MAX_FRAME_SECONDS);
      this.lastTime = now;
      if (this.over) {
        return;
      }
      this.spawnIn -= dt;
      if (this.spawnIn <= 0 && this.queue.length && this.active.length < MAX_ON_FIELD) {
        if (this.spawn()) {
          this.spawnIn = Math.max(3, 5.5 - this.cleared * 0.06) / this.speedFactor;
        } else {
          this.spawnIn = RETRY_SPAWN_SECONDS;
        }
      }
      const danger = this.fieldEl.clientHeight - DANGER_GAP;
      const factor = this.speedFactor;
      for (const word of [...this.active]) {
        word.y += word.speed * factor * dt;
        word.el.style.transform = `translate(${word.x}px, ${word.y}px)`;
        if (word.y + word.el.offsetHeight >= danger) {
          this.miss(word);
        }
        if (this.over) {
          return;
        }
      }
      if (!this.over && !this.queue.length && !this.active.length) {
        this.finish();
        return;
      }
      this.frame = requestAnimationFrame(this.loop);
    };
  }
  get settings() {
    return this.options.settings;
  }
  // Lifecycle
  start() {
    this.queue = shuffle(this.cards.filter((card) => toShooterText(card.word).length <= MAX_LEN));
    if (!this.queue.length) {
      this.queue = shuffle(this.cards);
    }
    this.total = this.queue.length;
    this.render();
    this.spawnIn = FIRST_SPAWN_SECONDS;
    this.lastTime = performance.now();
    this.frame = requestAnimationFrame(this.loop);
  }
  destroy() {
    this.over = true;
    if (this.frame !== null) {
      cancelAnimationFrame(this.frame);
    }
    this.frame = null;
  }
  focus() {
    var _a;
    if (!this.over) {
      (_a = this.inputEl) == null ? void 0 : _a.focus();
    }
  }
  // UI
  render() {
    this.root.empty();
    this.wrapEl = this.root.createDiv("vf-shoot vf-enter");
    this.renderHud();
    this.fieldEl = this.wrapEl.createDiv("vf-shoot-field");
    this.fieldEl.createDiv("vf-shoot-danger").style.bottom = `${DANGER_GAP}px`;
    this.caretEl = createDiv("vf-shoot-caret");
    this.shipEl = this.fieldEl.createDiv("vf-shoot-ship");
    this.shipEl.innerHTML = SHOOTER_SHIP_SVG;
    this.renderInput();
    this.updateHud();
    requestAnimationFrame(() => this.inputEl.focus());
  }
  renderHud() {
    const hud = this.wrapEl.createDiv("vf-shoot-hud");
    this.scoreEl = hud.createDiv("vf-shoot-score");
    this.livesEl = hud.createDiv("vf-shoot-lives");
    const right = hud.createDiv("vf-shoot-hud-right");
    this.renderSpeedPicker(right);
    this.wordToggleEl = right.createEl("button", {
      cls: "vf-autospeak vf-shoot-toggle"
    });
    this.wordToggleEl.onclick = () => this.toggleSetting("showWord");
    this.livesToggleEl = right.createEl("button", {
      cls: "vf-autospeak vf-shoot-toggle"
    });
    this.livesToggleEl.onclick = () => this.toggleSetting("lives");
    this.progressEl = right.createDiv("vf-shoot-progress");
  }
  // Speed slider: "Speed" label + slider + current multiplier
  renderSpeedPicker(container) {
    const picker = container.createDiv({
      cls: "vf-shoot-speed",
      attr: {
        "aria-label": "T\u1ED1c \u0111\u1ED9"
      }
    });
    picker.createSpan({
      cls: "vf-shoot-speed-label",
      text: "Speed"
    });
    this.speedSliderEl = picker.createEl("input", {
      cls: "slider vf-shoot-speed-slider",
      type: "range",
      attr: {
        min: String(SHOOTER_SPEED_MIN),
        max: String(SHOOTER_SPEED_MAX),
        step: String(SHOOTER_SPEED_STEP),
        "aria-label": "T\u1ED1c \u0111\u1ED9"
      }
    });
    this.speedSliderEl.value = String(this.settings.speed);
    this.speedValueEl = picker.createSpan("vf-shoot-speed-value");
    this.speedSliderEl.addEventListener("mousedown", (evt) => evt.stopPropagation());
    this.speedSliderEl.addEventListener("input", () => {
      this.settings.speed = Number(this.speedSliderEl.value);
      this.updateHud();
    });
    this.speedSliderEl.addEventListener("change", () => {
      this.settings.saveSpeed(this.settings.speed);
      this.inputEl.focus();
    });
  }
  renderInput() {
    this.inputEl = createTypingInput(this.wrapEl);
    this.inputEl.addEventListener("keydown", (evt) => this.onKey(evt));
    this.inputEl.addEventListener("input", () => {
      const text = this.inputEl.value;
      this.inputEl.value = "";
      if (this.over) {
        return;
      }
      for (const ch of text) {
        this.handleChar(ch);
      }
    });
    keepInputFocused(
      this.inputEl,
      () => this.inputEl,
      () => this.over,
      `${MODE_PICKER_SELECTOR}, .vf-autospeak, .vf-shoot-speed`
    );
    focusInputOnMouseDown(this.wrapEl, () => this.inputEl, false);
  }
  toggleSetting(key) {
    this.settings[key] = !this.settings[key];
    this.settings.save(key, this.settings[key]);
    if (key === "showWord") {
      this.active.forEach((word) => this.paintWord(word));
    }
    this.updateHud();
    this.inputEl.focus();
  }
  get speedFactor() {
    return this.settings.speed;
  }
  updateHud() {
    this.scoreEl.setText(`${this.score} \u0111i\u1EC3m`);
    const livesOn = this.settings.lives;
    this.livesEl.empty();
    for (let i = 0; i < LIVES; i++) {
      let cls = "";
      if (i < this.lives) {
        cls = "is-on";
      }
      (0, import_obsidian13.setIcon)(
        this.livesEl.createSpan({
          cls
        }),
        "heart"
      );
    }
    this.livesEl.toggleClass("is-hidden", !livesOn);
    renderToggle(
      this.wordToggleEl,
      this.settings.showWord,
      "eye",
      "eye-off",
      "Hi\u1EC7n ch\u1EEF (t\u1EAFt: ch\u1EC9 \u1EA3nh + ch\u1EEF c\xE1i b\u1ECB \u0111\u1EA3o)"
    );
    renderToggle(this.livesToggleEl, livesOn, "heart", "heart-off", "T\xEDnh m\u1EA1ng");
    this.speedValueEl.setText(`\xD7${this.settings.speed.toFixed(1)}`);
    const ratio = (this.settings.speed - SHOOTER_SPEED_MIN) / (SHOOTER_SPEED_MAX - SHOOTER_SPEED_MIN);
    this.speedSliderEl.style.setProperty("--slider-fill-ratio", String(ratio));
    this.progressEl.setText(`${this.cleared + this.missed.length} / ${this.total}`);
  }
  // Drop a new word from the top; returns false if there is no free spot (the word is kept for next time)
  spawn() {
    const card = this.queue.shift();
    const text = toShooterText(card.word);
    const el = this.fieldEl.createDiv("vf-shoot-word");
    const url = this.options.imageUrl(card);
    if (url) {
      el.createEl("img", {
        cls: "vf-shoot-image",
        attr: {
          src: url,
          alt: ""
        }
      });
    }
    const textEl = el.createDiv("vf-shoot-text");
    const charEls = [...text].map(
      (ch) => textEl.createSpan({
        cls: "vf-shoot-char",
        text: ch
      })
    );
    const width = el.offsetWidth;
    const height = el.offsetHeight;
    const x = this.findFreeX(width, height);
    if (x === null) {
      el.remove();
      this.queue.unshift(card);
      return false;
    }
    const word = {
      card,
      text,
      x,
      // Appear fully inside the field so the image is visible right away
      y: 0,
      // Falls slowly at first, speeding up with the number of words shot (px/second)
      speed: Math.min(18 + this.cleared * 0.8, 45),
      input: "",
      scramble: scrambleWords(text),
      el,
      textEl,
      charEls
    };
    this.paintWord(word);
    el.style.transform = `translate(${word.x}px, ${word.y}px)`;
    this.active.push(word);
    return true;
  }
  // Do not drop near other words: keep GAP_X horizontally, and older words must fall far enough (GAP_Y) before sharing a column
  findFreeX(width, height) {
    const fieldWidth = this.fieldEl.clientWidth;
    const isFree = (x) => this.active.every(
      (word) => x + width + GAP_X <= word.x || x >= word.x + word.el.offsetWidth + GAP_X || word.y > height + GAP_Y
    );
    for (let tries = 0; tries < SPAWN_TRIES; tries++) {
      const pick = FIELD_PADDING + Math.random() * Math.max(0, fieldWidth - width - FIELD_PADDING * 2);
      if (isFree(pick)) {
        return pick;
      }
    }
    return null;
  }
  // Key input
  onKey(evt) {
    if (this.over || evt.isComposing || evt.keyCode === 229) {
      return;
    }
    if (evt.key === "Tab") {
      evt.preventDefault();
      this.nextTarget();
      return;
    }
    if (evt.key === "Backspace") {
      evt.preventDefault();
      this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
      return;
    }
    if (evt.metaKey || evt.ctrlKey || evt.altKey || evt.key.length !== 1) {
      return;
    }
    evt.preventDefault();
    this.handleChar(evt.key);
  }
  handleChar(ch) {
    var _a;
    const key = ch.toLowerCase();
    let word = this.target;
    if (!word) {
      const pick = this.active.filter((candidate) => candidate.text[0].toLowerCase() === key).sort((a, b) => b.y - a.y)[0];
      if (!pick) {
        this.wrongKey();
        return;
      }
      this.setTarget(pick);
      word = pick;
    }
    if (((_a = word.text[word.input.length]) == null ? void 0 : _a.toLowerCase()) !== key) {
      this.wrongKey();
      return;
    }
    word.input += word.text[word.input.length];
    this.paintWord(word);
    this.aimAndFire(word);
    if (word.input.toLowerCase() === word.text.toLowerCase()) {
      this.explode(word);
    }
  }
  backspace(wholeWord) {
    const word = this.target;
    if (!word) {
      return;
    }
    if (wholeWord) {
      word.input = "";
    } else {
      word.input = word.input.slice(0, -1);
    }
    this.paintWord(word);
    if (!word.input) {
      this.setTarget(null);
    }
  }
  // Tab: drop the targeted word (clearing typed text) and move to the next one — from the lowest upward, wrapping around
  nextTarget() {
    const order = [...this.active].sort((a, b) => b.y - a.y);
    if (!order.length) {
      return;
    }
    const current = this.target;
    let next = order[0];
    if (current) {
      next = order[(order.indexOf(current) + 1) % order.length];
      current.input = "";
      this.paintWord(current);
    }
    this.setTarget(next);
  }
  setTarget(word) {
    if (this.target && this.target !== word) {
      this.target.el.removeClass("is-target");
    }
    this.target = word;
    if (!word) {
      this.caretEl.detach();
      return;
    }
    word.el.addClass("is-target");
    word.textEl.appendChild(this.caretEl);
    this.caretEl.addClass("is-jump");
    this.placeCaret(word);
    void this.caretEl.offsetWidth;
    this.caretEl.removeClass("is-jump");
  }
  // Place the caret before the next letter (after the last letter once complete)
  placeCaret(word) {
    const i = word.input.length;
    const charEl = word.charEls[Math.min(i, word.charEls.length - 1)];
    let left;
    if (i < word.charEls.length) {
      left = charEl.offsetLeft;
    } else {
      left = charEl.offsetLeft + charEl.offsetWidth;
    }
    this.caretEl.style.left = `${left}px`;
    restartAnimation(this.caretEl, "is-blinking");
  }
  // Redraw the text: the correctly typed part shows the real letters (orange).
  // With hidden text the untyped part is a scrambled hint: in the current word only unused letters remain, in scrambled order.
  paintWord(word) {
    let shown = word.text;
    if (!this.settings.showWord) {
      shown = hintText(word.text, word.scramble, word.input.length);
    }
    word.charEls.forEach((el, i) => {
      el.setText(shown[i]);
      el.toggleClass("is-typed", i < word.input.length);
    });
    word.textEl.toggleClass("is-scrambled", !this.settings.showWord);
    if (word === this.target) {
      this.placeCaret(word);
    }
  }
  wrongKey() {
    var _a, _b;
    restartAnimation((_b = (_a = this.target) == null ? void 0 : _a.textEl) != null ? _b : this.shipEl, "is-wrong");
  }
  // Shoot, explode, miss
  // Aim at the text line, not the center of the whole block (there is an image above)
  center(word) {
    return {
      x: word.x + word.textEl.offsetLeft + word.textEl.offsetWidth / 2,
      y: word.y + word.textEl.offsetTop + word.textEl.offsetHeight / 2
    };
  }
  aimAndFire(word) {
    var _a;
    const shipX = this.fieldEl.clientWidth / 2;
    const shipY = this.fieldEl.clientHeight - SHIP_BOTTOM;
    const to = this.center(word);
    const angle = Math.atan2(to.x - shipX, shipY - to.y);
    this.shipEl.style.transform = `translateX(-50%) rotate(${angle * 180 / Math.PI}deg)`;
    const nose = {
      x: shipX + Math.sin(angle) * SHIP_NOSE,
      y: shipY - Math.cos(angle) * SHIP_NOSE
    };
    popEffect(this.fieldEl, "vf-shoot-flash", nose.x, nose.y, 140, [
      {
        transform: "translate(-50%, -50%) scale(0.4)",
        opacity: 1
      },
      {
        transform: "translate(-50%, -50%) scale(1.3)",
        opacity: 0
      }
    ]);
    (_a = this.shipEl.querySelector("svg")) == null ? void 0 : _a.animate(
      [
        {
          translate: "0 0"
        },
        {
          translate: "0 4px"
        },
        {
          translate: "0 0"
        }
      ],
      {
        duration: 120,
        easing: "ease-out"
      }
    );
    this.fireBullet(nose, to);
    playShot();
  }
  // Bullet trail: bright head, fading tail, rotated along the flight direction; the pivot is at the head so it follows the path
  fireBullet(from, to) {
    const dx = to.x - from.x;
    const dy = to.y - from.y;
    const distance = Math.hypot(dx, dy);
    const rotation = Math.atan2(dy, dx) * 180 / Math.PI;
    const at = (x, y) => `translate(${x - BULLET_LEN}px, ${y - 1.5}px) rotate(${rotation}deg)`;
    const bullet = this.fieldEl.createDiv("vf-shoot-bullet");
    const flight = bullet.animate(
      [
        {
          transform: at(from.x, from.y)
        },
        {
          transform: at(to.x, to.y)
        }
      ],
      {
        duration: Math.max(90, distance / 2.6),
        easing: "cubic-bezier(0.25, 0.6, 0.45, 1)"
      }
    );
    flight.onfinish = () => {
      bullet.remove();
      popEffect(this.fieldEl, "vf-shoot-impact", to.x, to.y, 260, [
        {
          transform: "translate(-50%, -50%) scale(0.3)",
          opacity: 0.9
        },
        {
          transform: "translate(-50%, -50%) scale(1.6)",
          opacity: 0
        }
      ]);
    };
  }
  explode(word) {
    const { x, y } = this.center(word);
    this.removeWord(word, false);
    this.cleared++;
    this.score += POINTS_PER_LETTER * word.text.length;
    this.updateHud();
    this.options.onClear(word.card);
    renderExplosion(this.fieldEl, x, y);
    playExplosion();
    if (word.card.short) {
      showMeaningTip(this.fieldEl, word.card.short, x, y);
    }
  }
  miss(word) {
    if (this.over) {
      return;
    }
    this.removeWord(word, true);
    this.missed.push(word.card);
    if (this.settings.lives) {
      this.lives--;
    }
    this.updateHud();
    restartAnimation(this.fieldEl, "is-hit");
    if (this.settings.lives && this.lives <= 0) {
      this.finish();
    }
  }
  removeWord(word, missed) {
    this.active.splice(this.active.indexOf(word), 1);
    if (this.target === word) {
      this.setTarget(null);
    }
    if (missed) {
      word.el.addClass("is-missed");
      window.setTimeout(() => word.el.remove(), 400);
    } else {
      word.el.remove();
    }
  }
  finish() {
    if (this.over) {
      return;
    }
    this.destroy();
    const missed = [...this.missed, ...this.active.map((word) => word.card), ...this.queue];
    let delay = 300;
    if (this.lives <= 0) {
      delay = 600;
    }
    window.setTimeout(() => this.options.onFinish(this.total, missed), delay);
  }
};

// src/Features/Study/Modes/Match/MatchRoundService.ts
var PAIRS_PER_ROUND = 8;
var ROUND_STEP = 4;
var MIN_CARDS = 2;
function buildRounds(cards) {
  const order = shuffle(cards.filter((card) => card.short && card.word));
  const count = order.length;
  if (count < MIN_CARDS) {
    return [];
  }
  const rounds = [];
  for (let i = 0; i < Math.ceil(count / ROUND_STEP); i++) {
    const round = [];
    for (let k = 0; k < count && round.length < PAIRS_PER_ROUND; k++) {
      const card = order[(i * ROUND_STEP + k) % count];
      if (!clashes(round, card)) {
        round.push(card);
      }
    }
    rounds.push(round);
  }
  return rounds;
}
function clashes(round, card) {
  return round.some(
    (other) => other === card || other.word.toLowerCase() === card.word.toLowerCase() || other.short.toLowerCase() === card.short.toLowerCase()
  );
}

// src/Features/Study/Modes/Match/MatchGame.ts
var MATCHED_DELAY_MS = 380;
var WRONG_DELAY_MS = 480;
var MatchGame = class {
  constructor(root, cards, options) {
    this.root = root;
    this.cards = cards;
    this.options = options;
    this.rounds = [];
    this.round = 0;
    this.left = 0;
    this.selected = null;
    // Ignore clicks while the wrong/correct animation is running, to avoid rapid clicking
    this.busy = false;
    this.wrong = /* @__PURE__ */ new Set();
    this.timers = [];
  }
  // Lifecycle
  start() {
    this.rounds = buildRounds(this.cards);
    this.round = 0;
    this.wrong.clear();
    if (!this.rounds.length) {
      this.root.empty();
      this.root.createDiv({
        cls: "vf-done",
        text: "C\u1EA7n \xEDt nh\u1EA5t 2 t\u1EEB c\xF3 ph\u1EA7n ngh\u0129a \u0111\u1EC3 ch\u01A1i gh\xE9p th\u1EBB."
      });
      return;
    }
    this.renderRound();
  }
  destroy() {
    this.timers.forEach((timer) => window.clearTimeout(timer));
    this.timers = [];
  }
  focus() {
  }
  later(callback, ms) {
    this.timers.push(window.setTimeout(callback, ms));
  }
  // UI
  renderRound() {
    const cards = this.rounds[this.round];
    this.left = cards.length;
    this.selected = null;
    this.busy = false;
    this.root.empty();
    const wrap = this.root.createDiv("vf-match vf-enter");
    this.headEl = wrap.createDiv("vf-match-head");
    const grid = wrap.createDiv("vf-match-grid");
    const tiles = shuffle(
      cards.flatMap((card) => [
        {
          card,
          kind: "en"
        },
        {
          card,
          kind: "vi"
        }
      ])
    );
    for (const tileData of tiles) {
      const el = grid.createEl("button", {
        cls: `vf-match-tile is-${tileData.kind}`
      });
      el.createSpan({
        cls: "vf-match-text",
        text: tileText(tileData.card, tileData.kind)
      });
      const tile = {
        ...tileData,
        el
      };
      el.onclick = () => this.pick(tile);
    }
    this.updateHead();
  }
  updateHead() {
    const roundSize = this.rounds[this.round].length;
    const done = roundSize - this.left;
    this.headEl.setText(`L\u01B0\u1EE3t ${this.round + 1}/${this.rounds.length} \xB7 ${done}/${roundSize} c\u1EB7p`);
  }
  // Tile selection
  pick(tile) {
    if (this.busy || tile.el.hasClass("is-matched")) {
      return;
    }
    const first = this.selected;
    if (first === tile) {
      tile.el.removeClass("is-selected");
      this.selected = null;
      return;
    }
    if (!first || first.kind === tile.kind) {
      first == null ? void 0 : first.el.removeClass("is-selected");
      tile.el.addClass("is-selected");
      this.selected = tile;
      return;
    }
    this.selected = null;
    this.busy = true;
    if (first.card === tile.card) {
      this.onPairMatched(first, tile);
    } else {
      this.onPairWrong(first, tile);
    }
  }
  onPairMatched(first, second) {
    for (const tile of [first, second]) {
      tile.el.removeClass("is-selected");
      tile.el.addClass("is-matched");
    }
    this.options.onMatch(second.card);
    this.left--;
    this.updateHead();
    this.later(() => {
      this.busy = false;
      if (this.left === 0) {
        this.nextRound();
      }
    }, MATCHED_DELAY_MS);
  }
  // Wrong: both flash red; record both words for review
  onPairWrong(first, second) {
    this.wrong.add(first.card);
    this.wrong.add(second.card);
    second.el.addClass("is-selected");
    for (const tile of [first, second]) {
      tile.el.addClass("is-wrong");
    }
    this.later(() => {
      for (const tile of [first, second]) {
        tile.el.removeClass("is-wrong", "is-selected");
      }
      this.busy = false;
    }, WRONG_DELAY_MS);
  }
  nextRound() {
    this.round++;
    if (this.round < this.rounds.length) {
      this.renderRound();
      return;
    }
    const total = new Set(this.rounds.flat()).size;
    this.options.onFinish(total, [...this.wrong]);
  }
};
function tileText(card, kind) {
  if (kind === "en") {
    return card.word;
  }
  return card.short;
}

// src/Features/Study/Controller/StudyModal.ts
var ACTIVITY_EVENTS = ["keydown", "mousedown", "wheel"];
var StudyModal = class extends import_obsidian14.Modal {
  constructor(app, cards, tracker, folderScope) {
    var _a;
    super(app);
    this.cards = cards;
    this.tracker = tracker;
    this.folderScope = folderScope;
    this.component = new import_obsidian14.Component();
    this.mode = "flashcard";
    // Shortcuts of the current screen; changes with each screen
    this.keyHandler = null;
    // The running mode handles the keyboard itself (needs cleanup when switching modes)
    this.session = null;
    // Only allow closing via the X button, to avoid accidental outside clicks or Esc
    this.allowClose = false;
    this.extendOn = false;
    // Latest folder load, to discard results of older inputs that arrive late
    this.extendSeq = 0;
    this.countEl = null;
    this.gridEl = null;
    this.renderer = new CardRenderer(app, this.component);
    this.preferences = new StudyPreferenceRepository(app);
    this.baseCards = cards;
    this.extendPath = (_a = folderScope == null ? void 0 : folderScope.folder) != null ? _a : "";
  }
  // Modal lifecycle
  onOpen() {
    this.component.load();
    this.modalEl.addClass("vf-modal");
    this.topBar = new TopBarView(this.contentEl, {
      getActiveMode: () => this.mode,
      onSelect: (mode) => this.switchMode(mode),
      onClosed: () => {
        var _a;
        return (_a = this.session) == null ? void 0 : _a.focus();
      },
      autoSpeak: this.preferences.isAutoSpeak(),
      onAutoSpeakChange: (on) => this.onAutoSpeakChange(on)
    });
    replaceCloseButton(this.modalEl, () => this.forceClose());
    for (const type of ACTIVITY_EVENTS) {
      this.modalEl.addEventListener(type, () => this.tracker.activity(), {
        capture: true,
        passive: true
      });
    }
    this.bodyEl = this.contentEl.createDiv("vf-body");
    this.registerKeys();
    this.showHome();
  }
  // Real close: used by the X button and when the plugin is disabled
  forceClose() {
    this.allowClose = true;
    super.close();
  }
  close() {
    var _a;
    if (this.allowClose) {
      super.close();
      return;
    }
    if ((_a = this.topBar) == null ? void 0 : _a.isMenuOpen) {
      this.topBar.closeMenu();
      return;
    }
    restartAnimation(this.modalEl, "vf-blocked");
  }
  // Obsidian calls this on Esc (before the typing input sees the key): the menu and the current screen go first
  onEscapeKey(evt) {
    var _a, _b, _c;
    if (evt.defaultPrevented) {
      return;
    }
    evt.preventDefault();
    if ((_a = this.topBar) == null ? void 0 : _a.isMenuOpen) {
      this.topBar.closeMenu();
      return;
    }
    if ((_c = (_b = this.session) == null ? void 0 : _b.handleEscape) == null ? void 0 : _c.call(_b)) {
      return;
    }
    this.close();
  }
  onClose() {
    var _a, _b;
    this.tracker.end();
    (_a = this.topBar) == null ? void 0 : _a.destroy();
    (_b = this.session) == null ? void 0 : _b.destroy();
    stopSpeaking();
    this.component.unload();
    this.contentEl.empty();
  }
  registerKeys() {
    for (const key of STUDY_KEYS) {
      this.scope.register([], key, (evt) => {
        var _a, _b;
        if ((_b = (_a = evt.target) == null ? void 0 : _a.closest) == null ? void 0 : _b.call(_a, EXTEND_PATH_SELECTOR)) {
          return true;
        }
        if (!this.keyHandler) {
          return;
        }
        evt.preventDefault();
        this.keyHandler(key);
        return false;
      });
    }
  }
  onAutoSpeakChange(on) {
    this.preferences.saveAutoSpeak(on);
    if (!on) {
      stopSpeaking();
    }
  }
  // Mode picker screen
  showHome() {
    const modes = allModes();
    this.tracker.end();
    this.destroySession();
    this.modalEl.removeClass("vf-modal-wide");
    this.topBar.showHome();
    this.bodyEl.empty();
    const pick = (mode) => {
      if (mode && this.cards.length) {
        this.switchMode(mode);
      }
    };
    let extend = null;
    if (this.folderScope) {
      extend = {
        isOn: this.extendOn,
        path: this.extendPath,
        onToggle: (on) => this.extendOn = on,
        onPathChange: (path) => this.extendPath = path,
        onApply: () => void this.applyExtend()
      };
    }
    const { countEl, gridEl } = renderHome(this.bodyEl, {
      modes,
      onPick: pick,
      extend
    });
    this.countEl = countEl;
    this.gridEl = gridEl;
    if (extend && this.extendOn) {
      void this.applyExtend();
    }
    this.updateCount();
    this.keyHandler = (key) => pick(modes[Number(key) - 1]);
  }
  // Reload the card set from the Mở rộng state and the typed path
  async applyExtend() {
    var _a;
    const seq = ++this.extendSeq;
    if (!this.extendOn || !this.folderScope) {
      this.cards = this.baseCards;
      this.updateCount();
      return;
    }
    const folder = this.extendPath.trim().replace(/^\/+|\/+$/g, "");
    (_a = this.countEl) == null ? void 0 : _a.setText("\u0110ang \u0111\u1ECDc th\u01B0 m\u1EE5c\u2026");
    const cards = await this.folderScope.load(folder);
    if (seq !== this.extendSeq) {
      return;
    }
    this.cards = cards != null ? cards : [];
    if (cards === null) {
      this.updateCount("Kh\xF4ng t\xECm th\u1EA5y th\u01B0 m\u1EE5c n\xE0y");
    } else {
      this.updateCount();
    }
  }
  updateCount(error) {
    var _a, _b, _c;
    let text = `${this.cards.length} t\u1EEB v\u1EF1ng`;
    if (this.extendOn) {
      text += " trong th\u01B0 m\u1EE5c";
    }
    (_a = this.countEl) == null ? void 0 : _a.setText(error != null ? error : text);
    (_b = this.countEl) == null ? void 0 : _b.toggleClass("is-error", !!error);
    (_c = this.gridEl) == null ? void 0 : _c.toggleClass("is-disabled", this.cards.length === 0);
  }
  // Switch mode
  switchMode(mode) {
    this.tracker.begin(mode);
    stopSpeaking();
    this.setActiveMode(mode);
    this.destroySession();
    switch (mode) {
      case "typing":
      case "typingPro": {
        this.startTyping(mode);
        break;
      }
      case "shooter": {
        this.startShooter(this.cards);
        break;
      }
      case "match": {
        this.startMatch(this.cards);
        break;
      }
      case "check": {
        this.startCheck(shuffle(this.cards), false);
        break;
      }
      case "dictation": {
        this.startCheck(shuffle(this.cards), true);
        break;
      }
      case "quizPro": {
        if (this.cards.length < MIN_QUIZ_CARDS) {
          this.showMessage("C\u1EA7n \xEDt nh\u1EA5t 2 t\u1EEB \u0111\u1EC3 l\xE0m tr\u1EAFc nghi\u1EC7m.");
        } else {
          new QuizProMode(this.createModeContext(), shuffle(this.cards)).start();
        }
        break;
      }
      case "flashcard": {
        new FlashcardMode(this.createModeContext(), shuffle(this.cards)).start();
        break;
      }
      case "quiz": {
        this.startQuiz();
        break;
      }
    }
  }
  setActiveMode(mode) {
    this.mode = mode;
    this.topBar.showMode(mode);
    this.modalEl.toggleClass("vf-modal-wide", WIDE_MODES.includes(mode));
    this.modalEl.toggleClass("vf-modal-quiz", mode === "quiz");
  }
  destroySession() {
    var _a;
    (_a = this.session) == null ? void 0 : _a.destroy();
    this.session = null;
  }
  showMessage(text) {
    this.keyHandler = null;
    renderMessage(this.bodyEl, text);
  }
  // Study modes
  startQuiz() {
    const quizCards = this.cards.filter((card) => card.short);
    if (quizCards.length < MIN_QUIZ_CARDS) {
      this.showMessage("C\u1EA7n \xEDt nh\u1EA5t 2 t\u1EEB c\xF3 ph\u1EA7n ngh\u0129a \u0111\u1EC3 l\xE0m tr\u1EAFc nghi\u1EC7m.");
      return;
    }
    new QuizMode(this.createModeContext(), shuffle(quizCards)).start();
  }
  startTyping(mode) {
    this.keyHandler = null;
    let variant = "words";
    if (mode === "typingPro") {
      variant = "examples";
    }
    const typing = new TypingTest(this.bodyEl, this.cards, {
      variant,
      renderCard: (card, headEl, bodyEl) => {
        this.renderer.renderSpeaker(headEl, card.word);
        this.renderer.renderPronunciation(headEl, card);
        this.renderer.renderAnswer(card, bodyEl);
      },
      // New round (Esc / Retry) restarts timing, finishing stops it
      onStart: () => this.tracker.begin(mode),
      onFinish: () => {
        this.tracker.end();
        stopSpeaking();
      },
      // With Tự đọc on: Typing reads new words; Advanced typing reads the example then its translation, looping until the next sentence
      onSpeak: (text, translation) => {
        if (!this.topBar.isAutoSpeak) {
          return;
        }
        if (mode === "typingPro") {
          speakLoop(text, translation != null ? translation : "");
        } else {
          speak(text);
        }
      },
      onPronounce: (text) => speak(text),
      // Stop the reading loop once the sentence is finished
      onPassageDone: () => stopSpeaking()
    });
    this.session = typing;
    typing.start();
  }
  // dictation = Nghe chép: same retyping logic, but only a listen button instead of image + meaning
  startCheck(cards, dictation) {
    var _a;
    this.keyHandler = null;
    (_a = this.session) == null ? void 0 : _a.destroy();
    let renderClue = null;
    let mode = "dictation";
    if (!dictation) {
      renderClue = (card, el) => this.renderer.renderClue(card, el);
      mode = "check";
    }
    const check = new CheckTest(this.bodyEl, cards, {
      renderClue,
      onFinish: (total, wrong) => {
        this.session = null;
        this.showResults({
          total,
          wrong,
          mode,
          retryWrong: () => this.startCheck(shuffle(wrong), dictation),
          retryWrongLabel: "L\xE0m l\u1EA1i t\u1EEB sai"
        });
      }
    });
    this.session = check;
    check.start();
  }
  startShooter(cards) {
    var _a;
    this.keyHandler = null;
    (_a = this.session) == null ? void 0 : _a.destroy();
    const game = new ShooterGame(this.bodyEl, cards, {
      onFinish: (total, missed) => {
        this.session = null;
        this.showResults({
          total,
          wrong: missed,
          mode: "shooter",
          retryWrong: () => this.startShooter(missed),
          retryWrongLabel: "Ch\u01A1i l\u1EA1i t\u1EEB b\u1ECB l\u1ECDt"
        });
      },
      onClear: (card) => {
        if (this.topBar.isAutoSpeak) {
          speak(card.word);
        }
      },
      imageUrl: (card) => this.renderer.imageUrl(card),
      settings: {
        lives: this.preferences.isShooterSettingOn("lives"),
        showWord: this.preferences.isShooterSettingOn("showWord"),
        save: (key, on) => this.preferences.saveShooterSetting(key, on),
        speed: this.preferences.getShooterSpeed(),
        saveSpeed: (speed) => this.preferences.saveShooterSpeed(speed)
      }
    });
    this.session = game;
    game.start();
  }
  startMatch(cards) {
    var _a;
    this.keyHandler = null;
    (_a = this.session) == null ? void 0 : _a.destroy();
    const game = new MatchGame(this.bodyEl, cards, {
      onFinish: (total, wrong) => {
        this.session = null;
        this.showResults({
          total,
          wrong,
          mode: "match",
          retryWrong: () => this.startMatch(wrong),
          retryWrongLabel: "Gh\xE9p l\u1EA1i t\u1EEB sai"
        });
      },
      // A correct match reads the English word of that pair
      onMatch: (card) => speak(card.word)
    });
    this.session = game;
    game.start();
  }
  // Results
  showResults(request) {
    this.tracker.end();
    this.keyHandler = null;
    this.bodyEl.empty();
    renderResults(this.bodyEl, {
      total: request.total,
      wrong: request.wrong,
      retryWrongLabel: request.retryWrongLabel,
      onRetryAll: () => this.switchMode(request.mode),
      onRetryWrong: () => {
        this.tracker.begin(request.mode);
        request.retryWrong();
      },
      renderNoteCard: (card, parent) => this.renderer.renderNoteCard(card, parent)
    });
  }
  // Context for Flashcard / Quiz / Advanced quiz
  createModeContext() {
    return {
      bodyEl: this.bodyEl,
      renderer: this.renderer,
      setKeyHandler: (handler) => this.keyHandler = handler,
      isAutoSpeak: () => this.topBar.isAutoSpeak,
      getCards: () => this.cards,
      switchMode: (mode) => this.switchMode(mode),
      showResults: (request) => this.showResults(request),
      endTracking: () => this.tracker.end()
    };
  }
};

// src/Features/Study/Controller/StudyCommandController.ts
var OPEN_NOTE_FIRST = "H\xE3y m\u1EDF m\u1ED9t note tr\u01B0\u1EDBc.";
var NO_CARDS_FOUND = "Kh\xF4ng t\xECm th\u1EA5y t\u1EEB v\u1EF1ng n\xE0o (c\u1EA7n th\u1EBB > [!vocab] t\u1EEB, ho\u1EB7c kh\u1ED1i Multi-Column c\xF3 ## t\u1EEB).";
var StudyCommandController = class {
  constructor(plugin, tracker) {
    this.plugin = plugin;
    this.tracker = tracker;
    this.modal = null;
    this.cardRepository = new VocabCardRepository(plugin.app.vault);
  }
  // Registration
  register() {
    this.plugin.addRibbonIcon("brain", "H\u1ECDc t\u1EEB v\u1EF1ng trong note hi\u1EC7n t\u1EA1i", () => this.studyActiveFile());
    this.plugin.addCommand({
      id: "study-current-note",
      name: "H\u1ECDc t\u1EEB v\u1EF1ng trong note hi\u1EC7n t\u1EA1i",
      callback: () => this.studyActiveFile()
    });
    this.plugin.addCommand({
      id: "study-current-folder",
      name: "H\u1ECDc t\u1EEB v\u1EF1ng trong c\u1EA3 th\u01B0 m\u1EE5c c\u1EE7a note hi\u1EC7n t\u1EA1i",
      callback: () => this.studyActiveFolder()
    });
  }
  // The modal blocks Esc/outside clicks, so it must be closed manually when the plugin is disabled or reloaded
  closeModal() {
    var _a;
    (_a = this.modal) == null ? void 0 : _a.forceClose();
    this.modal = null;
  }
  // Open the modal
  studyActiveFile() {
    const file = this.plugin.app.workspace.getActiveFile();
    if (file) {
      void this.study(file);
    } else {
      new import_obsidian15.Notice(OPEN_NOTE_FIRST);
    }
  }
  studyActiveFolder() {
    var _a;
    const folder = (_a = this.plugin.app.workspace.getActiveFile()) == null ? void 0 : _a.parent;
    if (folder) {
      void this.study(folder);
    } else {
      new import_obsidian15.Notice(OPEN_NOTE_FIRST);
    }
  }
  async study(target) {
    const cards = await this.cardRepository.loadCards(target);
    if (cards.length === 0) {
      new import_obsidian15.Notice(NO_CARDS_FOUND);
      return;
    }
    let folder;
    if (target instanceof import_obsidian15.TFolder) {
      folder = target;
    } else {
      folder = target.parent;
    }
    let folderPath = "";
    if (folder && !folder.isRoot()) {
      folderPath = folder.path;
    }
    this.modal = new StudyModal(this.plugin.app, cards, this.tracker, {
      folder: folderPath,
      load: (path) => this.loadFolderCards(path)
    });
    this.modal.open();
  }
  // Cards in the folder (including subfolders); null if the folder does not exist
  async loadFolderCards(path) {
    const folder = this.cardRepository.findFolder(path);
    if (!folder) {
      return null;
    }
    return this.cardRepository.loadCards(folder);
  }
};

// src/Features/Editor/Controller/EditorCommandController.ts
var import_obsidian18 = require("obsidian");

// src/Features/Editor/Service/RubyService.ts
var import_obsidian17 = require("obsidian");

// src/Features/Editor/View/MeaningPromptModal.ts
var import_obsidian16 = require("obsidian");
var MeaningPromptModal = class extends import_obsidian16.Modal {
  constructor(app, word, onSubmit) {
    super(app);
    this.word = word;
    this.onSubmit = onSubmit;
  }
  onOpen() {
    this.modalEl.addClass("vf-ruby-prompt");
    this.titleEl.setText(`Ngh\u0129a c\u1EE7a "${this.word}":`);
    const input = this.contentEl.createEl("input", {
      type: "text",
      cls: "vf-ruby-input"
    });
    input.placeholder = "Nh\u1EADp ngh\u0129a r\u1ED3i b\u1EA5m Enter";
    input.addEventListener("keydown", (evt) => this.handleKeyDown(evt, input));
    window.setTimeout(() => input.focus());
  }
  onClose() {
    this.contentEl.empty();
  }
  handleKeyDown(evt, input) {
    if (evt.key !== "Enter" || evt.isComposing) {
      return;
    }
    evt.preventDefault();
    const meaning = input.value.trim();
    this.close();
    if (meaning) {
      this.onSubmit(meaning);
    }
  }
};

// src/Features/Editor/Service/RubyService.ts
function addRubyMeaning(app, editor) {
  const selection = editor.getSelection();
  const word = selection.trim();
  if (!word) {
    new import_obsidian17.Notice("H\xE3y b\xF4i \u0111en t\u1EEB ho\u1EB7c b\u1EA1n ch\u01B0a chuy\u1EC3n sang ch\u1EBF \u0111\u1ED9 ghi!");
    return;
  }
  const from = editor.getCursor("from");
  const to = editor.getCursor("to");
  new MeaningPromptModal(app, word, (meaning) => {
    const { text, cursorOffset } = buildRuby(selection, meaning, editor.getLine(to.line).slice(to.ch));
    const start = editor.posToOffset(from);
    editor.replaceRange(text, from, to);
    editor.setCursor(editor.offsetToPos(start + cursorOffset));
    editor.focus();
  }).open();
}
function buildRuby(selection, meaning, after) {
  const lead = selection.match(/^\s*/)[0];
  let trail = selection.match(/\s*$/)[0];
  const ruby = `<ruby>${selection.trim()}<rt>${meaning}</rt></ruby>`;
  if (!trail && (after === "" || /^[\p{L}\p{N}]/u.test(after))) {
    trail = " ";
  }
  const end = lead.length + ruby.length;
  let skip = 0;
  if (trail) {
    skip = trail.length;
  } else if (after) {
    skip = 1;
  }
  return {
    text: lead + ruby + trail,
    cursorOffset: end + skip
  };
}

// src/Features/Editor/Service/VocabTemplateService.ts
var QUOTE_PREFIX_RE = /^>\s?/;
var TRANSLATION_PLACEHOLDER = "D\u1ECBch ngh\u0129a.";
var SENTENCE_PLACEHOLDER = "C\xE2u v\xED d\u1EE5 ti\u1EBFng Anh.";
function insertVocabCard(editor) {
  const word = editor.getSelection().trim();
  const from = editor.getCursor("from");
  const before = editor.getLine(from.line).slice(0, from.ch);
  let prefix = "";
  if (before.trim()) {
    prefix = "\n\n";
  }
  const lines = [`> [!vocab] ${word}`, "> ![[]]", ">", "> (n) //", "> ===="];
  editor.replaceSelection(prefix + lines.join("\n") + "\n");
  let firstLine = from.line;
  if (prefix) {
    firstLine += 2;
  }
  let cursor;
  if (word) {
    cursor = {
      line: firstLine + 4,
      ch: "> ==".length
    };
  } else {
    cursor = {
      line: firstLine,
      ch: lines[0].length
    };
  }
  editor.setCursor(cursor);
}
function insertExample(editor) {
  const sentence = editor.getSelection().trim() || SENTENCE_PLACEHOLDER;
  const from = editor.getCursor("from");
  const lineText = editor.getLine(from.line);
  let quote = "";
  if (QUOTE_PREFIX_RE.test(lineText)) {
    quote = "> ";
  }
  const before = lineText.slice(0, from.ch).replace(QUOTE_PREFIX_RE, "");
  let prefix = "";
  if (before.trim()) {
    prefix = `
${quote}
${quote}`;
  }
  editor.replaceSelection(`${prefix}> [!example] ${sentence}
${quote}> ${TRANSLATION_PLACEHOLDER}`);
  let line = from.line + 1;
  if (prefix) {
    line = from.line + 3;
  }
  const ch = quote.length + "> ".length;
  editor.setSelection(
    {
      line,
      ch
    },
    {
      line,
      ch: ch + TRANSLATION_PLACEHOLDER.length
    }
  );
}

// src/Features/Vocab/Service/MultiColumnConverterService.ts
function convertMultiColumn(markdown) {
  const titled = findMultiColumns(markdown);
  const raws = [...titled, ...findUntitledMultiColumns(markdown, titled)].sort((a, b) => a.start - b.start);
  const total = countMultiColumns(markdown);
  let text = markdown;
  for (const raw of [...raws].reverse()) {
    const body = [raw.rest, raw.extra].filter(Boolean).join("\n\n");
    let callout = buildVocabCallout(raw.heading, raw.imageEmbed, body);
    if (!text.slice(raw.end).startsWith("\n\n")) {
      callout += "\n";
    }
    text = text.slice(0, raw.start) + callout + text.slice(raw.end);
  }
  return {
    text,
    converted: raws.length,
    skipped: total - raws.length
  };
}
function buildVocabCallout(heading, imageEmbed, body) {
  const lines = [`> [!vocab] ${heading.trim()}`];
  if (imageEmbed) {
    lines.push(`> ${imageEmbed}`, ">");
  }
  if (body.trim()) {
    for (const line of body.trim().replace(/\n{3,}/g, "\n\n").split("\n")) {
      if (line.trim()) {
        lines.push(`> ${line}`);
      } else {
        lines.push(">");
      }
    }
  }
  return lines.join("\n");
}

// src/Features/Editor/Controller/EditorCommandController.ts
function registerEditorCommands(plugin) {
  plugin.addCommand({
    id: "insert-vocab-card",
    name: "Ch\xE8n th\u1EBB t\u1EEB v\u1EF1ng (vocab card)",
    icon: "brain",
    editorCallback: (editor) => insertVocabCard(editor)
  });
  plugin.addCommand({
    id: "add-ruby-meaning",
    name: "Th\xEAm ngh\u0129a l\xEAn tr\xEAn t\u1EEB (ruby)",
    icon: "languages",
    hotkeys: [
      {
        modifiers: ["Mod", "Shift"],
        key: "R"
      }
    ],
    editorCallback: (editor) => addRubyMeaning(plugin.app, editor)
  });
  plugin.addCommand({
    id: "insert-example",
    name: "Ch\xE8n c\xE2u v\xED d\u1EE5 (example)",
    icon: "quote",
    editorCallback: (editor) => insertExample(editor)
  });
  plugin.addCommand({
    id: "convert-multi-column",
    name: "Chuy\u1EC3n th\u1EBB Multi-Column trong note sang th\u1EBB t\u1EEB v\u1EF1ng",
    icon: "replace",
    editorCallback: (editor) => convertMultiColumnInEditor(editor)
  });
}
function convertMultiColumnInEditor(editor) {
  const { text, converted, skipped } = convertMultiColumn(editor.getValue());
  if (!converted) {
    new import_obsidian18.Notice("Note n\xE0y kh\xF4ng c\xF3 th\u1EBB Multi-Column n\xE0o \u0111\u1EC3 chuy\u1EC3n.");
    return;
  }
  editor.setValue(text);
  new import_obsidian18.Notice(buildConvertSummary(converted, skipped));
}
function buildConvertSummary(converted, skipped) {
  let rest = "";
  if (skipped) {
    rest = `, gi\u1EEF nguy\xEAn ${skipped} kh\u1ED1i kh\xF4ng c\xF3 ti\xEAu \u0111\u1EC1 ## t\u1EEB`;
  }
  return `\u0110\xE3 chuy\u1EC3n ${converted} th\u1EBB sang \u0111\u1ECBnh d\u1EA1ng [!vocab]${rest}.`;
}

// src/Features/CardDecoration/Service/CardSpeakerDecorator.ts
var import_obsidian19 = require("obsidian");
var SPEAKER_CLASS = "vf-card-speak";
function addCardSpeaker(callout) {
  const title = callout.querySelector(":scope > .callout-title .callout-title-inner");
  if (!title || callout.querySelector(`:scope > .${SPEAKER_CLASS}`)) {
    return;
  }
  const word = extractTitleWord(title);
  if (!word) {
    return;
  }
  const button = callout.createEl("button", {
    cls: `${SPEAKER_CLASS} clickable-icon`,
    attr: {
      "aria-label": `Nghe "${word}"`,
      type: "button"
    }
  });
  (0, import_obsidian19.setIcon)(button, "volume-2");
  button.addEventListener("mousedown", (evt) => {
    evt.preventDefault();
    evt.stopPropagation();
  });
  button.addEventListener("click", (evt) => {
    evt.preventDefault();
    evt.stopPropagation();
    speak(word);
  });
}
function extractTitleWord(title) {
  var _a;
  const clone = title.cloneNode(true);
  clone.querySelectorAll(`rt, rp, .${SPEAKER_CLASS}`).forEach((node) => node.remove());
  return ((_a = clone.textContent) != null ? _a : "").replace(/\s+/g, " ").trim();
}

// src/Features/CardDecoration/Service/CardMetaDecorator.ts
function decorateCardMeta(callout) {
  var _a;
  const content = callout.querySelector(":scope > .callout-content");
  if (!content || content.querySelector(":scope > .vf-meta")) {
    return;
  }
  for (const paragraph of Array.from(content.querySelectorAll(":scope > p"))) {
    const first = paragraph.firstChild;
    let match = null;
    if ((first == null ? void 0 : first.nodeType) === Node.TEXT_NODE) {
      match = (_a = first.textContent) == null ? void 0 : _a.trim().match(RENDERED_META_RE);
    }
    if (!match) {
      continue;
    }
    content.insertBefore(createMetaRow(match[1], match[2]), paragraph);
    removeMetaLine(paragraph, first);
    return;
  }
}
function createMetaRow(pos, ipa) {
  const meta = createDiv({
    cls: "vf-meta"
  });
  meta.createSpan({
    cls: "vf-pos",
    text: POS_FULL_NAMES[pos],
    attr: {
      "data-pos": pos
    }
  });
  if (ipa) {
    meta.createSpan({
      cls: "vf-ipa",
      text: ipa
    });
  }
  return meta;
}
function removeMetaLine(paragraph, metaNode) {
  metaNode.remove();
  while (isLeadingBreakOrBlank(paragraph.firstChild)) {
    paragraph.firstChild.remove();
  }
  if (!paragraph.hasChildNodes()) {
    paragraph.remove();
  }
}
function isLeadingBreakOrBlank(node) {
  var _a;
  if ((node == null ? void 0 : node.nodeName) === "BR") {
    return true;
  }
  return (node == null ? void 0 : node.nodeType) === Node.TEXT_NODE && !((_a = node.textContent) == null ? void 0 : _a.trim());
}

// src/Features/CardDecoration/Controller/CardDecorationController.ts
function registerCardDecorations(plugin) {
  plugin.registerMarkdownPostProcessor((el) => {
    for (const callout of findVocabCallouts(el)) {
      addCardSpeaker(callout);
    }
  });
  plugin.registerMarkdownPostProcessor((el) => {
    for (const callout of findVocabCallouts(el)) {
      decorateCardMeta(callout);
    }
  });
}

// src/Features/Clip/Controller/ClipServerController.ts
var import_obsidian21 = require("obsidian");

// src/Features/Clip/Service/ClipService.ts
var import_obsidian20 = require("obsidian");

// src/Features/Clip/Service/ClipPayloadService.ts
function toClipPayload(raw) {
  if (!raw || typeof raw !== "object") {
    return null;
  }
  const record = raw;
  const text = cleanString(record.text);
  if (!text) {
    return null;
  }
  return {
    text,
    translation: cleanString(record.translation),
    phonetic: cleanString(record.phonetic),
    source: cleanString(record.source),
    meanings: objectItems(record.meanings).map((meaning) => ({
      pos: cleanString(meaning.pos),
      terms: arrayOrEmpty(meaning.terms).map(cleanString).filter(Boolean)
    })),
    definitions: objectItems(record.definitions).map((definition) => ({
      pos: cleanString(definition.pos),
      gloss: cleanString(definition.gloss),
      example: cleanString(definition.example)
    })),
    sentence: cleanString(record.sentence),
    sentenceTranslation: cleanString(record.sentenceTranslation),
    title: cleanString(record.title),
    url: cleanString(record.url)
  };
}
function buildClipLine(payload) {
  var _a;
  const meaning = payload.translation || ((_a = payload.meanings[0]) == null ? void 0 : _a.terms[0]) || "";
  if (meaning) {
    return `- **${payload.text}**: ${meaning}`;
  }
  return `- **${payload.text}**`;
}
function cleanString(value) {
  if (typeof value === "string") {
    return collapseWhitespace(value);
  }
  return "";
}
function arrayOrEmpty(value) {
  if (Array.isArray(value)) {
    return value;
  }
  return [];
}
function objectItems(value) {
  return arrayOrEmpty(value).filter((item) => item && typeof item === "object");
}

// src/Common/Utils/EditorUtils.ts
function appendLine(editor, text) {
  const lastLineNumber = editor.lastLine();
  const lastLine = editor.getLine(lastLineNumber);
  let prefix;
  if (!lastLine.trim()) {
    prefix = "";
  } else if (lastLine.trimStart().startsWith(">")) {
    prefix = "\n\n";
  } else {
    prefix = "\n";
  }
  editor.replaceRange(prefix + text, {
    line: lastLineNumber,
    ch: lastLine.length
  });
}

// src/Features/Clip/Service/ClipService.ts
var ClipService = class {
  constructor(app) {
    this.app = app;
  }
  // Append the line `- **word**: meaning` to the end of the open note
  async clip(payload) {
    const view = this.app.workspace.getActiveViewOfType(import_obsidian20.MarkdownView);
    if (!(view == null ? void 0 : view.file)) {
      return {
        status: "no-note"
      };
    }
    const { editor, file } = view;
    if (view.getMode() === "preview") {
      return {
        status: "reading-view",
        file: file.basename
      };
    }
    appendLine(editor, buildClipLine(payload));
    new import_obsidian20.Notice(`\u0110\xE3 th\xEAm \u201C${payload.text}\u201D v\xE0o ${file.basename}`);
    return {
      status: "inserted",
      file: file.basename
    };
  }
};

// src/Features/Clip/Model/HttpError.ts
var HttpError = class extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
};

// src/Features/Clip/Server/HttpUtils.ts
var MAX_BODY_BYTES = 64 * 1024;
function readBody(req) {
  return new Promise((resolve, reject) => {
    if (Number(req.headers["content-length"]) >= MAX_BODY_BYTES) {
      return reject(new HttpError(413, "Body qu\xE1 l\u1EDBn"));
    }
    const chunks = [];
    let size = 0;
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size < MAX_BODY_BYTES) {
        chunks.push(chunk);
        return;
      }
      req.removeAllListeners("data");
      req.resume();
      reject(new HttpError(413, "Body qu\xE1 l\u1EDBn"));
    });
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", reject);
  });
}
function sendJson(res, status, body) {
  res.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8"
  });
  res.end(JSON.stringify(body));
}

// src/Features/Clip/Controller/ClipHttpController.ts
var CHROME_EXTENSION_ORIGIN = "chrome-extension://";
async function handleClipRequest(req, port, onClip) {
  var _a;
  assertLocalHost(req, port);
  const path = new URL((_a = req.url) != null ? _a : "/", "http://127.0.0.1").pathname;
  if (path === "/ping" && req.method === "GET") {
    return {
      ok: true
    };
  }
  if (path !== "/clip") {
    throw new HttpError(404, "Kh\xF4ng c\xF3 \u0111\u01B0\u1EDDng d\u1EABn n\xE0y");
  }
  if (req.method !== "POST") {
    throw new HttpError(405, "Ch\u1EC9 nh\u1EADn POST");
  }
  assertFromChromeExtension(req);
  assertJsonContentType(req);
  const payload = toClipPayload(await readJsonBody(req));
  if (!payload) {
    throw new HttpError(400, "Thi\u1EBFu text");
  }
  return onClip(payload);
}
function assertLocalHost(req, port) {
  const host = req.headers.host;
  if (host !== `127.0.0.1:${port}` && host !== `localhost:${port}`) {
    throw new HttpError(403, "Host kh\xF4ng h\u1EE3p l\u1EC7");
  }
}
function assertFromChromeExtension(req) {
  var _a;
  if (!((_a = req.headers.origin) == null ? void 0 : _a.startsWith(CHROME_EXTENSION_ORIGIN))) {
    throw new HttpError(403, "Ch\u1EC9 nh\u1EADn t\u1EEB extension Chrome");
  }
}
function assertJsonContentType(req) {
  var _a;
  if (!/^application\/json\b/i.test((_a = req.headers["content-type"]) != null ? _a : "")) {
    throw new HttpError(415, "Content-Type ph\u1EA3i l\xE0 application/json");
  }
}
async function readJsonBody(req) {
  try {
    return JSON.parse(await readBody(req));
  } catch (err) {
    if (err instanceof HttpError) {
      throw err;
    }
    throw new HttpError(400, "Body kh\xF4ng ph\u1EA3i JSON");
  }
}

// src/Features/Clip/Server/ClipServer.ts
var LISTEN_HOST = "127.0.0.1";
function startClipServer({ port, onClip, onError }) {
  const http = require("http");
  const server = http.createServer((req, res) => {
    handleClipRequest(req, port, onClip).then(
      (result) => sendJson(res, 200, result),
      (err) => sendError(res, err)
    );
  });
  server.on("error", (err) => onError == null ? void 0 : onError(err));
  server.listen(port, LISTEN_HOST);
  return {
    close: () => {
      var _a;
      server.close();
      (_a = server.closeAllConnections) == null ? void 0 : _a.call(server);
    }
  };
}
function sendError(res, err) {
  if (err instanceof HttpError) {
    sendJson(res, err.status, {
      error: err.message
    });
    return;
  }
  console.error(`${LOG_PREFIX} L\u1ED7i khi nh\u1EADn t\u1EEB v\u1EF1ng`, err);
  sendJson(res, 500, {
    error: "L\u1ED7i trong plugin"
  });
}

// src/Features/Clip/Controller/ClipServerController.ts
var CLIP_PORT = 27190;
var ClipServerController = class {
  constructor(app) {
    this.server = null;
    this.clipService = new ClipService(app);
  }
  // The server receiving vocabulary from Chrome needs Node, which only exists on desktop
  start() {
    if (!import_obsidian21.Platform.isDesktopApp) {
      return;
    }
    this.server = startClipServer({
      port: CLIP_PORT,
      onClip: (payload) => this.clipService.clip(payload),
      onError: (err) => this.reportError(err)
    });
  }
  stop() {
    var _a;
    (_a = this.server) == null ? void 0 : _a.close();
    this.server = null;
  }
  reportError(err) {
    console.error(`${LOG_PREFIX} Kh\xF4ng m\u1EDF \u0111\u01B0\u1EE3c m\xE1y ch\u1EE7 nh\u1EADn t\u1EEB v\u1EF1ng`, err);
    if (err.code === "EADDRINUSE") {
      new import_obsidian21.Notice(
        `${NOTICE_PREFIX}: c\u1ED5ng ${CLIP_PORT} \u0111ang b\u1ECB ch\u01B0\u01A1ng tr\xECnh kh\xE1c d\xF9ng, ch\u01B0a nh\u1EADn \u0111\u01B0\u1EE3c t\u1EEB v\u1EF1ng g\u1EEDi t\u1EEB Chrome.`
      );
    } else {
      new import_obsidian21.Notice(`${NOTICE_PREFIX}: kh\xF4ng m\u1EDF \u0111\u01B0\u1EE3c m\xE1y ch\u1EE7 nh\u1EADn t\u1EEB v\u1EF1ng g\u1EEDi t\u1EEB Chrome.`);
    }
  }
};

// src/App/VocabFlashcardPlugin.ts
var VocabFlashcardPlugin = class extends import_obsidian22.Plugin {
  constructor() {
    super(...arguments);
    this.studyController = null;
    this.clipController = null;
  }
  async onload() {
    const tracker = await this.createTracker();
    (0, import_obsidian22.addIcon)(PROGRESSION_ICON, PROGRESSION_SVG);
    new StatsController(this, tracker).register();
    this.studyController = new StudyCommandController(this, tracker);
    this.studyController.register();
    registerEditorCommands(this);
    registerCardDecorations(this);
    this.clipController = new ClipServerController(this.app);
    this.clipController.start();
  }
  onunload() {
    var _a, _b;
    (_a = this.studyController) == null ? void 0 : _a.closeModal();
    (_b = this.clipController) == null ? void 0 : _b.stop();
    this.clipController = null;
  }
  // Study time is stored in data/YYYY.json in the plugin folder, one file per year
  async createTracker() {
    const repository = new StudyDataRepository(this.app.vault.adapter, this.manifest.dir);
    try {
      return new StudyTrackerService(await repository.loadAll(), (years) => repository.saveYears(years));
    } catch (err) {
      console.error(`${LOG_PREFIX} Kh\xF4ng \u0111\u1ECDc \u0111\u01B0\u1EE3c d\u1EEF li\u1EC7u th\u1EDDi gian h\u1ECDc`, err);
      new import_obsidian22.Notice(`${NOTICE_PREFIX}: kh\xF4ng \u0111\u1ECDc \u0111\u01B0\u1EE3c d\u1EEF li\u1EC7u th\u1EDDi gian h\u1ECDc, l\u1EA7n n\xE0y s\u1EBD kh\xF4ng l\u01B0u th\u1EDDi gian.`);
      return new StudyTrackerService(createEmptyStudyData(), async () => {
      });
    }
  }
};

// src/Main.ts
var Main_default = VocabFlashcardPlugin;
