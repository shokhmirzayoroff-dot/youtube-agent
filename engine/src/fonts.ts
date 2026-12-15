import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

const load = (family: string, file: string, weight: string) =>
  loadFont({ family, url: staticFile(`fonts/${file}`), weight, format: "woff2" });

load("Montserrat", "montserrat-latin-800-normal.woff2", "800");
load("Montserrat", "montserrat-latin-900-normal.woff2", "900");
load("Fredoka", "fredoka-latin-600-normal.woff2", "600");
load("Fredoka", "fredoka-latin-700-normal.woff2", "700");

export const MONTSERRAT = "Montserrat";
export const FREDOKA = "Fredoka";
