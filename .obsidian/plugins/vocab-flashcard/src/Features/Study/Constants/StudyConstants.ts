import { Mode } from "../Model/StudyMode";

// Shortcut hints shown in the top corner for each mode
export const SHORTCUTS: Record<Mode, [string, string][]> = {
    flashcard: [
        ["Space", "lật"],
        ["← →", "đổi thẻ"],
        ["S", "phát âm"],
    ],
    quiz: [
        ["Enter", "câu tiếp"],
        ["S", "phát âm"],
    ],
    quizPro: [
        ["Enter", "câu tiếp"],
        ["S", "phát âm"],
    ],
    typing: [
        ["Esc", "bài mới"],
        ["Tab", "phát âm"],
    ],
    typingPro: [
        ["Enter", "câu tiếp"],
        ["Esc", "bài mới"],
        ["Tab", "phát âm"],
    ],
    check: [
        ["Tab", "gợi ý"],
        ["Enter", "từ tiếp"],
    ],
    dictation: [
        ["Tab", "gợi ý"],
        ["Enter", "từ tiếp"],
    ],
    shooter: [],
    match: [],
};

// Modes with the "Tự đọc" button
export const AUTO_SPEAK_MODES: Mode[] = ["typing", "typingPro", "quiz", "quizPro"];

// Two-column layout modes that need a wide modal
export const WIDE_MODES: Mode[] = ["typing", "typingPro", "check", "quizPro", "shooter", "match"];

// Keys handled by the modal (forwarded to the current screen)
export const STUDY_KEYS = [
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
    "ArrowRight",
];

// Labels of the 4 quiz options
export const OPTION_LETTERS = ["A", "B", "C", "D"];

// Options per quiz question
export const OPTION_COUNT = 4;

// Minimum cards to run a quiz
export const MIN_QUIZ_CARDS = 2;

// Folder path input of "Mở rộng" (keys typed here are not captured by the modal)
export const EXTEND_PATH_SELECTOR = ".vf-extend-path";

// Wait until the user stops typing the folder path before reloading
export const EXTEND_INPUT_DEBOUNCE_MS = 200;
