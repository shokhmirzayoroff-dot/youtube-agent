export type Word = { t: number; d: number; text: string }; // seconds, relative to video start
export type Scene = {
  start: number; // seconds
  end: number;
  say: string;
  show: string[]; // file names under public/cache/emoji
  big?: string; // optional big highlight text (number, keyword)
  words: Word[];
};
export type VideoProps = {
  channel: "uz" | "en";
  title: string;
  hook: string; // big headline shown in first scene
  scenes: Scene[];
  duration: number; // seconds
  mascot?: string; // file under public/ for Wonder Buddies
};
export const FPS = 30;
