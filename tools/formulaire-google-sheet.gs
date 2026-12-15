/**
 * Loseless · formulaire « Être contacté » → Google Sheet + email de notification.
 *
 * Installation (une seule fois, 5 minutes) :
 *  1. Créer un Google Sheet vide (ex. « Loseless · Demandes »).
 *  2. Menu Extensions › Apps Script. Effacer le contenu, coller tout ce fichier, enregistrer.
 *  3. Bouton Déployer › Nouveau déploiement › type « Application Web » :
 *       - Exécuter en tant que : Moi
 *       - Qui peut accéder : Tout le monde
 *     Déployer, autoriser l'accès (Google demande de confirmer : Paramètres avancés › Accéder au projet).
 *  4. Copier l'URL qui finit par /exec et la coller dans ENVOI_URL, en haut du script de
 *     etapes/propositions/reserver.html (puis relancer tools/build_reserver_en.py).
 *
 * Chaque demande ajoute une ligne dans l'onglet « Demandes » (créé tout seul) et envoie un email
 * au propriétaire du Google Sheet, avec un lien pour répondre sur WhatsApp en un clic.
 * Après une modification de ce script : Déployer › Gérer les déploiements › modifier › Nouvelle version.
 */

// Adresses en copie des notifications, séparées par des virgules (ex. un associé). Vide = seulement vous.
var COPIE = '';
var ONGLET = 'Demandes';
var COLONNES = ['Reçue le', 'Statut', 'Nom', 'WhatsApp', 'Email', 'Instagram / site', 'Niche', 'Audience',
  'CA mensuel', 'Leads / mois', 'Sous nos critères', 'Message', 'Langue', 'Source (utm)', 'Venu de'];

function doPost(e) {
  var d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return reponse('format'); }
  if (d.piege) return reponse('ok'); // champ invisible rempli : un robot
  if (!d.nom || !d.whatsapp) return reponse('incomplet');

  var classeur = SpreadsheetApp.getActiveSpreadsheet();
  var verrou = LockService.getScriptLock();
  verrou.waitLock(15000);
  try {
    var feuille = classeur.getSheetByName(ONGLET) || classeur.insertSheet(ONGLET, 0);
    if (feuille.getLastRow() === 0) {
      feuille.appendRow(COLONNES);
      feuille.setFrozenRows(1);
      feuille.getRange(1, 1, 1, COLONNES.length).setFontWeight('bold');
      var statuts = SpreadsheetApp.newDataValidation().requireValueInList(['À contacter', 'Contacté', 'Appel calé', 'Client', 'Pas pour nous'], true).build();
      feuille.getRange('B2:B').setDataValidation(statuts);
    }
    feuille.appendRow([new Date(), 'À contacter', d.nom, d.whatsapp, d.email, d.compte, d.niche, d.audience,
      d.ca, d.leads, d.sous ? 'Oui' : 'Non', d.mot, d.langue, d.source, d.referent].map(propre));
  } finally {
    verrou.releaseLock();
  }

  try { notifier(d, classeur.getUrl()); } catch (err) { console.error(err); }
  return reponse('ok');
}

// Texte brut, limité, et jamais interprété comme une formule par Sheets
function propre(v) {
  if (v instanceof Date) return v;
  v = String(v == null ? '' : v).slice(0, 2000);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function notifier(d, lienFeuille) {
  var chiffres = String(d.whatsapp || '').replace(/\D/g, '');
  var prenom = String(d.nom || '').split(/\s+/)[0];
  var lignes = [
    ['WhatsApp', d.whatsapp], ['Email', d.email], ['Instagram / site', d.compte], ['Niche', d.niche],
    ['Audience', d.audience], ['CA mensuel', d.ca], ['Leads / mois', d.leads], ['Message', d.mot],
    ['Langue', d.langue === 'en' ? 'Anglais' : 'Français'], ['Source', d.source]
  ].filter(function (l) { return l[1]; });

  var html = '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#141312">'
    + '<p style="margin:0 0 14px"><b>Nouvelle demande : ' + esc(d.nom) + '</b>'
    + (d.sous ? '<br><span style="color:#D2401C">Sous nos critères (moins de 10K$ par mois ou moins de 100 leads).</span>' : '') + '</p>'
    + '<table style="border-collapse:collapse">' + lignes.map(function (l) {
      return '<tr><td style="padding:4px 18px 4px 0;color:#777;vertical-align:top">' + esc(l[0]) + '</td><td style="padding:4px 0">' + esc(l[1]).replace(/\n/g, '<br>') + '</td></tr>';
    }).join('') + '</table>'
    + '<p style="margin:22px 0 0"><a href="https://wa.me/' + chiffres + '" style="background:#141312;color:#F4F2EE;padding:11px 18px;border-radius:999px;text-decoration:none">Écrire à ' + esc(prenom) + ' sur WhatsApp</a></p>'
    + '<p style="margin:18px 0 0;font-size:13px"><a href="' + lienFeuille + '" style="color:#777">Ouvrir le Google Sheet des demandes</a></p></div>';

  var options = { to: Session.getEffectiveUser().getEmail(), subject: 'Nouvelle demande Loseless : ' + d.nom + (d.niche ? ' (' + d.niche + ')' : ''), htmlBody: html, name: 'Site Loseless' };
  if (COPIE) options.cc = COPIE;
  if (d.email) options.replyTo = d.email;
  MailApp.sendEmail(options);
}

function esc(v) {
  return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
}

function reponse(etat) {
  return ContentService.createTextOutput(JSON.stringify({ etat: etat })).setMimeType(ContentService.MimeType.JSON);
}

// Test manuel depuis l'éditeur Apps Script (bouton Exécuter) : ajoute une ligne et envoie l'email.
function testerUneDemande() {
  doPost({ postData: { contents: JSON.stringify({ nom: 'Test Loseless', whatsapp: '+33 6 12 34 56 78', email: '', compte: '@test', niche: 'E-commerce', audience: '50K à 200K', ca: '10K à 30K$', leads: '100 à 300', sous: false, mot: 'Demande de test', langue: 'fr', source: '', referent: '' }) } });
}
