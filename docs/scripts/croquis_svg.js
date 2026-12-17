#!/usr/bin/env node
/* Croquis : trace en SVG les fichiers .excalidraw.md de <langue>/analyse/croquis/
 * avec le traceur du site (js/excalidraw-svg.js), et verifie qu'aucun texte ne
 * deborde du cadre qui le contient.
 *
 *   node scripts/croquis_svg.js [langue]        (ou : make croquis)
 *
 * La largeur d'un texte est estimee pour une police a chasse fixe (famille 3
 * d'Excalidraw) : 0,6 fois le corps par caractere. Les croquis de ce dossier
 * n'emploient que cette famille, pour que le controle soit un calcul et non
 * un coup d'oeil. C'est une estimation : elle ne remplace pas un regard sur
 * l'image tracee.
 *
 * Un texte pose dans un rectangle est compare au plus petit rectangle qui
 * contient son origine. Un texte pose hors de tout rectangle (un titre, une
 * legende) est compare au cadre d'ensemble du croquis ; le programme dit
 * combien il y en a.
 */
"use strict";
const fs = require("fs");
const path = require("path");

const racine = path.resolve(__dirname, "..");
const langue = process.argv[2] || "fr";
const dossier = path.join(racine, langue, "analyse", "croquis");

globalThis.window = globalThis;
require(path.join(racine, "..", "js", "excalidraw-svg.js"));

function elements(brut, nom) {
  const m = brut.match(/```json\n([\s\S]*?)\n```/);
  if (!m) {
    throw new Error(nom + " : pas de bloc json lisible. Le croquis a peut-être été réenregistré " +
      "au format compressé : dans Obsidian, le rouvrir et choisir « Decompress current Excalidraw file ».");
  }
  return JSON.parse(m[1]).elements.filter((e) => !e.isDeleted);
}

function debordements(els) {
  const cadres = els.filter((e) => e.type === "rectangle");
  const fautes = [];
  let libres = 0;
  // Cadre d'ensemble : la boîte qui contient tous les rectangles du croquis.
  const ensemble = cadres.length ? {
    x: Math.min(...cadres.map((c) => c.x)),
    y: Math.min(...cadres.map((c) => c.y)),
    width: Math.max(...cadres.map((c) => c.x + c.width)) - Math.min(...cadres.map((c) => c.x)),
    height: Math.max(...cadres.map((c) => c.y + c.height)) - Math.min(...cadres.map((c) => c.y)),
  } : null;
  for (const t of els.filter((e) => e.type === "text")) {
    const lignes = String(t.text).split("\n");
    const largeur = Math.max(...lignes.map((l) => l.length)) * t.fontSize * 0.6;
    const hauteur = lignes.length * t.fontSize * 1.25;
    if (t.fontFamily !== 3) fautes.push(`« ${t.text} » : police à chasse variable, largeur non vérifiable`);
    const autour = cadres
      .filter((c) => t.x >= c.x - 0.5 && t.y >= c.y - 0.5 && t.x < c.x + c.width && t.y < c.y + c.height)
      .sort((a, b) => a.width * a.height - b.width * b.height)[0];
    if (!autour) {
      libres += 1;
      if (!ensemble) continue;
      // Hors de tout rectangle : on tolère une marge autour du cadre d'ensemble,
      // où se posent les titres et les légendes.
      const marge = 60;
      if (t.x < ensemble.x - marge) fautes.push(`« ${t.text} » sort du croquis à gauche`);
      if (t.y < ensemble.y - marge) fautes.push(`« ${t.text} » sort du croquis en haut`);
      if (t.x + largeur > ensemble.x + ensemble.width + marge) fautes.push(`« ${t.text} » sort du croquis à droite`);
      if (t.y + hauteur > ensemble.y + ensemble.height + marge) fautes.push(`« ${t.text} » sort du croquis en bas`);
      continue;
    }
    const droite = t.x + largeur - (autour.x + autour.width);
    const bas = t.y + hauteur - (autour.y + autour.height);
    if (droite > 0.5) fautes.push(`« ${t.text} » dépasse à droite de ${droite.toFixed(0)} px`);
    if (bas > 0.5) fautes.push(`« ${t.text} » dépasse en bas de ${bas.toFixed(0)} px`);
  }
  return { fautes, libres };
}

let total = 0;
const fichiers = fs.readdirSync(dossier).filter((f) => f.endsWith(".excalidraw.md")).sort();
for (const f of fichiers) {
  const brut = fs.readFileSync(path.join(dossier, f), "utf8");
  const els = elements(brut, f);
  const { fautes, libres } = debordements(els);
  const svg = window.excalidrawVersSVG(brut, { lien: () => null, fichier: () => null });
  if (!svg) throw new Error(f + " : le traceur n'a rien rendu");
  fs.writeFileSync(path.join(dossier, f.replace(/\.excalidraw\.md$/, ".svg")), svg.trim() + "\n");
  const textes = els.filter((e) => e.type === "text").length;
  console.log(`${f} : ${els.length} éléments, ${textes} textes dont ${libres} hors de tout cadre, ${fautes.length} débordement(s)`);
  fautes.forEach((x) => console.log("    " + x));
  total += fautes.length;
}
if (!fichiers.length) console.log("Aucun croquis dans " + dossier);
process.exit(total ? 1 : 0);
